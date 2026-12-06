// Textes des e-mails. Seuls des faits déjà publiés sur le site y figurent.
import { escapeHtml as h, PROGRAMS, PREP_START } from "./shared.js";

const PHONE = "+1 (302) 293-7499";
const EMAIL = "contact@ameribridge-univ.org";
const ADDRESS = "1201 North Market Street, Suite 111-P25, Wilmington, DE 19801, United States";

const wrap = (inner) => `<!doctype html><html><body style="margin:0;background:#f3f6f8;font-family:Arial,Helvetica,sans-serif;color:#10243a">
<div style="max-width:560px;margin:0 auto;padding:24px 16px">
<div style="background:#001f3f;color:#fff;padding:18px 22px;border-radius:12px 12px 0 0;font-size:18px;font-weight:bold">AmeriBridge University</div>
<div style="background:#fff;padding:24px 22px;border-radius:0 0 12px 12px;line-height:1.55;font-size:15px">${inner}</div>
<p style="font-size:12px;color:#5a6b7d;text-align:center">${h(ADDRESS)}</p></div></body></html>`;

/** Message automatique envoyé au candidat dès que le paiement est confirmé. */
export function studentConfirmation({ ref, name, language, program }) {
  const fr = language === "fr";
  const p = PROGRAMS[program] || PROGRAMS.mgph;
  const start = fr
    ? (p.startFr ? ` Le programme débute le ${p.startFr}.` : " La date de début du programme vous sera communiquée.")
    : (p.start ? ` The program starts on ${p.start}.` : " The program start date will be given to you.");
  const copy = fr ? {
    hello: `Bonjour ${name},`,
    lead: `Nous avons bien reçu votre candidature au ${p.fr} d’AmeriBridge University.`,
    path: `Votre parcours commence par la préparation en anglais, à partir du ${PREP_START.fr}.${start}`,
    ref: "Référence",
    received: "Reçu : vos informations, votre CV, vos diplômes, vos relevés de notes, vos éventuels autres documents et le paiement des frais de candidature (20 $ US).",
    next: "Et maintenant ?",
    nextText: "La commission d’admission évalue votre dossier de candidature. Si nécessaire, elle peut solliciter un entretien d’évaluation avec vous et/ou demander des documents complémentaires avant de se prononcer sur votre admission définitive. La décision vous est communiquée par une lettre officielle d’admission. Viennent ensuite le paiement des frais de scolarité, avec un reçu officiel, puis votre inscription et votre accès à la plateforme d’apprentissage (LMS).",
    rule: "Les frais de candidature sont non remboursables. Leur paiement ne vaut pas admission.",
    ask: `Une question ? WhatsApp ${PHONE} ou ${EMAIL}. Indiquez votre référence ${ref}.`,
    subject: `Nous avons bien reçu votre candidature (${ref})`,
  } : {
    hello: `Hello ${name},`,
    lead: `We have received your application to the ${p.name} at AmeriBridge University.`,
    path: `Your path begins with English preparation, starting ${PREP_START.en}.${start}`,
    ref: "Reference",
    received: "Received: your details, your CV, your diplomas, your transcripts, any other documents you added and your application fee payment (USD 20).",
    next: "What happens next",
    nextText: "The Admissions Committee evaluates your application. If necessary, it may invite you to an evaluation interview and/or ask for additional documents before deciding on your final admission. You receive its decision in an official admission letter. Then come tuition payment, with an official receipt, and your student registration and access to the learning platform (LMS).",
    rule: "The application fee is non-refundable, and paying it is not an admission.",
    ask: `Questions? WhatsApp ${PHONE} or ${EMAIL}. Quote your reference ${ref}.`,
    subject: `We have received your application (${ref})`,
  };
  const text = [copy.hello, "", copy.lead, copy.path, "", `${copy.ref}${fr ? " :" : ":"} ${ref}`, copy.received, "", copy.next, copy.nextText, copy.rule, "", copy.ask, "", "AmeriBridge University", ADDRESS].join("\n");
  return {
    subject: copy.subject,
    text,
    html: wrap(`<p>${h(copy.hello)}</p><p><strong>${h(copy.lead)}</strong></p><p>${h(copy.path)}</p>
<p style="background:#eef6f9;padding:12px 14px;border-radius:8px">${copy.ref}${fr ? " :" : ":"} <strong>${ref}</strong><br>${h(copy.received)}</p>
<p><strong>${h(copy.next)}</strong><br>${h(copy.nextText)}</p>
<p>${h(copy.rule)}</p>
<p>${h(copy.ask)}</p>`),
  };
}

const programName = (code) => PROGRAMS[code]?.name || code || "-";

const detailLines = (d) => [
  `Program: ${programName(d.program)}`,
  `Name: ${d.full_name}`,
  `E-mail: ${d.email}`,
  `WhatsApp / phone: ${d.phone}`,
  `Country of residence: ${d.country}`,
  `Highest degree: ${d.highest_degree}`,
  `Profession: ${d.profession}`,
  `English level (self-assessed): ${d.english_level}`,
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
    "Motivation:",
    data.motivation || "-",
    ...(data.research_summary ? ["", "Research project (summary):", data.research_summary] : []),
    "",
    `Attached: ${files.map((f) => f.name).join(", ")}`,
  ].join("\n");
  return {
    subject: `[${ref}] ${programName(data.program)}: application received, awaiting payment (${data.full_name})`,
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
    "",
    "The documents are attached to the first e-mail with this reference.",
    `Stripe session: ${sessionId}`,
    "The applicant has been sent the automatic confirmation.",
  ].join("\n");
  return {
    subject: `[${ref}] PAID, ${programName(meta.program)}: ${meta.full_name}`,
    text,
    html: wrap(`<pre style="white-space:pre-wrap;font-family:inherit">${h(text)}</pre>`),
  };
}
