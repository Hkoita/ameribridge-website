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

/** Un « nom » qui contient un lien ne part jamais dans un e-mail à notre en-tête. */
const greetable = (name) => (name.length <= 60 && !/[/@<>:]|www\.|\.(com|net|org|info|xyz|ru|top|io|co)\b/i.test(name) ? name : "");

/** Message automatique envoyé au candidat dès que le paiement est confirmé. */
export function studentConfirmation({ ref, name, language, program }) {
  const fr = language === "fr";
  const p = PROGRAMS[program] || PROGRAMS.mgph;
  const start = fr
    ? (p.startFr ? ` Le programme débute le ${p.startFr}.` : " La date de début du programme vous sera communiquée.")
    : (p.start ? ` The program starts on ${p.start}.` : " The program start date will be given to you.");
  const copy = fr ? {
    hello: `Bonjour ${name},`,
    lead: `Votre candidature au ${p.fr} d’AmeriBridge University est soumise. Notre équipe des admissions va maintenant l’examiner.`,
    path: p.english ? `Le programme commence le ${PREP_START.fr}.` : `Votre parcours commence par la préparation en anglais, à partir du ${PREP_START.fr}.${start}`,
    ref: "Référence",
    received: "Reçu : vos informations, votre CV et votre pièce d’identité, votre dernier diplôme, vos éventuels documents liés à la formation et le paiement des frais de candidature (20 $ US).",
    next: "Et maintenant ?",
    nextText: "La commission d’admission évalue votre dossier de candidature. Si nécessaire, elle peut solliciter un entretien d’évaluation avec vous et/ou demander des documents complémentaires avant de se prononcer sur votre admission définitive. La décision vous est communiquée par une lettre officielle d’admission. Viennent ensuite le paiement des frais de scolarité, avec un reçu officiel, puis votre inscription et votre accès à la plateforme d’apprentissage (LMS).",
    rule: "Les frais de candidature sont non remboursables. Leur paiement ne vaut pas admission.",
    ask: `Une question ? WhatsApp ${PHONE} ou ${EMAIL}. Indiquez votre référence ${ref}.`,
    subject: `Candidature soumise (${ref})`,
  } : {
    hello: `Hello ${name},`,
    lead: `Your application to the ${p.name} at AmeriBridge University has been successfully submitted. Our admissions team will now review it.`,
    path: p.english ? `The program starts on ${PREP_START.en}.` : `Your path begins with English preparation, starting ${PREP_START.en}.${start}`,
    ref: "Reference",
    received: "Received: your details, your CV and ID, your last diploma, any documents related to your program you added and your application fee payment (USD 20).",
    next: "What happens next",
    nextText: "The Admissions Committee evaluates your application. If necessary, it may invite you to an evaluation interview and/or ask for additional documents before deciding on your final admission. You receive its decision in an official admission letter. Then come tuition payment, with an official receipt, and your student registration and access to the learning platform (LMS).",
    rule: "The application fee is non-refundable, and paying it is not an admission.",
    ask: `Questions? WhatsApp ${PHONE} or ${EMAIL}. Quote your reference ${ref}.`,
    subject: `Application successfully submitted (${ref})`,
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
  ...(d.flow === "2027" ? [`Landing page: Admissions 2027`, `Wants news about programs: ${d.marketing_consent ? "yes" : "no"}`] : []),
];

/** Au candidat, dès l'envoi : dossier reçu, prendre rendez-vous, rien à payer avant cet échange. */
export function applicationReceived({ ref, name, language, program, url, call = "" }) {
  const fr = language === "fr";
  const p = PROGRAMS[program] || PROGRAMS.mgph;
  const who = greetable(name);
  const copy = fr ? {
    subject: call ? `Candidature reçue (${ref})` : `Candidature reçue (${ref}) : prenez rendez-vous`,
    hello: who ? `Bonjour ${who},` : "Bonjour,",
    lead: `Nous avons bien reçu votre candidature au ${p.fr} d’AmeriBridge University.`,
    next: call ? `Prochaine étape : votre rendez-vous. Un conseiller vous appelle sur WhatsApp, à l’heure choisie, pour parler de votre projet (30 minutes). L’appel vient du ${PHONE}. Le jour et l’heure sont dans l’e-mail de Calendly ; pour les changer, utilisez le lien de cet e-mail.`
      : "Prochaine étape : prenez rendez-vous avec un conseiller pour parler de votre projet. C’est un appel audio WhatsApp de 30 minutes.",
    again: "Vous n’avez pas reçu l’e-mail de Calendly ? Prenez rendez-vous ici",
    label: "Prendre rendez-vous",
    ref: "Référence",
    money: "Vous n’avez rien à payer maintenant. Les frais de candidature (20 $ US, non remboursables) se paient après cet échange, avec le lien que le conseiller vous envoie. Votre candidature est ensuite soumise à la commission d’admission. Ce message ne vaut pas admission.",
    ask: `Une question ? WhatsApp ${PHONE} ou ${EMAIL}. Indiquez votre référence ${ref}.`,
    stray: "Vous n’êtes pas à l’origine de cette candidature ? Ignorez ce message.",
  } : {
    subject: call ? `Application received (${ref})` : `Application received (${ref}): book your call`,
    hello: who ? `Hello ${who},` : "Hello,",
    lead: `We have received your application to the ${p.name} at AmeriBridge University.`,
    next: call ? `Next step: your advisor call. An advisor calls you on WhatsApp at the time you chose, to talk about your project (30 minutes). The call comes from ${PHONE}. The day and time are in the Calendly e-mail; to change them, use the link in that e-mail.`
      : "Next step: book a call with an advisor to talk about your project. It is a 30-minute WhatsApp voice call.",
    again: "No e-mail from Calendly? Book your call here",
    label: "Book my call",
    ref: "Reference",
    money: "You have nothing to pay now. The application fee (USD 20, non-refundable) is paid after that call, with the link the advisor sends you. Your application then goes to the Admissions Committee. This message is not an admission.",
    ask: `Questions? WhatsApp ${PHONE} or ${EMAIL}. Quote your reference ${ref}.`,
    stray: "You did not send this application? Please ignore this message.",
  };
  const label = `${copy.ref}${fr ? " :" : ":"} ${ref}`;
  // Rendez-vous confirmé par Calendly : pas de lien, pour ne pas réserver deux fois.
  const action = call === "booked" ? null : { text: call ? copy.again : copy.label, big: !call };
  return {
    subject: copy.subject,
    text: [copy.hello, "", copy.lead, label, "", copy.next, ...(action ? [`${action.text}${fr ? " :" : ":"} ${url}`] : []), "", copy.money, "", copy.ask, copy.stray, "", "AmeriBridge University", ADDRESS].join("\n"),
    html: wrap(`<p>${h(copy.hello)}</p><p><strong>${h(copy.lead)}</strong></p>
<p style="background:#eef6f9;padding:12px 14px;border-radius:8px">${h(label)}</p>
<p>${h(copy.next)}</p>
${!action ? "" : action.big ? `<p><a href="${h(url)}" style="display:inline-block;background:#f2bb26;color:#001f3f;font-weight:bold;text-decoration:none;padding:12px 20px;border-radius:0 0 14px 0">${h(action.text)}</a></p>` : `<p><a href="${h(url)}">${h(action.text)}</a></p>`}
<p>${h(copy.money)}</p><p>${h(copy.ask)}</p><p style="font-size:13px;color:#5a6b7d">${h(copy.stray)}</p>`),
  };
}

/** Pour l'équipe, à l'envoi : le dossier. Rien n'est payé : l'échange avec un conseiller vient d'abord. */
export function adminReceived({ ref, data, files, payLink = "", split = false }) {
  const note = data.call_ref && data.call_ref !== ref ? `${data.call_ref}, written before the applicant changed an answer` : ref;
  const todo = [
    `APPLICATION RECEIVED, fee not paid yet. ${{
      booked: `Advisor call: BOOKED in the form. The day and time are in the Calendly e-mail (reference ${note}).`,
      told: `Advisor call: the applicant says it is booked in another tab. Check the Calendly e-mails (${data.email}).`,
    }[data.call] || `Advisor call: NOT BOOKED yet. The applicant is asked to book a call with an advisor: look for the Calendly e-mail (reference ${ref}).`}`,
    payLink ? `After the call, send this payment link (USD 20): ${payLink}`
      : "WARNING: the payment link could not be prepared (Stripe did not answer). Ask the applicant to send the form again before paying.",
  ];
  const names = files.map((f) => f.name).join(", ");
  const text = [
    ...todo,
    "",
    ...detailLines(data),
    "",
    "Motivation:",
    data.motivation || "-",
    ...(data.research_summary ? ["", "Research project (summary):", data.research_summary] : []),
    "",
    split ? `Documents (one e-mail each, they follow this one): ${names}` : `Attached: ${names}`,
  ].join("\n");
  return {
    subject: `[${ref}] APPLICATION RECEIVED (call, then payment), ${programName(data.program)}: ${data.full_name}`,
    text,
    html: wrap(`<p style="background:#eef6f9;padding:12px 14px;border-radius:8px"><strong>${h(todo[0])}</strong><br>${h(todo[1])}</p><pre style="white-space:pre-wrap;font-family:inherit">${h(text.split("\n").slice(3).join("\n"))}</pre>`),
  };
}

/** Où sont les documents : joints, envoyés à part, introuvables, ou (sans coffre) dans l'e-mail précédent. */
const documentLines = (ref, documents) => {
  if (!documents) return [`The documents are attached to the earlier e-mail with the reference ${ref}.`];
  const { names, split, missing, folder } = documents;
  return [
    ...(names.length ? [split ? `Documents (one e-mail each, they follow this one): ${names.join(", ")}` : `Attached: ${names.join(", ")}`] : []),
    ...(missing.length ? [`WARNING: could not find these documents: ${missing.join(", ")}. Ask the applicant to send them.`] : []),
    `Copy kept 45 days in Vercel storage “ameribridge-candidatures”, folder ${folder}`,
  ];
};

/** Un document envoyé seul quand le dossier est trop lourd pour un seul e-mail. */
export function adminDocument({ ref, meta, filename, index, count }) {
  const text = `Application ${ref} (${meta.full_name}): document ${index} of ${count}, ${filename}.`;
  return {
    subject: `[${ref}] Document ${index}/${count}: ${meta.full_name}`,
    text,
    html: wrap(`<p>${h(text)}</p>`),
  };
}

/** Pour l'équipe : paiement confirmé par Stripe, la candidature est soumise. */
export function adminPaid({ ref, meta, amount, sessionId, mode, others = [], documents }) {
  const text = [
    `Application ${ref}: SUBMITTED. Payment confirmed by Stripe (USD ${(amount / 100).toFixed(2)}${mode === "live" ? "" : ", TEST MODE"}).`,
    ...(others.length ? ["", `WARNING: another successful payment exists for this person and program (${others.join(", ")}). Check for a double charge and refund it in Stripe.`] : []),
    "",
    ...detailLines(meta),
    ...(meta.motivation ? ["", "Motivation:", meta.motivation] : []),
    ...(meta.research_summary ? ["", "Research project (summary):", meta.research_summary] : []),
    "",
    ...documentLines(ref, documents),
    `Stripe session: ${sessionId}`,
    "The applicant has been sent the automatic confirmation.",
  ].join("\n");
  return {
    subject: `[${ref}] APPLICATION SUBMITTED (paid), ${programName(meta.program)}: ${meta.full_name}`,
    text,
    html: wrap(`<pre style="white-space:pre-wrap;font-family:inherit">${h(text)}</pre>`),
  };
}

/** Pour l'équipe : Stripe annonce un paiement qui n'est pas de 20 $ US. Rien n'a été confirmé au candidat. */
export function adminCheckPayment({ ref, meta, session }) {
  const text = [
    `Application ${ref}: CHECK THIS PAYMENT IN STRIPE. It is marked paid but is not USD 20.00 (amount ${session.amount_total}, currency ${session.currency}).`,
    "Nothing has been confirmed to the applicant.",
    "",
    ...detailLines(meta),
    "",
    ...(meta.vault ? [`Documents: Vercel storage “ameribridge-candidatures”, folder candidatures/${meta.vault}/ (kept 45 days).`] : []),
    `Stripe session: ${session.id}`,
  ].join("\n");
  return {
    subject: `[${ref}] Payment to check: ${meta.full_name}`,
    text,
    html: wrap(`<pre style="white-space:pre-wrap;font-family:inherit">${h(text)}</pre>`),
  };
}

// ---------------------------------------------------------------- campagne Admissions 2027
/* Messages liés à la candidature en cours (jamais de publicité). */
const note = ({ fr, subject, name, lines, link, label, ref }) => {
  const hello = fr ? `Bonjour ${name},` : `Hello ${name},`;
  const ask = fr ? `Une question ? WhatsApp ${PHONE} ou ${EMAIL}. Indiquez votre référence ${ref}.`
    : `Questions? WhatsApp ${PHONE} or ${EMAIL}. Quote your reference ${ref}.`;
  return {
    subject,
    text: [hello, "", ...lines, "", `${label}${fr ? " :" : ":"} ${link}`, "", ask, "", "AmeriBridge University", ADDRESS].join("\n"),
    html: wrap(`<p>${h(hello)}</p>${lines.map((line) => `<p>${h(line)}</p>`).join("")}
<p><a href="${h(link)}" style="display:inline-block;background:#f2bb26;color:#001f3f;font-weight:bold;text-decoration:none;padding:12px 20px;border-radius:0 0 14px 0">${h(label)}</a></p>
<p>${h(ask)}</p>`),
  };
};

/** La page de paiement a expiré sans paiement : lien de reprise fourni par Stripe, envoyé une seule fois. */
export function paymentReminder({ ref, name, language, url }) {
  const fr = language === "fr";
  return note({
    fr, ref, name, link: url,
    subject: fr ? `Votre candidature attend son paiement (${ref})` : `Your application is waiting for payment (${ref})`,
    label: fr ? "Reprendre le paiement" : "Resume the payment",
    lines: fr
      ? ["Votre candidature n’est pas soumise : les frais de candidature (20 $ US, non remboursables) n’ont pas été payés.", "Si vous souhaitez toujours candidater, reprenez le paiement ci-dessous. Sinon, rien à faire : ce rappel n’est envoyé qu’une fois."]
      : ["Your application is not submitted: the application fee (USD 20, non-refundable) has not been paid.", "If you still wish to apply, resume the payment below. Otherwise there is nothing to do: this reminder is sent only once."],
  });
}

/** Paiement refusé. Avec `retry`, le lien rouvre la même page de paiement (les documents sont déjà reçus). */
export function paymentFailed({ ref, name, language, url, retry = false }) {
  const fr = language === "fr";
  return note({
    fr, ref, name, link: url,
    subject: fr ? `Le paiement n’a pas abouti (${ref})` : `The payment did not go through (${ref})`,
    label: fr ? "Réessayer le paiement" : "Try the payment again",
    lines: retry
      ? (fr
        ? ["Votre paiement des frais de candidature n’a pas abouti : votre candidature n’est pas encore soumise.", "Rien à saisir de nouveau, il ne manque que le paiement. Vérifiez que votre carte ou votre portefeuille a les fonds nécessaires et autorise les paiements internationaux en ligne, ou essayez un autre moyen de paiement.", "Si vous avez été débité, ne payez pas à nouveau : écrivez-nous."]
        : ["Your application fee payment did not go through, so your application is not submitted yet.", "Nothing to fill in again: only the payment is missing. Check that your card or wallet has enough funds and allows international online payments, or try another payment method.", "If you were charged, do not pay again: write to us."])
      : (fr
        ? ["Votre paiement des frais de candidature n’a pas abouti, et votre candidature n’est pas encore complète.", "Vérifiez que votre carte autorise les paiements internationaux en ligne, ou essayez une autre carte. Si vous avez été débité, ne payez pas à nouveau : écrivez-nous."]
        : ["Your application fee payment did not go through, so your application is not complete yet.", "Check that your card allows online international payments, or try another card. If you were charged, do not pay again: write to us."]),
  });
}

// ---------------------------------------------------------------- mode « Intérêt »
/** Pour l'équipe : une personne demande à être informée de l'ouverture des candidatures. */
export function interestNotice(d) {
  const text = [
    "Someone asked to be notified when applications open. This is not an application: no documents, no payment.",
    `They agreed to be contacted by e-mail${d.phone ? " and WhatsApp" : " only"} about the opening and this program.`,
    "",
    `Program: ${programName(d.program)}`,
    `Name: ${d.full_name}`,
    `E-mail: ${d.email}`,
    `WhatsApp: ${d.phone || "-"}`,
    `Country of residence: ${d.country}`,
    `Language: ${d.language}`,
    `Came from: ${d.source || "-"}`,
  ].join("\n");
  return {
    subject: `Interest, ${programName(d.program)}: ${d.full_name}`,
    text,
    html: wrap(`<pre style="white-space:pre-wrap;font-family:inherit">${h(text)}</pre>`),
  };
}

/** Confirmation à la personne : ce qu'elle a demandé, ce que cela ne vaut pas, et comment arrêter. */
export function interestConfirmation({ name, language, program, url }) {
  const fr = language === "fr";
  const p = PROGRAMS[program] || PROGRAMS.mgph;
  const who = greetable(name);
  const stop = `mailto:${EMAIL}?subject=${encodeURIComponent(fr ? "Ne plus recevoir ces e-mails" : "Unsubscribe")}`;
  const copy = fr ? {
    subject: who ? `C’est noté, ${who}` : "C’est noté",
    hello: who ? `Bonjour ${who},` : "Bonjour,",
    lead: `Vous souhaitez être informé de l’ouverture des candidatures pour : ${p.fr}. C’est noté.`,
    rule: "C’est gratuit et sans engagement. Aucun paiement ne vous est demandé, et cela ne vaut pas admission.",
    next: "En attendant, voici le programme, les conditions et les frais",
    label: "Voir le programme et les frais",
    ask: `Une question ? Répondez à cet e-mail ou écrivez-nous sur WhatsApp : ${PHONE}.`,
    sign: "L’équipe des admissions, AmeriBridge University",
    stop: "Ne plus recevoir ces e-mails",
    stopText: `Pour ne plus recevoir ces e-mails, écrivez à ${EMAIL}.`,
  } : {
    subject: who ? `You’re on the list, ${who}` : "You’re on the list",
    hello: who ? `Hello ${who},` : "Hello,",
    lead: `You asked to be notified when applications open for: ${p.name}. It’s noted.`,
    rule: "It is free and without commitment. No payment is requested, and this is not an admission.",
    next: "In the meantime, here are the program, the requirements and the fees",
    label: "See the program and the fees",
    ask: `Questions? Reply to this e-mail or write to us on WhatsApp: ${PHONE}.`,
    sign: "Admissions team, AmeriBridge University",
    stop: "Unsubscribe",
    stopText: `To stop receiving these e-mails, write to ${EMAIL}.`,
  };
  return {
    subject: copy.subject,
    headers: { "List-Unsubscribe": `<${stop}>` },
    text: [copy.hello, "", copy.lead, copy.rule, "", `${copy.next}${fr ? " :" : ":"} ${url}`, "", copy.ask, "", copy.sign, ADDRESS, "", copy.stopText].join("\n"),
    html: wrap(`<p>${h(copy.hello)}</p><p><strong>${h(copy.lead)}</strong></p><p>${h(copy.rule)}</p>
<p>${h(copy.next)}${fr ? "&nbsp;:" : ":"}</p>
<p><a href="${h(url)}" style="display:inline-block;background:#f2bb26;color:#001f3f;font-weight:bold;text-decoration:none;padding:12px 20px;border-radius:0 0 14px 0">${h(copy.label)}</a></p>
<p>${h(copy.ask)}</p><p>${h(copy.sign)}</p>
<p style="font-size:13px"><a href="${h(stop)}" style="color:#00566e">${h(copy.stop)}</a></p>`),
  };
}
