// Briques communes de la candidature en ligne : réglages, contrôles, appels Stripe et Resend.
// Stripe et Resend sont appelés avec fetch ; seule dépendance du site : le coffre (vault.js).
import { createHash, createHmac, randomBytes, timingSafeEqual } from "node:crypto";

export const FEE_CENTS = 2000; // 20 $ US, frais de candidature non remboursables, payés après l'échange avec un conseiller
/** Réservation de l'appel avec un conseiller (même page que BOOKING_URL dans src/campaign.py). */
export const BOOKING_URL = "https://calendly.com/contact-ameribridge-univ/30min";
/** La référence préremplit la première question de Calendly : le conseiller retrouve le dossier. */
export const bookingUrl = (ref) => `${BOOKING_URL}?a1=${ref}`;
/** Le lien court de paiement (voir paylink.js), à envoyer après l'échange. */
export const payPageUrl = (cfg, language, ref) => `${cfg.siteUrl}/${language === "fr" ? "payer" : "pay"}/${ref}`;
export const TOTAL_MAX = 4 * 1024 * 1024; // tous les documents (la plateforme refuse 4,5 Mo par requête)
export const FILE_MAX = TOTAL_MAX; // un seul document peut prendre toute la place : c'est la requête qui est limitée

/** Programmes ouverts à la candidature. La préparation en anglais du 18 janvier 2027 fait partie du parcours. */
export const PROGRAMS = {
  english: { name: "English Preparation program", fr: "programme de préparation en anglais", start: "", startFr: "", english: true },
  mgph: { name: "Master of Global Public Health", fr: "Master of Global Public Health (santé publique mondiale)", start: "June 18, 2027", startFr: "18 juin 2027" },
  phd: { name: "PhD in Health Sciences", fr: "PhD in Health Sciences (doctorat en sciences de la santé)", start: "June 18, 2027", startFr: "18 juin 2027" },
};
export const PREP_START = { en: "January 18, 2027", fr: "18 janvier 2027" };

export const LEVELS = ["Beginner", "Elementary", "Intermediate", "Upper Intermediate", "Advanced", "Not sure"];
export const DEGREES = ["Bachelor's degree", "Master's degree", "Doctor of Medicine (MD)", "Doctor of Pharmacy (PharmD)", "Other doctorate", "Other"];

/** Pièces demandées au dépôt : [champ, obligatoire, nom du fichier envoyé à l'équipe]. */
export const DOCUMENTS = [
  ["cv", true, "cv-and-id"],
  ["diplomas", true, "last-diploma"],
  ["other_documents", false, "program-documents"],
];

export const json = (status, body) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", "cache-control": "no-store" } });

export const clean = (value, max) => String(value ?? "").replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, "").trim().slice(0, max);

export const escapeHtml = (text) =>
  String(text).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

/** Une clé d'API ne contient jamais d'espace : on retire ceux qu'un copier-coller ajoute (retours à la ligne compris). */
const secret = (value) => String(value ?? "").replace(/\s+/g, "");

/** Masque toute clé d'API qui apparaîtrait dans un message d'erreur, avant de l'écrire dans les journaux. */
export const redact = (text) => String(text ?? "").replace(/\b(sk|rk|pk|whsec|re)_[A-Za-z0-9_]{6,}/g, "$1_***");

/** Réglages lus dans l'environnement. `missing` liste ce qu'il reste à configurer. */
export function settings(env = process.env) {
  const cfg = {
    stripeKey: secret(env.STRIPE_SECRET_KEY),
    webhookSecret: secret(env.STRIPE_WEBHOOK_SECRET),
    resendKey: secret(env.RESEND_API_KEY),
    mailFrom: String(env.MAIL_FROM ?? "").trim(),
    admissionsEmail: String(env.ADMISSIONS_EMAIL ?? "").trim(),
    siteUrl: (env.SITE_URL || "https://www.ameribridge-univ.org").replace(/\/$/, ""),
    // Mesure publicitaire côté serveur : facultative, et seulement avec l'accord du candidat.
    metaPixelId: env.META_PIXEL_ID || "",
    metaToken: secret(env.META_CAPI_TOKEN),
    metaVersion: env.META_API_VERSION || "v26.0",
  };
  cfg.missing = Object.entries({
    STRIPE_SECRET_KEY: cfg.stripeKey, RESEND_API_KEY: cfg.resendKey, MAIL_FROM: cfg.mailFrom, ADMISSIONS_EMAIL: cfg.admissionsEmail,
  }).filter(([, v]) => !v).map(([k]) => k);
  return cfg;
}

