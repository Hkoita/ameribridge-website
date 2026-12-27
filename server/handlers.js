// Candidature en ligne : réception du dossier, rendez-vous avec un conseiller, puis paiement des frais.
//
//   GET/POST /api/upload      le coffre est-il disponible ? puis une adresse de dépôt par document (voir vault.js)
//   POST /api/apply           reçoit le dossier et l'envoie à l'équipe avec ses documents ; le candidat reçoit le lien
//                             de rendez-vous. Aucun paiement à cette étape : la page Stripe est préparée sans être montrée.
//   GET  /payer/:ref, /pay/:ref  (api/pay.js) lien de paiement, envoyé par le conseiller après l'échange (voir paylink.js)
//   POST /api/stripe-webhook  Stripe confirme le paiement : la candidature est soumise, message au candidat et à l'équipe ;
//                             paiement refusé (payment_intent.payment_failed) : message d'aide avec le lien pour réessayer
//   GET  /api/status          la page de confirmation demande à Stripe si les frais sont réellement payés
//   POST /api/lead            personne qui demande à être informée de l'ouverture (mode « interest »)
import {
  json, clean, settings, validate, readDocuments, newReference, stableReference, sha256, dedupeKey, campaignUrl, PROGRAMS, FEE_CENTS,
  DOCUMENTS, sniff, redact, createCheckoutSession, findPaidApplication, paidIntents, isFeePaid, wasNotified, markNotified,
  retrieveSession, sessionForIntent, sendConversion, verifyStripeSignature, sendMail, sessionData, bookingUrl, payPageUrl,
} from "./shared.js";
import { studentConfirmation, applicationReceived, adminReceived, adminPaid, adminDocument, adminCheckPayment, paymentReminder, paymentFailed, interestNotice, interestConfirmation } from "./mails.js";
import { MODE } from "./campaign.js";
import { randomBytes } from "node:crypto";
import { blobVault, vaultPath, VAULT_ID, VAULT_FILE_MAX } from "./vault.js";
import { readPayLink, sessionsForRef, payableUrl, payPage } from "./paylink.js";

const ATTACH_MAX = 18 * 1024 * 1024; // au-delà, un e-mail par document (Resend : 40 Mo une fois encodé)

/** Les documents que le navigateur dit avoir déposés. */
const vaultFields = (form) => String(form.get("vault_files") || "").split(",").filter((f) => DOCUMENTS.some(([name]) => name === f));
/* Un même envoi retombe dans le même dossier du coffre (double clic, reprise après coupure). */
const vaultId = (data) => data.submission_id
  ? sha256(`vault|${data.submission_id}|${data.email}|${data.program}`).slice(0, 32)
  : randomBytes(16).toString("hex");

const wantsPage = (request) => (request.headers.get("accept") || "").includes("text/html");

