// Briques communes de la candidature en ligne : réglages, contrôles, appels Stripe et Resend.
// Aucune dépendance : fetch et node:crypto suffisent.
import { createHmac, randomBytes, timingSafeEqual } from "node:crypto";

export const FEE_CENTS = 2000; // 20 $ US, frais de candidature non remboursables
export const FILE_MAX = 3 * 1024 * 1024; // par document
export const TOTAL_MAX = 4 * 1024 * 1024; // les deux documents (la plateforme refuse 4,5 Mo par requête)

export const LEVELS = ["Beginner", "Elementary", "Intermediate", "Upper Intermediate", "Advanced", "Not sure"];
export const GOALS = ["General English", "Academic English", "Professional English", "Improve speaking confidence", "Prepare for university studies", "Other"];

export const json = (status, body) =>
  new Response(JSON.stringify(body), { status, headers: { "content-type": "application/json", "cache-control": "no-store" } });

export const clean = (value, max) => String(value ?? "").replace(/[\u0000-\u0008\u000b\u000c\u000e-\u001f\u007f]/g, "").trim().slice(0, max);

export const escapeHtml = (text) =>
  String(text).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);

/** Réglages lus dans l'environnement. `missing` liste ce qu'il reste à configurer. */
export function settings(env = process.env) {
  const cfg = {
    stripeKey: env.STRIPE_SECRET_KEY || "",
    webhookSecret: env.STRIPE_WEBHOOK_SECRET || "",
    resendKey: env.RESEND_API_KEY || "",
    mailFrom: env.MAIL_FROM || "",
    admissionsEmail: env.ADMISSIONS_EMAIL || "",
    siteUrl: (env.SITE_URL || "https://www.ameribridge-univ.org").replace(/\/$/, ""),
  };
  cfg.missing = Object.entries({
    STRIPE_SECRET_KEY: cfg.stripeKey, RESEND_API_KEY: cfg.resendKey, MAIL_FROM: cfg.mailFrom, ADMISSIONS_EMAIL: cfg.admissionsEmail,
  }).filter(([, v]) => !v).map(([k]) => k);
  return cfg;
}

export const newReference = () => {
  const alphabet = "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"; // sans 0, O, 1, I
  return "AB-" + [...randomBytes(8)].map((b) => alphabet[b % alphabet.length]).join("");
};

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
    english_level: clean(form.get("english_level"), 40),
    learning_goal: clean(form.get("learning_goal"), 60),
    motivation: clean(form.get("motivation"), 1000),
    language: form.get("language") === "fr" ? "fr" : "en",
    source: clean(form.get("source"), 120),
  };
  if (data.full_name.length < 2) errors.full_name = "required";
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(data.email)) errors.email = "email";
  const digits = data.phone.replace(/\D/g, "");
  if (digits.length < 7 || digits.length > 20) errors.phone = "phone";
  if (data.country.length < 2) errors.country = "required";
  if (!LEVELS.includes(data.english_level)) errors.english_level = "required";
  if (data.learning_goal && !GOALS.includes(data.learning_goal)) errors.learning_goal = "required";
  if (form.get("application_consent") !== "on") errors.application_consent = "consent";
  return { errors, data };
}

/** Lit les documents : la pièce d'identité est obligatoire, le dernier diplôme est facultatif. */
export async function readDocuments(form) {
  const errors = {};
  const files = [];
  let total = 0;
  for (const [field, required] of [["id_document", true], ["diploma", false]]) {
    const file = form.get(field);
    const present = file && typeof file === "object" && file.size > 0;
    if (!present) {
      if (required) errors[field] = "required";
      continue;
    }
    if (file.size > FILE_MAX) { errors[field] = "too_large"; continue; }
    const bytes = new Uint8Array(await file.arrayBuffer());
    const kind = sniff(bytes);
    if (!kind) { errors[field] = "type"; continue; }
    total += bytes.length;
    files.push({ field, bytes, ...kind });
  }
  if (!Object.keys(errors).length && total > TOTAL_MAX) errors.id_document = "total_too_large";
  return { errors, files };
}

// ---------------------------------------------------------------- Stripe
const formEncode = (pairs) => pairs.map(([k, v]) => `${encodeURIComponent(k)}=${encodeURIComponent(v)}`).join("&");

export async function createCheckoutSession({ cfg, fetchImpl, ref, data, hasDiploma }) {
  const lang = data.language;
  const pairs = [
    ["mode", "payment"],
    ["locale", lang],
    ["customer_email", data.email],
    ["client_reference_id", ref],
    ["success_url", `${cfg.siteUrl}${lang === "fr" ? "/fr" : ""}/application-received.html?ref=${ref}`],
    ["cancel_url", `${cfg.siteUrl}${lang === "fr" ? "/fr" : ""}/english-program.html?payment=cancelled#register`],
    ["line_items[0][quantity]", "1"],
    ["line_items[0][price_data][currency]", "usd"],
    ["line_items[0][price_data][unit_amount]", String(FEE_CENTS)],
    ["line_items[0][price_data][product_data][name]", "AmeriBridge University: application fee"],
    ["line_items[0][price_data][product_data][description]", "English Program, session starting January 18, 2027. Non-refundable."],
    ["payment_intent_data[receipt_email]", data.email],
    ["payment_intent_data[description]", `Application fee ${ref}`],
    ["payment_intent_data[metadata][ref]", ref],
    ["metadata[ref]", ref],
    ["metadata[kind]", "application"],
    ["metadata[language]", lang],
    ["metadata[full_name]", data.full_name],
    ["metadata[email]", data.email],
    ["metadata[phone]", data.phone],
    ["metadata[country]", data.country],
    ["metadata[english_level]", data.english_level],
    ["metadata[learning_goal]", data.learning_goal],
    ["metadata[source]", data.source],
    ["metadata[diploma]", hasDiploma ? "yes" : "no"],
  ];
  const res = await fetchImpl("https://api.stripe.com/v1/checkout/sessions", {
    method: "POST",
    headers: {
      authorization: `Bearer ${cfg.stripeKey}`,
      "content-type": "application/x-www-form-urlencoded",
      "idempotency-key": `apply-${ref}`,
    },
    body: formEncode(pairs),
  });
  const body = await res.json().catch(() => ({}));
  if (!res.ok || !body.url) throw new Error(`stripe ${res.status} ${body?.error?.type || ""}`.trim());
  return body;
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
export async function sendMail({ cfg, fetchImpl, key, to, subject, text, html, replyTo, attachments }) {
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
    }),
  });
  if (!res.ok) throw new Error(`resend ${res.status}`);
}