const ALPHABET = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"; // sans 0, O, 1, I
const reference = (bytes) => "AB-" + [...bytes].map((b) => ALPHABET[b % ALPHABET.length]).join("");
export const newReference = () => reference(randomBytes(8));
export const sha256 = (value) => createHash("sha256").update(value).digest("hex");
/** Même envoi, même référence : un double clic ou une reprise après coupure ne crée pas un second dossier. */
export const stableReference = (seed) => reference(createHash("sha256").update(seed).digest().subarray(0, 8));
/** Identifie « cette personne, ce programme » chez Stripe, sans y écrire l'adresse en clair. */
export const dedupeKey = (email, program) => sha256(`application|${email}|${program}`).slice(0, 32);
export const campaignUrl = (cfg, language, page) => `${cfg.siteUrl}${language === "fr" ? "/fr" : ""}/admissions-2027/${page}`;

/** Type réel d'un document d'après ses premiers octets, jamais d'après son nom ni son type annoncé. */
export function sniff(bytes) {
  const startsWith = (...sig) => sig.every((b, i) => bytes[i] === b);
  if (startsWith(0x25, 0x50, 0x44, 0x46, 0x2d)) return { ext: "pdf", mime: "application/pdf" };
  if (startsWith(0xff, 0xd8, 0xff)) return { ext: "jpg", mime: "image/jpeg" };
  if (startsWith(0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a)) return { ext: "png", mime: "image/png" };
  return null;
}

/** Contrôle le formulaire. Renvoie { errors, data } : errors associe un champ à un code. */
export function validate(form) {
  const errors = {};
  const data = {
    full_name: clean(form.get("full_name"), 120),
    email: clean(form.get("email"), 160).toLowerCase(),
    phone: clean(form.get("phone"), 30),
    country: clean(form.get("country"), 80),
    program: clean(form.get("program"), 10),
    highest_degree: clean(form.get("highest_degree"), 40),
    profession: clean(form.get("profession"), 120),
    english_level: clean(form.get("english_level"), 40),
    motivation: clean(form.get("motivation"), 3000),
    research_summary: clean(form.get("research_summary"), 3000),
    language: form.get("language") === "fr" ? "fr" : "en",
    source: clean(form.get("source"), 120),
    // Parcours de la campagne Admissions 2027 (la page de candidature habituelle n'envoie pas ces champs).
    flow: form.get("flow") === "2027" ? "2027" : "",
    submission_id: /^[a-f0-9]{16,64}$/.test(String(form.get("submission_id") || "")) ? String(form.get("submission_id")) : "",
    // Rendez-vous pris dans le formulaire : confirmé par Calendly (booked) ou déclaré par le candidat (told).
    call: ["booked", "told"].includes(form.get("call")) ? form.get("call") : "",
    call_ref: /^AB-[A-Z2-9]{8}$/.test(String(form.get("call_ref") || "")) ? form.get("call_ref") : "",
    marketing_consent: form.get("marketing_consent") === "on",
    consent_ads: form.get("consent_ads") === "1",
    fbp: "", fbc: "",
  };
  if (data.consent_ads) {
    for (const name of ["fbp", "fbc"]) {
      const value = clean(form.get(name), 250);
      if (/^fb\.\d\.\d+\.[\w.-]+$/.test(value)) data[name] = value;
    }
  }
  if (data.full_name.length < 2) errors.full_name = "required";
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(data.email)) errors.email = "email";
  const digits = data.phone.replace(/\D/g, "");
  if (digits.length < 7 || digits.length > 20) errors.phone = "phone";
  if (data.country.length < 2) errors.country = "required";
  if (!PROGRAMS[data.program]) errors.program = "required";
  if (!DEGREES.includes(data.highest_degree)) errors.highest_degree = "required";
  if (data.profession.length < 2) errors.profession = "required";
  if (!LEVELS.includes(data.english_level)) errors.english_level = "required";
  if (data.motivation.length < 20) errors.motivation = data.motivation ? "too_short" : "required";
  if (data.program === "phd" && data.research_summary.length < 20) errors.research_summary = data.research_summary ? "too_short" : "required";
  if (data.program !== "phd") data.research_summary = "";
  if (form.get("application_consent") !== "on") errors.application_consent = "consent";
  return { errors, data };
}

