// Textes des e-mails. Seuls des faits déjà publiés sur le site y figurent.
import { escapeHtml as h } from "./shared.js";

const PHONE = "+1 (302) 293-7499";
const EMAIL = "contact@ameribridge-univ.org";
const ADDRESS = "1201 North Market Street, Suite 111, Wilmington, DE 19801, United States";

const wrap = (inner) => `<!doctype html><html><body style="margin:0;background:#f3f6f8;font-family:Arial,Helvetica,sans-serif;color:#10243a">
<div style="max-width:560px;margin:0 auto;padding:24px 16px">
<div style="background:#001f3f;color:#fff;padding:18px 22px;border-radius:12px 12px 0 0;font-size:18px;font-weight:bold">AmeriBridge University</div>
<div style="background:#fff;padding:24px 22px;border-radius:0 0 12px 12px;line-height:1.55;font-size:15px">${inner}</div>
<p style="font-size:12px;color:#5a6b7d;text-align:center">${h(ADDRESS)}</p></div></body></html>`;

/** Message automatique envoyé au candidat dès que le paiement est confirmé. */
export function studentConfirmation({ ref, name, language, diploma }) {
  const fr = language === "fr";
  const docs = fr
    ? `votre pièce d’identité${diploma ? ", votre dernier diplôme" : ""}`
    : `your ID document${diploma ? ", your latest diploma" : ""}`;
  if (fr) {
    const lines = [
      `Bonjour ${name},`,
      "",
      "Nous avons bien reçu votre dossier de candidature au programme d’anglais d’AmeriBridge University (session du 18 janvier 2027).",
      "",
      `Référence : ${ref}`,
      `Reçu : vos informations, ${docs} et le paiement des frais de candidature (20 $ US).`,
      "",
      "Et maintenant ?",
      "Notre équipe examine votre candidature et vous contacte par e-mail, téléphone ou WhatsApp. Le tarif de la formation et ses modalités vous sont communiqués avant tout paiement de la formation.",
      "Les frais de candidature sont non remboursables, et leur paiement ne vaut pas admission.",
      "",
      `Une question ? WhatsApp ${PHONE} ou ${EMAIL}. Indiquez votre référence ${ref}.`,
      "",
      "AmeriBridge University",
      ADDRESS,
    ];
    return {
      subject: `Nous avons bien reçu votre dossier (${ref})`,
      text: lines.join("\n"),
      html: wrap(`<p>Bonjour ${h(name)},</p><p><strong>Nous avons bien reçu votre dossier de candidature</strong> au programme d’anglais d’AmeriBridge University (session du 18 janvier 2027).</p>
<p style="background:#eef6f9;padding:12px 14px;border-radius:8px">Référence : <strong>${ref}</strong><br>Reçu : vos informations, ${h(docs)} et le paiement des frais de candidature (20 $ US).</p>
<p><strong>Et maintenant ?</strong><br>Notre équipe examine votre candidature et vous contacte par e-mail, téléphone ou WhatsApp. Le tarif de la formation et ses modalités vous sont communiqués avant tout paiement de la formation.</p>
<p>Les frais de candidature sont non remboursables, et leur paiement ne vaut pas admission.</p>
<p>Une question ? WhatsApp ${PHONE} ou <a href="mailto:${EMAIL}">${EMAIL}</a>. Indiquez votre référence ${ref}.</p>`),
    };
  }
  const lines = [
    `Hello ${name},`,
    "",
    "We have received your application to the AmeriBridge University English Program (session starting January 18, 2027).",
    "",
    `Reference: ${ref}`,
    `Received: your details, ${docs} and your application fee payment (USD 20).`,
    "",
    "What happens next",
    "Our team reviews your application and contacts you by e-mail, phone or WhatsApp. Tuition and its payment terms are given to you before you pay any tuition.",
    "The application fee is non-refundable, and paying it is not an admission.",
    "",
    `Questions? WhatsApp ${PHONE} or ${EMAIL}. Quote your reference ${ref}.`,
    "",
    "AmeriBridge University",
    ADDRESS,
  ];
  return {
    subject: `We have received your application (${ref})`,
    text: lines.join("\n"),
    html: wrap(`<p>Hello ${h(name)},</p><p><strong>We have received your application</strong> to the AmeriBridge University English Program (session starting January 18, 2027).</p>
<p style="background:#eef6f9;padding:12px 14px;border-radius:8px">Reference: <strong>${ref}</strong><br>Received: your details, ${h(docs)} and your application fee payment (USD 20).</p>
<p><strong>What happens next</strong><br>Our team reviews your application and contacts you by e-mail, phone or WhatsApp. Tuition and its payment terms are given to you before you pay any tuition.</p>
<p>The application fee is non-refundable, and paying it is not an admission.</p>
<p>Questions? WhatsApp ${PHONE} or <a href="mailto:${EMAIL}">${EMAIL}</a>. Quote your reference ${ref}.</p>`),
  };
}

const detailLines = (d) => [
  `Name: ${d.full_name}`,
  `E-mail: ${d.email}`,
  `WhatsApp / phone: ${d.phone}`,
  `Country of residence: ${d.country}`,
  `English level: ${d.english_level}`,
  `Main goal: ${d.learning_goal || "-"}`,
  `Language of the site: ${d.language}`,
  `Came from: ${d.source || "-"}`,
];

/** Pour l'équipe : dossier reçu avec ses documents, paiement pas encore fait. */
export function adminReceived({ ref, data, files }) {
  const text = [
    `New application ${ref}. Payment is NOT confirmed yet: a second e-mail follows when Stripe confirms it.`,
    "",
    ...detailLines(data),
    "",
    "Message from the applicant:",
    data.motivation || "-",
    "",
    `Attached: ${files.map((f) => f.name).join(", ")}`,
  ].join("\n");
  return {
    subject: `[${ref}] Application received, awaiting payment: ${data.full_name}`,
    text,
    html: wrap(`<p><strong>New application ${ref}</strong><br>Payment is <strong>not confirmed yet</strong>: a second e-mail follows when Stripe confirms it.</p><pre style="white-space:pre-wrap;font-family:inherit">${h(text.split("\n").slice(2).join("\n"))}</pre>`),
  };
}

/** Pour l'équipe : paiement confirmé par Stripe. */
export function adminPaid({ ref, meta, amount, sessionId, mode }) {
  const text = [
    `Application ${ref}: PAYMENT CONFIRMED by Stripe (USD ${(amount / 100).toFixed(2)}${mode === "live" ? "" : ", TEST MODE"}).`,
    "",
    ...detailLines(meta),
    `Latest diploma sent: ${meta.diploma === "yes" ? "yes" : "no"}`,
    "",
    "The documents are attached to the first e-mail with this reference.",
    `Stripe session: ${sessionId}`,
    "The applicant has been sent the automatic confirmation.",
  ].join("\n");
  return {
    subject: `[${ref}] PAID: ${meta.full_name}`,
    text,
    html: wrap(`<pre style="white-space:pre-wrap;font-family:inherit">${h(text)}</pre>`),
  };
}
