// Candidature en ligne : réception du dossier (formulaire + documents) puis confirmation du paiement.
//
//   POST /api/apply           reçoit le dossier, ouvre la page de paiement Stripe, envoie les documents à l'équipe
//   POST /api/stripe-webhook  Stripe confirme le paiement : message automatique au candidat et à l'équipe
import {
  json, settings, validate, readDocuments, newReference, createCheckoutSession, verifyStripeSignature, sendMail,
} from "./shared.js";
import { studentConfirmation, adminReceived, adminPaid } from "./mails.js";

const wantsPage = (request) => (request.headers.get("accept") || "").includes("text/html");

export function createHandlers({ env = process.env, fetchImpl = fetch, now = () => Date.now() } = {}) {
  const fail = (request, cfg, status, code, fields) => {
    if (wantsPage(request)) {
      return new Response(null, { status: 303, headers: { location: `${cfg.siteUrl}/english-program.html?apply=${code}#register` } });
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
    if (Object.keys(errors).length) return fail(request, cfg, 422, "invalid_fields", errors);

    const ref = newReference();
    const hasDiploma = docs.files.some((f) => f.field === "diploma");
    let session;
    try {
      session = await createCheckoutSession({ cfg, fetchImpl, ref, data, hasDiploma });
    } catch (err) {
      console.error("apply: Stripe", ref, err.message);
      return fail(request, cfg, 502, "payment_unavailable");
    }
    const attachments = docs.files.map((f) => {
      const name = `${ref}-${f.field === "id_document" ? "id-document" : "diploma"}.${f.ext}`;
      return { filename: name, content: Buffer.from(f.bytes).toString("base64"), name };
    });
    try {
      const mail = adminReceived({ ref, data, files: attachments });
      await sendMail({
        cfg, fetchImpl, key: `received-${ref}`, to: cfg.admissionsEmail, replyTo: data.email,
        subject: mail.subject, text: mail.text, html: mail.html,
        attachments: attachments.map(({ filename, content }) => ({ filename, content })),
      });
    } catch (err) {
      // Sans l'envoi des documents, on n'envoie pas le candidat payer.
      console.error("apply: e-mail", ref, err.message);
      return fail(request, cfg, 502, "documents_not_sent");
    }
    if (wantsPage(request)) return new Response(null, { status: 303, headers: { location: session.url } });
    return json(200, { url: session.url, ref });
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
    const session = event.data?.object;
    // Les autres paiements du compte Stripe (autres produits, ancien lien de paiement) ne nous concernent pas.
    if (!paid || session?.payment_status !== "paid" || session?.metadata?.kind !== "application" || !session.metadata.ref) {
      return json(200, { ignored: true });
    }
    const meta = session.metadata;
    const ref = meta.ref;
    const email = session.customer_details?.email || session.customer_email || meta.email;
    try {
      const student = studentConfirmation({ ref, name: meta.full_name, language: meta.language, diploma: meta.diploma === "yes" });
      await sendMail({ cfg, fetchImpl, key: `confirm-${ref}`, to: email, replyTo: cfg.admissionsEmail, ...student });
      const team = adminPaid({ ref, meta, amount: session.amount_total, sessionId: session.id, mode: event.livemode ? "live" : "test" });
      await sendMail({ cfg, fetchImpl, key: `paid-${ref}`, to: cfg.admissionsEmail, replyTo: email, ...team });
    } catch (err) {
      console.error("webhook: e-mail", ref, err.message);
      return json(500, { error: "mail" }); // Stripe réessaie plus tard
    }
    return json(200, { ok: true });
  }

  return { apply, webhook };
}