/** Lit les documents demandés au dépôt (voir DOCUMENTS). */
export async function readDocuments(form) {
  const errors = {};
  const files = [];
  let total = 0;
  for (const [field, required, label] of DOCUMENTS) {
    const file = form.get(field);
    const present = file && typeof file === "object" && file.size > 0;
    if (!present) {
      if (required) errors[field] = "required";
      continue;
    }
    if (file.size > FILE_MAX) { errors[field] = "too_large"; continue; }
    const bytes = new Uint8Array(await file.arrayBuffer());
    const kind = sniff(bytes);
    if (kind?.ext !== "pdf") { errors[field] = "type"; continue; } // PDF uniquement
    total += bytes.length;
    files.push({ field, label, bytes, ...kind });
  }
  if (!Object.keys(errors).length && total > TOTAL_MAX) errors.cv = "total_too_large";
  return { errors, files };
}

// ---------------------------------------------------------------- Stripe
const formEncode = (pairs) => pairs.map(([k, v]) => `${encodeURIComponent(k)}=${encodeURIComponent(v)}`).join("&");

/** Les informations d'une candidature, relues sur une session Stripe, pour en rouvrir une. */
export const sessionData = (meta) => ({ ...meta, language: meta.language === "fr" ? "fr" : "en", consent_ads: meta.consent_ads === "1" });

/** `hold` : page préparée à l'envoi de la candidature, jamais montrée avant l'échange (ni rappel ni reprise).
    `again` : page rouverte au clic sur le lien de paiement. */
export async function createCheckoutSession({ cfg, fetchImpl, ref, data, hold = false, again = "" }) {
  const lang = data.language;
  const program = PROGRAMS[data.program];
  const campaign = data.flow === "2027";
  const base = `${cfg.siteUrl}${lang === "fr" ? "/fr" : ""}`;
  const pairs = [
    ["mode", "payment"],
    ["locale", lang],
    ["customer_email", data.email],
    ["client_reference_id", ref],
    // Le retour n'est jamais une preuve de paiement : la page de confirmation interroge Stripe (/api/status).
    ["success_url", `${base}/admissions-2027/confirmation?session_id={CHECKOUT_SESSION_ID}`],
    ["cancel_url", payPageUrl(cfg, lang, ref)],
    ["line_items[0][quantity]", "1"],
    ["line_items[0][price_data][currency]", "usd"],
    ["line_items[0][price_data][unit_amount]", String(FEE_CENTS)],
    ["line_items[0][price_data][product_data][name]", "AmeriBridge University: application fee"],
    ["line_items[0][price_data][product_data][description]", program.english ? "English Preparation: academic and medical English, online, from January 18, 2027. Non-refundable." : `${program.name}. Path starting with English preparation on January 18, 2027. Non-refundable.`],
    ["payment_intent_data[receipt_email]", data.email],
    ["payment_intent_data[description]", `Application fee ${ref}`],
    ["payment_intent_data[metadata][ref]", ref],
    ["payment_intent_data[metadata][dedupe]", dedupeKey(data.email, data.program)],
    ["metadata[ref]", ref],
    ["metadata[kind]", "application"],
    ["metadata[language]", lang],
    ["metadata[full_name]", data.full_name],
    ["metadata[email]", data.email],
    ["metadata[phone]", data.phone],
    ["metadata[country]", data.country],
    ["metadata[program]", data.program],
    ["metadata[highest_degree]", data.highest_degree],
    ["metadata[profession]", data.profession],
    ["metadata[english_level]", data.english_level],
    ["metadata[source]", data.source],
    // Dossier du coffre où le webhook retrouvera les documents.
    ...(data.vault ? [["metadata[vault]", data.vault]] : []),
  ];
  if (hold) pairs.push(["metadata[hold]", "call"]);
  if (campaign) {
    pairs.push(["metadata[flow]", "2027"]);
    // À l'expiration, Stripe fournit un lien pour reprendre le même paiement (voir le webhook).
    if (!hold) pairs.push(["after_expiration[recovery][enabled]", "true"]);
    if (data.consent_ads) {
      pairs.push(["metadata[consent_ads]", "1"]);
      for (const name of ["fbp", "fbc", "ua"]) if (data[name]) pairs.push([`metadata[${name}]`, data[name]]);
    }
  }
  const payload = formEncode(pairs);
  const res = await fetchImpl("https://api.stripe.com/v1/checkout/sessions", {
    method: "POST",
    headers: {
      authorization: `Bearer ${cfg.stripeKey}`,
      "content-type": "application/x-www-form-urlencoded",
      // Une réponse modifiée donne une nouvelle clé : Stripe refuse de réutiliser une clé avec d'autres paramètres.
      "idempotency-key": again ? `pay-${ref}-${again}-${sha256(payload).slice(0, 16)}`
        : campaign ? `apply-${ref}-${sha256(payload).slice(0, 16)}` : `apply-${ref}`,
    },
    body: payload,
  });
  const body = await res.json().catch(() => ({}));
  if (!res.ok || !body.url) throw new Error(`stripe ${res.status} ${body?.error?.type || ""}`.trim());
  return body;
}