export function createHandlers({ env = process.env, fetchImpl = fetch, now = () => Date.now(), mode = MODE, vault = blobVault(env) } = {}) {
  /* Une session ouverte depuis le lien de reprise de Stripe peut ne pas porter nos métadonnées :
     on les reprend alors sur la session d'origine. */
  const applicationMeta = async (cfg, session) => {
    const meta = session?.metadata || {};
    if (meta.kind === "application" || !session?.recovered_from || !cfg.stripeKey) return meta;
    const original = await retrieveSession({ cfg, fetchImpl, id: session.recovered_from });
    return original?.metadata?.kind === "application" ? original.metadata : meta;
  };

  const fail = (request, cfg, status, code, fields, data) => {
    if (wantsPage(request)) {
      const page = data?.flow === "2027" ? `${campaignUrl(cfg, data.language, "apply")}?apply=${code}` : `${cfg.siteUrl}/apply.html?apply=${code}`;
      return new Response(null, { status: 303, headers: { location: page } });
    }
    return json(status, { error: code, ...(fields ? { fields } : {}) });
  };

  /** Documents déjà déposés dans le coffre par le navigateur : mêmes contrôles que pour un envoi classique. */
  async function vaultDocuments(id, present) {
    const errors = {}, files = [];
    for (const [field, required, label] of DOCUMENTS) {
      const bytes = present.includes(field) ? await vault.read(vaultPath(id, `${label}.pdf`)) : null;
      if (!bytes) { if (required || present.includes(field)) errors[field] = "required"; continue; }
      if (bytes.length > VAULT_FILE_MAX) errors[field] = "too_large";
      else if (sniff(bytes)?.ext !== "pdf") errors[field] = "type";
      else files.push({ field, label, bytes, ext: "pdf" });
    }
    return { errors, files };
  }

  async function upload(request) {
    const cfg = settings(env);
    const ready = Boolean(vault && !cfg.missing.length);
    if (request.method === "GET") return json(200, { available: ready, fileMax: VAULT_FILE_MAX });
    if (request.method !== "POST") return json(405, { error: "method" });
    if (!ready) return json(503, { error: "no_vault" });
    let form;
    try { form = await request.formData(); } catch { return json(400, { error: "invalid" }); }
    if (form.get("_gotcha")) return json(400, { error: "invalid" });
    if (mode === "interest" && form.get("flow") === "2027") return json(403, { error: "not_open" });
    // Aucune adresse de dépôt sans un formulaire complet : le coffre n'est pas ouvert à tous les vents.
    const { errors, data } = validate(form);
    const wanted = vaultFields(form);
    for (const [field, required] of DOCUMENTS) if (required && !wanted.includes(field)) errors[field] = "required";
    if (Object.keys(errors).length) return json(422, { error: "invalid_fields", fields: errors });
    if (await findPaidApplication({ cfg, fetchImpl, dedupe: dedupeKey(data.email, data.program) })) return json(409, { error: "already_paid" });
    const id = vaultId(data);
    try {
      const files = [];
      for (const [field, , label] of DOCUMENTS) {
        if (wanted.includes(field)) files.push({ field, ...(await vault.uploadTarget(vaultPath(id, `${label}.pdf`))) });
      }
      return json(200, { id, files });
    } catch (err) {
      console.error("upload: coffre", redact(err.message));
      return json(502, { error: "no_vault" });
    }
  }

  async function apply(request) {
    const cfg = settings(env);
    if (cfg.missing.length) {
      console.error("apply: configuration incomplète", cfg.missing.join(", "));
      return fail(request, cfg, 503, "unavailable");
    }
    if (request.method !== "POST") return json(405, { error: "method" });
    let form;
    try { form = await request.formData(); } catch { return fail(request, cfg, 400, "invalid"); }
    if (form.get("_gotcha")) return fail(request, cfg, 400, "invalid");
    // Mode « interest » : la campagne n'encaisse rien, même depuis une page restée ouverte ou en cache.
    if (mode === "interest" && form.get("flow") === "2027") {
      return fail(request, cfg, 403, "not_open", undefined, { flow: "2027", language: form.get("language") === "fr" ? "fr" : "en" });
    }

    const { errors, data } = validate(form);
    const stored = vault ? String(form.get("vault") || "") : ""; // dossier déjà déposé par le navigateur
    let docs;
    if (!stored) docs = await readDocuments(form);
    else {
      if (!VAULT_ID.test(stored)) return fail(request, cfg, 400, "invalid");
      try { docs = await vaultDocuments(stored, vaultFields(form)); }
      catch (err) {
        console.error("apply: coffre", redact(err.message));
        return fail(request, cfg, 502, "documents_not_sent", undefined, data);
      }
    }
    Object.assign(errors, docs.errors);
    if (Object.keys(errors).length) return fail(request, cfg, 422, "invalid_fields", errors, data);

    const campaign = data.flow === "2027";
    if (await findPaidApplication({ cfg, fetchImpl, dedupe: dedupeKey(data.email, data.program) })) {
      return fail(request, cfg, 409, "already_paid", undefined, data);
    }
    if (data.consent_ads) data.ua = clean(request.headers.get("user-agent"), 400);
    const ref = campaign && data.submission_id ? stableReference(`${data.submission_id}|${data.email}|${data.program}`) : newReference();
    // Aucun paiement ici : l'échange avec un conseiller vient d'abord (rendez-vous pris dans le formulaire, ou après). La page Stripe est préparée sans être montrée ;
    // le lien /payer/AB-… la retrouve après l'échange, ou en rouvre une avec les mêmes informations.
    let payLink = "";
    try {
      await createCheckoutSession({ cfg, fetchImpl, ref, data, hold: true });
      payLink = payPageUrl(cfg, data.language, ref);
    } catch (err) {
      console.error("apply: Stripe", ref, redact(err.message)); // la candidature est gardée quand même
    }
    try {
      await sendDossier({ cfg, ref, data, files: docs.files, payLink, campaign });
    } catch (err) {
      console.error("apply: e-mail", ref, redact(err.message));
      return fail(request, cfg, 502, "documents_not_sent", undefined, data);
    }
    try {
      const mail = applicationReceived({ ref, name: data.full_name, language: data.language, program: data.program, url: bookingUrl(ref), call: data.call });
      // Une seule par adresse, programme et jour : le formulaire ne peut pas servir à inonder une boîte.
      await sendMail({ cfg, fetchImpl, key: `ack-${dedupeKey(data.email, data.program)}-${new Date(now()).toISOString().slice(0, 10)}`,
        to: data.email, replyTo: cfg.admissionsEmail, ...mail });
    } catch (err) {
      if (err.message !== "resend 409") console.error("apply: accusé de réception", ref, redact(err.message)); // jamais bloquant
    }
    const received = `${cfg.siteUrl}${data.language === "fr" ? "/fr" : ""}/application-received.html?ref=${ref}${data.call ? "&call=booked" : ""}`;
    if (wantsPage(request)) return new Response(null, { status: 303, headers: { location: received } });
    return json(200, { url: received, ref });
  }

  /** Le dossier et ses documents à l'équipe, en un e-mail ou un par document quand il est lourd. */
  async function sendDossier({ cfg, ref, data, files, payLink, campaign }) {
    const attachments = files.map((f) => ({ filename: `${ref}-${f.label}.${f.ext}`, content: Buffer.from(f.bytes).toString("base64") }));
    const split = files.reduce((n, f) => n + f.bytes.length, 0) > ATTACH_MAX;
    const mail = adminReceived({ ref, data, files: attachments.map((a) => ({ name: a.filename })), payLink, split });
    // Campagne : la clé suit le contenu, pour qu'un renvoi identique ne produise pas de doublon.
    const key = `received-${ref}${campaign ? `-${sha256([mail.text, ...attachments.map((a) => sha256(a.content))].join("|")).slice(0, 16)}` : ""}`;
    const send = (extra) => sendMail({ cfg, fetchImpl, to: cfg.admissionsEmail, replyTo: data.email, ...extra });
    await send({ key, ...mail, ...(split ? {} : { attachments }) });
    if (!split) return;
    for (const [i, attachment] of attachments.entries()) {
      const part = adminDocument({ ref, meta: data, filename: attachment.filename, index: i + 1, count: attachments.length });
      await send({ key: `${key}-doc${i + 1}`, ...part, attachments: [attachment] });
    }
  }

  async function webhook(request) {
    const cfg = settings(env);
    if (request.method !== "POST") return json(405, { error: "method" });
    if (!cfg.webhookSecret || !cfg.resendKey) return json(503, { error: "unavailable" });
    const raw = await request.text();
    if (!verifyStripeSignature(raw, request.headers.get("stripe-signature"), cfg.webhookSecret, now())) {
      return json(400, { error: "signature" });
    }
    const event = JSON.parse(raw);
    if (event.type === "payment_intent.payment_failed") return declined(cfg, event.data?.object);
    const paid = ["checkout.session.completed", "checkout.session.async_payment_succeeded"].includes(event.type);
    let session = event.data?.object;
    if (["checkout.session.expired", "checkout.session.async_payment_failed"].includes(event.type)) {
      return follow(cfg, event.type, session);
    }
    if (paid && session?.payment_status === "paid") {
      try {
        session = { ...session, metadata: await applicationMeta(cfg, session) };
      } catch (err) {
        console.error("webhook: session d'origine", session.recovered_from, redact(err.message));
        return json(500, { error: "stripe" }); // Stripe réessaie plus tard
      }
    }
    // Les autres paiements du compte Stripe (autres produits, ancien lien de paiement) ne nous concernent pas.
    if (!paid || session?.payment_status !== "paid" || session?.metadata?.kind !== "application" || !session.metadata.ref) {
      return json(200, { ignored: true });
    }
    const meta = session.metadata;
    const ref = meta.ref;
    const email = session.customer_details?.email || session.customer_email || meta.email;
    const intent = typeof session.payment_intent === "string" ? session.payment_intent : session.payment_intent?.id;
    if (await wasNotified({ cfg, fetchImpl, id: intent })) return json(200, { ok: true, already: true });

    // Payé, mais pas 20 $ US : rien n'est confirmé au candidat, l'équipe vérifie.
    if (!isFeePaid(session)) {
      try {
        const alert = adminCheckPayment({ ref, meta, session });
        await sendMail({ cfg, fetchImpl, key: `check-${ref}`, to: cfg.admissionsEmail, replyTo: email, ...alert });
      } catch (err) {
        console.error("webhook: montant", ref, redact(err.message));
        return json(500, { error: "mail" });
      }
      return json(200, { ok: true, check: "amount" });
    }

    // Un second paiement de la même personne pour le même programme : on le signale pour remboursement.
    const others = cfg.stripeKey && intent
      ? (await paidIntents({ cfg, fetchImpl, dedupe: dedupeKey(String(meta.email || email).toLowerCase(), meta.program) }))
        .filter((p) => p.id !== intent).map((p) => p.id)
      : [];
    try {
      const student = studentConfirmation({ ref, name: meta.full_name, language: meta.language, program: meta.program });
      await sendMail({ cfg, fetchImpl, key: `confirm-${ref}`, to: email, replyTo: cfg.admissionsEmail, ...student });
      await sendTeam({ cfg, ref, meta, email, others, sessionId: session.id, mode: event.livemode ? "live" : "test" });
    } catch (err) {
      console.error("webhook: envoi", ref, redact(err.message));
      return json(500, { error: "mail" }); // Stripe réessaie plus tard
    }
    await markNotified({ cfg, fetchImpl, id: intent });
    try {
      await sendConversion({ cfg, fetchImpl, session, email, time: Math.floor(now() / 1000) });
    } catch (err) {
      console.error("webhook: mesure", ref, redact(err.message)); // jamais bloquant
    }
    return json(200, { ok: true });
  }

  /** Dossier du coffre : les réponses du formulaire et les documents. Une panne de lecture remonte (Stripe réessaie). */
  async function openDossier(id, ref) {
    const files = [], missing = [];
    const raw = vault && VAULT_ID.test(id) ? await vault.read(vaultPath(id, "application.json")) : null;
    const record = raw ? JSON.parse(Buffer.from(raw).toString("utf8")) : null;
    for (const [field, required, label] of DOCUMENTS) {
      if (record ? !record.files.some((f) => f.field === field) : !required) continue;
      const bytes = record ? await vault.read(vaultPath(id, `${label}.pdf`)) : null;
      if (bytes && sniff(bytes)?.ext === "pdf") files.push({ filename: `${ref}-${label}.pdf`, bytes });
      else missing.push(label);
    }
    return { record, files, missing };
  }

  /** Message « candidature soumise » à l'équipe, avec les documents quand ils viennent du coffre. */
  async function sendTeam({ cfg, ref, meta, email, others, sessionId, mode: stripeMode }) {
    const dossier = meta.vault ? await openDossier(meta.vault, ref) : null;
    const total = dossier ? dossier.files.reduce((n, f) => n + f.bytes.length, 0) : 0;
    const split = total > ATTACH_MAX;
    const attachments = (dossier?.files || []).map((f) => ({ filename: f.filename, content: Buffer.from(f.bytes).toString("base64") }));
    const team = adminPaid({
      ref, meta: { ...meta, ...dossier?.record?.data }, amount: FEE_CENTS, sessionId, mode: stripeMode, others,
      documents: dossier && { names: attachments.map((a) => a.filename), split, missing: dossier.missing, folder: vaultPath(meta.vault, "") },
    });
    await sendMail({ cfg, fetchImpl, key: `paid-${ref}`, to: cfg.admissionsEmail, replyTo: email, ...team, ...(split ? {} : { attachments }) });
    if (!split) return;
    for (const [i, attachment] of attachments.entries()) {
      const mail = adminDocument({ ref, meta, filename: attachment.filename, index: i + 1, count: attachments.length });
      await sendMail({ cfg, fetchImpl, key: `paid-${ref}-doc${i + 1}`, to: cfg.admissionsEmail, replyTo: email, ...mail, attachments: [attachment] });
    }
  }

  /** Carte ou portefeuille refusé : la page de paiement reste ouverte, donc un message d'aide part tout de suite,
      avec le lien pour réessayer. Un seul message par candidature (même clé d'envoi), même après deux refus de suite. */
  async function declined(cfg, intent) {
    const meta = intent?.metadata || {};
    // Seuls les paiements de la campagne portent une empreinte (dedupe) : les autres paiements du compte ne nous concernent pas.
    if (!intent?.id || !meta.ref || !meta.dedupe || !cfg.stripeKey) return json(200, { ignored: true });
    let session;
    try {
      session = await sessionForIntent({ cfg, fetchImpl, id: intent.id });
    } catch (err) {
      console.error("webhook: session du paiement refusé", meta.ref, redact(err.message));
      return json(500, { error: "stripe" }); // Stripe réessaie plus tard
    }
    const sm = session?.metadata || {};
    if (!session || session.status !== "open" || session.payment_status === "paid"
      || sm.kind !== "application" || sm.flow !== "2027" || sm.ref !== meta.ref) {
      return json(200, { ignored: true });
    }
    const email = intent.receipt_email || session.customer_details?.email || session.customer_email || sm.email;
    if (!email || await findPaidApplication({ cfg, fetchImpl, dedupe: meta.dedupe })) return json(200, { ignored: true });
    const page = payPageUrl(cfg, sm.language, sm.ref);
    const mail = paymentFailed({ ref: sm.ref, name: sm.full_name, language: sm.language, url: session.url || page, retry: true });
    try {
      await sendMail({ cfg, fetchImpl, key: `failed-${sm.ref}`, to: email, replyTo: cfg.admissionsEmail, ...mail });
    } catch (err) {
      if (err.message === "resend 409") return json(200, { ignored: true, already: true }); // déjà envoyé
      console.error("webhook: refus de paiement", sm.ref, redact(err.message));
      return json(500, { error: "mail" });
    }
    return json(200, { ok: true });
  }

  /** Paiement non abouti d'une candidature de la campagne : un seul message d'aide. */
  async function follow(cfg, type, session) {
    const meta = session?.metadata || {};
    // Une session déjà « reprise » qui expire à son tour ne relance pas une seconde fois.
    if (meta.kind !== "application" || meta.flow !== "2027" || !meta.ref || session.payment_status === "paid" || session.recovered_from
      // Page préparée à l'envoi : la personne n'est pas censée avoir payé avant son rendez-vous.
      || (meta.hold && type === "checkout.session.expired")) {
      return json(200, { ignored: true });
    }
    const email = session.customer_details?.email || session.customer_email || meta.email;
    const about = { ref: meta.ref, name: meta.full_name, language: meta.language };
    if (cfg.stripeKey && await findPaidApplication({ cfg, fetchImpl, dedupe: dedupeKey(String(email).toLowerCase(), meta.program) })) {
      return json(200, { ignored: true });
    }
    const failed = type === "checkout.session.async_payment_failed";
    const page = payPageUrl(cfg, meta.language, meta.ref);
    const mail = failed ? paymentFailed({ ...about, url: page }) : paymentReminder({ ...about, url: session.after_expiration?.recovery?.url || page });
    try {
      await sendMail({ cfg, fetchImpl, key: `${failed ? "failed" : "expired"}-${meta.ref}`, to: email, replyTo: cfg.admissionsEmail, ...mail });
    } catch (err) {
      console.error("webhook: relance", meta.ref, redact(err.message));
      return json(500, { error: "mail" });
    }
    return json(200, { ok: true });
  }

  async function status(request) {
    const cfg = settings(env);
    if (request.method !== "GET") return json(405, { error: "method" });
    if (!cfg.stripeKey) return json(503, { error: "unavailable" });
    const id = new URL(request.url).searchParams.get("session_id") || "";
    if (!/^cs_[A-Za-z0-9_-]{6,200}$/.test(id)) return json(400, { error: "invalid" });
    let session, meta;
    try {
      session = await retrieveSession({ cfg, fetchImpl, id });
      meta = await applicationMeta(cfg, session);
    } catch (err) {
      console.error("status: Stripe", redact(err.message));
      return json(502, { error: "unreachable" });
    }
    if (meta.kind !== "application") return json(404, { error: "unknown" });
    const expired = session.status === "expired";
    // Rien de personnel : ni nom, ni adresse, ni numéro.
    return json(200, {
      paid: isFeePaid(session),
      processing: session.status === "complete" && session.payment_status !== "paid",
      expired,
      ...(expired && session.after_expiration?.recovery?.url ? { recovery: session.after_expiration.recovery.url } : {}),
      ref: meta.ref,
      program: meta.program,
      programName: PROGRAMS[meta.program]?.name || "",
      amount: session.amount_total,
      currency: String(session.currency || "usd").toUpperCase(),
    });
  }

  /** Lien court : une page au nom de l'université, puis la page de paiement Stripe au clic. */
  async function pay(request) {
    const cfg = settings(env);
    if (!["GET", "HEAD"].includes(request.method)) return json(405, { error: "method" });
    const { ref, lang, go } = readPayLink(request.url);
    if (!ref) return payPage(404, { lang, state: "unknown" });
    if (!go) return payPage(200, { lang, state: "ready", ref });
    if (!cfg.stripeKey) return payPage(503, { lang, state: "retry", ref });
    try {
      const found = await sessionsForRef({ cfg, fetchImpl, ref });
      if (!found.length) return payPage(404, { lang, state: "unknown", ref });
      const meta = found.find((s) => s.metadata?.ref === ref).metadata;
      // Jamais deux paiements : ni sur cette référence, ni pour la même personne et le même programme.
      if (found.some((s) => s.payment_status === "paid") || (meta.email
        && await findPaidApplication({ cfg, fetchImpl, dedupe: dedupeKey(String(meta.email).toLowerCase(), meta.program) }))) {
        return payPage(200, { lang, state: "paid", ref });
      }
      let url = payableUrl(found, now());
      // Après un rendez-vous pris des jours plus tard, la page préparée a expiré : on en rouvre une.
      if (!url && meta.email && PROGRAMS[meta.program]) {
        url = (await createCheckoutSession({ cfg, fetchImpl, ref, data: sessionData(meta), again: String(Math.floor(now() / 600000)) })).url;
      }
      if (url) return new Response(null, { status: 303, headers: { location: url, "cache-control": "no-store" } });
      return payPage(200, { lang, state: "expired", ref, apply: `${campaignUrl(cfg, lang, "apply")}?program=${meta.program}` });
    } catch (err) {
      console.error("lien de paiement", ref, redact(err.message));
      return payPage(502, { lang, state: "retry", ref });
    }
  }

  async function lead(request) {
    const cfg = settings(env);
    if (request.method !== "POST") return json(405, { error: "method" });
    let form;
    try { form = await request.formData(); } catch { return json(400, { error: "invalid" }); }
    if (!cfg.resendKey || !cfg.mailFrom || !cfg.admissionsEmail) {
      // Sans JavaScript, le formulaire d'intérêt attend une page, pas du JSON.
      return wantsPage(request) ? back(cfg, form.get("language"), "notify-error") : json(503, { error: "unavailable" });
    }
    if (form.get("_gotcha")) return json(400, { error: "invalid" });
    if (form.get("interest") === "on") return interest(request, cfg, form);
    // Plus de message « j'ai commencé, recontactez-moi » : seul le mode « Intérêt » est accepté ici.
    return json(400, { error: "invalid" });
  }

  const back = (cfg, language, anchor) =>
    new Response(null, { status: 303, headers: { location: `${campaignUrl(cfg, language, "apply")}#${anchor}` } });

  /** « Être informé de l'ouverture » : l'équipe d'abord, puis la confirmation à la personne.
      `confirmed` dit si cet e-mail est vraiment parti : la page ne l'annonce que dans ce cas. */
  async function interest(request, cfg, form) {
    const { errors, data } = validate(form);
    const fields = Object.fromEntries(["full_name", "email", "country", "program", ...(data.phone ? ["phone"] : [])]
      .filter((k) => errors[k]).map((k) => [k, errors[k]]));
    if (form.get("contact_consent") !== "on") fields.contact_consent = "consent";
    if (Object.keys(fields).length) {
      return wantsPage(request) ? back(cfg, data.language, "notify-error") : json(422, { error: "invalid_fields", fields });
    }
    const person = dedupeKey(data.email, data.program);
    const day = new Date(now()).toISOString().slice(0, 10);
    try {
      const mail = interestNotice(data);
      await sendMail({ cfg, fetchImpl, key: `interest-${person}-${day}-${sha256(mail.text).slice(0, 8)}`, to: cfg.admissionsEmail, replyTo: data.email, ...mail });
    } catch (err) {
      console.error("interest: e-mail équipe", redact(err.message));
      return wantsPage(request) ? back(cfg, data.language, "notify-error") : json(502, { error: "mail" });
    }
    let confirmed = true;
    try {
      // Une seule confirmation par adresse, programme et jour, quel que soit le nom saisi : le formulaire ne peut pas servir à inonder une boîte.
      await sendMail({ cfg, fetchImpl, key: `interest-confirm-${person}-${day}`, to: data.email, replyTo: cfg.admissionsEmail,
        ...interestConfirmation({ name: data.full_name, language: data.language, program: data.program, url: campaignUrl(cfg, data.language, data.program === "phd" ? "phd" : "master") }) });
    } catch (err) {
      // 409 : Resend a déjà envoyé cette confirmation aujourd'hui.
      confirmed = err.message === "resend 409";
      if (!confirmed) console.error("interest: confirmation", redact(err.message));
    }
    return wantsPage(request) ? back(cfg, data.language, confirmed ? "notified" : "noted") : json(200, { ok: true, confirmed });
  }

  return { apply, upload, webhook, status, lead, pay };
}
