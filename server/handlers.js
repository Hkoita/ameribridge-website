// Candidature en ligne : réception du dossier (formulaire + documents) puis confirmation du paiement.
//
//   POST /api/apply           reçoit le dossier, ouvre la page de paiement Stripe, envoie les documents à l'équipe
//   POST /api/stripe-webhook  Stripe confirme le paiement : message automatique au candidat et à l'équipe
//   GET  /api/status          la page de confirmation demande à Stripe si les frais sont réellement payés
//   POST /api/lead            personne qui a commencé et accepté d'être recontactée
import {
  json, clean, settings, validate, readDocuments, newReference, stableReference, sha256, dedupeKey, campaignUrl, PROGRAMS,
  createCheckoutSession, findPaidApplication, retrieveSession, sendConversion, verifyStripeSignature, sendMail,
} from "./shared.js";
import { studentConfirmation, adminReceived, adminPaid, paymentPending, paymentReminder, paymentFailed, leadNotice } from "./mails.js";

const wantsPage = (request) => (request.headers.get("accept") || "").includes("text/html");

export function createHandlers({ env = process.env, fetchImpl = fetch, now = () => Date.now() } = {}) {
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

    const { errors, data } = validate(form);
    const docs = await readDocuments(form);
    Object.assign(errors, docs.errors);
    if (Object.keys(errors).length) return fail(request, cfg, 422, "invalid_fields", errors, data);

    const campaign = data.flow === "2027";
    if (campaign && await findPaidApplication({ cfg, fetchImpl, dedupe: dedupeKey(data.email, data.program) })) {
      return fail(request, cfg, 409, "already_paid", undefined, data);
    }
    if (data.consent_ads) data.ua = clean(request.headers.get("user-agent"), 400);
    const ref = campaign && data.submission_id ? stableReference(`${data.submission_id}|${data.email}|${data.program}`) : newReference();
    let session;
    try {
      session = await createCheckoutSession({ cfg, fetchImpl, ref, data });
    } catch (err) {
      console.error("apply: Stripe", ref, err.message);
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
      console.error("apply: e-mail", ref, err.message);
      return fail(request, cfg, 502, "documents_not_sent", undefined, data);
    }
    if (campaign) {
      // Aide à finir le paiement ; son échec ne bloque pas la candidature.
      try {
        const pending = paymentPending({ ref, name: data.full_name, language: data.language, program: data.program, url: session.url });
        await sendMail({ cfg, fetchImpl, key: `pending-${ref}-${sha256(session.url).slice(0, 12)}`, to: data.email, replyTo: cfg.admissionsEmail, ...pending });
      } catch (err) {
        console.error("apply: e-mail d'attente", ref, err.message);
      }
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
    const paid = ["checkout.session.completed", "checkout.session.async_payment_succeeded"].includes(event.type);
    let session = event.data?.object;
    if (["checkout.session.expired", "checkout.session.async_payment_failed"].includes(event.type)) {
      return follow(cfg, event.type, session);
    }
    if (paid && session?.payment_status === "paid") {
      try {
        session = { ...session, metadata: await applicationMeta(cfg, session) };
      } catch (err) {
        console.error("webhook: session d'origine", session.recovered_from, err.message);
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
    try {
      const student = studentConfirmation({ ref, name: meta.full_name, language: meta.language, program: meta.program });
      await sendMail({ cfg, fetchImpl, key: `confirm-${ref}`, to: email, replyTo: cfg.admissionsEmail, ...student });
      const team = adminPaid({ ref, meta, amount: session.amount_total, sessionId: session.id, mode: event.livemode ? "live" : "test" });
      await sendMail({ cfg, fetchImpl, key: `paid-${ref}`, to: cfg.admissionsEmail, replyTo: email, ...team });
    } catch (err) {
      console.error("webhook: e-mail", ref, err.message);
      return json(500, { error: "mail" }); // Stripe réessaie plus tard
    }
    try {
      await sendConversion({ cfg, fetchImpl, session, email, time: Math.floor(now() / 1000) });
    } catch (err) {
      console.error("webhook: mesure", ref, err.message); // jamais bloquant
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
      console.error("webhook: relance", meta.ref, err.message);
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
      console.error("status: Stripe", err.message);
      return json(502, { error: "unreachable" });
    }
    if (meta.kind !== "application") return json(404, { error: "unknown" });
    const expired = session.status === "expired";
    // Rien de personnel : ni nom, ni adresse, ni numéro.
    return json(200, {
      paid: session.payment_status === "paid",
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
    if (!cfg.resendKey || !cfg.mailFrom || !cfg.admissionsEmail) return json(503, { error: "unavailable" });
    let form;
    try { form = await request.formData(); } catch { return json(400, { error: "invalid" }); }
    if (form.get("_gotcha") || form.get("follow_up") !== "on") return json(400, { error: "invalid" });
    const { errors, data } = validate(form);
    if (["full_name", "email", "phone", "country", "program"].some((k) => errors[k])) return json(422, { error: "invalid_fields" });
    try {
      const mail = leadNotice(data);
      const day = new Date(now()).toISOString().slice(0, 10);
      await sendMail({ cfg, fetchImpl, key: `lead-${dedupeKey(data.email, data.program)}-${day}-${sha256(mail.text).slice(0, 8)}`,
        to: cfg.admissionsEmail, replyTo: data.email, ...mail });
    } catch (err) {
      console.error("lead: e-mail", err.message);
      return json(502, { error: "mail" });
    }
    return json(200, { ok: true });
  }

  return { apply, webhook, status, lead };
}