/** Les frais sont-ils vraiment réglés ? Statut payé ET 20 $ US. Quand Stripe fait payer en monnaie locale
    (Adaptive Pricing), la session reste en dollars ; l'ancienne forme le dit dans currency_conversion. */
export function isFeePaid(session) {
  if (session?.payment_status !== "paid") return false;
  const fee = (currency, amount) => String(currency || "").toLowerCase() === "usd" && amount === FEE_CENTS;
  return fee(session.currency, session.amount_total)
    || fee(session.currency_conversion?.source_currency, session.currency_conversion?.amount_total);
}

/** Paiements des frais déjà réussis pour cette personne et ce programme. En cas de doute, aucun. */
export async function paidIntents({ cfg, fetchImpl, dedupe }) {
  try {
    const query = `status:'succeeded' AND metadata['dedupe']:'${dedupe}'`;
    const res = await fetchImpl(`https://api.stripe.com/v1/payment_intents/search?query=${encodeURIComponent(query)}&limit=3`, {
      method: "GET", headers: { authorization: `Bearer ${cfg.stripeKey}` },
    });
    if (!res.ok) return [];
    const body = await res.json();
    return Array.isArray(body.data) ? body.data : [];
  } catch {
    return [];
  }
}

export const findPaidApplication = async (args) => (await paidIntents(args)).length > 0;

/* Marque posée sur le paiement une fois les messages partis : Stripe peut renvoyer le même événement pendant
   des jours, alors que Resend ne retient ses clés d'envoi que 24 heures. Jamais bloquant. */
export async function wasNotified({ cfg, fetchImpl, id }) {
  if (!id || !cfg.stripeKey) return false;
  try {
    const res = await fetchImpl(`https://api.stripe.com/v1/payment_intents/${encodeURIComponent(id)}`, {
      method: "GET", headers: { authorization: `Bearer ${cfg.stripeKey}` },
    });
    return res.ok && (await res.json())?.metadata?.notified === "1";
  } catch {
    return false;
  }
}

export async function markNotified({ cfg, fetchImpl, id }) {
  if (!id || !cfg.stripeKey) return;
  try {
    await fetchImpl(`https://api.stripe.com/v1/payment_intents/${encodeURIComponent(id)}`, {
      method: "POST",
      headers: { authorization: `Bearer ${cfg.stripeKey}`, "content-type": "application/x-www-form-urlencoded" },
      body: formEncode([["metadata[notified]", "1"]]),
    });
  } catch { /* sans la marque, les clés d'envoi de Resend évitent encore les doublons pendant 24 h */ }
}

