// Candidature en ligne : réception du dossier (formulaire + documents) puis confirmation du paiement.
//
//   POST /api/apply           reçoit le dossier, ouvre la page de paiement Stripe, met les documents de côté
//                             (e-mail « non soumis » à l'équipe). Le candidat ne reçoit rien avant d'avoir payé.
//   POST /api/stripe-webhook  Stripe confirme le paiement : la candidature est soumise, message au candidat et à l'équipe ;
//                             paiement refusé (payment_intent.payment_failed) : message d'aide avec le lien pour réessayer
//   GET  /api/status          la page de confirmation demande à Stripe si les frais sont réellement payés
//   POST /api/lead            personne qui demande à être informée de l'ouverture (mode « interest »)
import {
  json, clean, settings, validate, readDocuments, newReference, stableReference, sha256, dedupeKey, campaignUrl, PROGRAMS, FEE_CENTS,
  redact, createCheckoutSession, findPaidApplication, paidIntents, isFeePaid, wasNotified, markNotified,
  retrieveSession, sessionForIntent, sendConversion, verifyStripeSignature, sendMail,
} from "./shared.js";
import { studentConfirmation, adminReceived, adminPaid, adminCheckPayment, paymentReminder, paymentFailed, interestNotice, interestConfirmation } from "./mails.js";
import { MODE } from "./campaign.js";

const wantsPage = (request) => (request.headers.get("accept") || "").includes("text/html");

export function createHandlers({ env = process.env, fetchImpl = fetch, now = () => Date.now(), mode = MODE } = {}) {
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
    const docs = await readDocuments(form);
    Object.assign(errors, docs.errors);
    if (Object.keys(errors).length) return fail(request, cfg, 422, "invalid_fields", errors, data);

    const campaign = data.flow === "2027";
    if (await findPaidApplication({ cfg, fetchImpl, dedupe: dedupeKey(data.email, data.program) })) {
      return fail(request, cfg, 409, "already_paid", undefined, data);
    }
    if (data.consent_ads) data.ua = clean(request.headers.get("user-agent"), 400);
    const ref = campaign && data.submission_id ? stableReference(`${data.submission_id}|${data.email}|${data.program}`) : newReference();
    let session;
    try {
      session = await createCheckoutSession({ cfg, fetchImpl, ref, data });
    } catch (err) {
      console.error("apply: Stripe", ref, redact(err.message));
      return fail(request, cfg, 502, "payment_unavailable", undefined, data);
    }
    const attachments = docs.files.map((f) => {
      const name = `${ref}-${f.label}.${f.ext}`;
      return { filename: name, content: Buffer.from(f.bytes).toString("base64"), name };
    });
    try {
      const mail = adminReceived({ ref, data, files: attachments });
      // Campagne : la clé suit le contenu, pour qu'un renvoi identique ne produise pas de doublon.
      const fingerprint = campaign ? `-${sha256([mail.text, ...attachments.map((a) => sha256(a.content))].join("|")).slice(0, 16)}` : "";
      await sendMail({
        cfg, fetchImpl, key: `received-${ref}${fingerprint}`, to: cfg.admissionsEmail, replyTo: data.email,
        subject: mail.subject, text: mail.text, html: mail.html,
        attachments: attachments.map(({ filename, content }) => ({ filename, content })),
      });
    } catch (err) {
      // Sans l'envoi des documents, on n'envoie pas le candidat payer.
      console.error("apply: e-mail", ref, redact(err.message));
      return fail(request, cfg, 502, "documents_not_sent", undefined, data);
    }
    if (wantsPage(request)) return new Response(null, { status: 303, headers: { location: session.url } });
    return json(200, { url: session.url, ref, session: session.id });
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
      const team = adminPaid({ ref, meta, amount: FEE_CENTS, sessionId: session.id, mode: event.livemode ? "live" : "test", others });
      await sendMail({ cfg, fetchImpl, key: `paid-${ref}`, to: cfg.admissionsEmail, replyTo: email, ...team });
    } catch (err) {
      console.error("webhook: e-mail", ref, redact(err.message));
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
    const page = `${campaignUrl(cfg, sm.language, "apply")}?program=${sm.program}`;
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
    if (meta.kind !== "application" || meta.flow !== "2027" || !meta.ref || session.payment_status === "paid" || session.recovered_from) {
      return json(200, { ignored: true });
    }
    const email = session.customer_details?.email || session.customer_email || meta.email;
    const about = { ref: meta.ref, name: meta.full_name, language: meta.language };
    if (cfg.stripeKey && await findPaidApplication({ cfg, fetchImpl, dedupe: dedupeKey(String(email).toLowerCase(), meta.program) })) {
      return json(200, { ignored: true });
    }
    const failed = type === "checkout.session.async_payment_failed";
    const page = `${campaignUrl(cfg, meta.language, "apply")}?program=${meta.program}`;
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

  return { apply, webhook, status, lead };
}