/** Relit une session de paiement chez Stripe : la seule source fiable de l'état du paiement. */
export async function retrieveSession({ cfg, fetchImpl, id }) {
  const res = await fetchImpl(`https://api.stripe.com/v1/checkout/sessions/${encodeURIComponent(id)}`, {
    method: "GET", headers: { authorization: `Bearer ${cfg.stripeKey}` },
  });
  if (res.status === 404) return null;
  if (!res.ok) throw new Error(`stripe ${res.status}`);
  return res.json();
}

/** La session de paiement qui porte un paiement (PaymentIntent) donné.
    Après un refus de carte, la page de paiement reste ouverte : son lien permet de réessayer. */
export async function sessionForIntent({ cfg, fetchImpl, id }) {
  const res = await fetchImpl(`https://api.stripe.com/v1/checkout/sessions?payment_intent=${encodeURIComponent(id)}&limit=1`, {
    method: "GET", headers: { authorization: `Bearer ${cfg.stripeKey}` },
  });
  if (!res.ok) throw new Error(`stripe ${res.status}`);
  const body = await res.json();
  return Array.isArray(body.data) ? body.data[0] || null : null;
}

// ---------------------------------------------------------------- Meta (API de conversions)
/** Confirme le paiement des frais côté serveur. Envoyé seulement avec l'accord du candidat.
    Jamais de document, de carte, de nom, de diplôme ni de profession : l'adresse e-mail est hachée. */
export async function sendConversion({ cfg, fetchImpl, session, email, time }) {
  const meta = session.metadata || {};
  if (!cfg.metaPixelId || !cfg.metaToken || meta.consent_ads !== "1" || !meta.ua) return false;
  const user = { em: [sha256(String(email).trim().toLowerCase())], client_user_agent: meta.ua };
  if (meta.fbp) user.fbp = meta.fbp;
  if (meta.fbc) user.fbc = meta.fbc;
  const common = {
    event_time: time, action_source: "website", user_data: user,
    event_source_url: campaignUrl(cfg, meta.language, "confirmation"),
    custom_data: { currency: "USD", value: (session.amount_total || FEE_CENTS) / 100, content_name: meta.program, content_category: "application_fee" },
  };
  const res = await fetchImpl(`https://graph.facebook.com/${cfg.metaVersion}/${cfg.metaPixelId}/events`, {
    method: "POST",
    headers: { "content-type": "application/json" },
    // Mêmes identifiants que dans le navigateur : Meta ne compte chaque paiement qu'une fois.
    body: JSON.stringify({ access_token: cfg.metaToken, data: [
      { ...common, event_name: "Purchase", event_id: session.id },
      { ...common, event_name: "ApplicationFeePaid", event_id: `fee-${session.id}` },
    ] }),
  });
  if (!res.ok) throw new Error(`meta ${res.status}`);
  return true;
}

/** Vérifie la signature d'un événement Stripe (schéma v1, tolérance de 5 minutes). */
export function verifyStripeSignature(rawBody, header, secret, now = Date.now()) {
  if (!header || !secret) return false;
  const parts = Object.fromEntries(header.split(",").map((p) => p.split("=")).filter((p) => p.length === 2));
  const stamp = Number(parts.t);
  if (!stamp || Math.abs(now / 1000 - stamp) > 300) return false;
  const expected = createHmac("sha256", secret).update(`${parts.t}.${rawBody}`).digest("hex");
  const given = header.split(",").filter((p) => p.startsWith("v1=")).map((p) => p.slice(3));
  return given.some((sig) => sig.length === expected.length && timingSafeEqual(Buffer.from(sig), Buffer.from(expected)));
}

// ---------------------------------------------------------------- Resend
export async function sendMail({ cfg, fetchImpl, key, to, subject, text, html, replyTo, attachments, headers }) {
  const res = await fetchImpl("https://api.resend.com/emails", {
    method: "POST",
    headers: { authorization: `Bearer ${cfg.resendKey}`, "content-type": "application/json", "idempotency-key": key },
    body: JSON.stringify({
      from: cfg.mailFrom,
      to: Array.isArray(to) ? to : [to],
      subject,
      text,
      html,
      ...(replyTo ? { reply_to: replyTo } : {}),
      ...(attachments?.length ? { attachments } : {}),
      ...(headers ? { headers } : {}),
    }),
  });
  if (!res.ok) throw new Error(`resend ${res.status}`);
}
