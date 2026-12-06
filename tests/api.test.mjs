// Contrôle de la candidature en ligne avec Stripe et Resend simulés : aucun envoi ni paiement réel.
import test from "node:test";
import assert from "node:assert/strict";
import { createHmac } from "node:crypto";
import { createHandlers } from "../server/handlers.js";

const ENV = {
  STRIPE_SECRET_KEY: "sk_test_x", STRIPE_WEBHOOK_SECRET: "whsec_x", RESEND_API_KEY: "re_x",
  MAIL_FROM: "AmeriBridge <admissions@example.test>", ADMISSIONS_EMAIL: "team@example.test", SITE_URL: "https://site.test",
};
const PDF = new Uint8Array([0x25, 0x50, 0x44, 0x46, 0x2d, 1, 2, 3]);
const JPG = new Uint8Array([0xff, 0xd8, 0xff, 0xe0, 0, 0]);

function fakeWorld() {
  const calls = [];
  const fetchImpl = async (url, init) => {
    calls.push({ url, init });
    if (url.includes("stripe.com")) return new Response(JSON.stringify({ id: "cs_test_1", url: "https://checkout.stripe.test/pay/cs_test_1" }), { status: 200 });
    if (url.includes("resend.com")) return new Response(JSON.stringify({ id: "mail_1" }), { status: 200 });
    throw new Error("appel inattendu " + url);
  };
  return { calls, fetchImpl };
}

function formWith(overrides = {}, { id = PDF, diploma = null, skipId = false } = {}) {
  const f = new FormData();
  const base = { full_name: "Awa Diallo", email: "Awa@Example.com", phone: "+221 77 123 45 67", country: "Senegal",
    english_level: "Beginner", learning_goal: "General English", motivation: "I want to learn.", application_consent: "on", language: "en" };
  for (const [k, v] of Object.entries({ ...base, ...overrides })) if (v !== null) f.set(k, v);
  if (!skipId) f.set("id_document", new File([id], "passport.pdf", { type: "application/pdf" }));
  if (diploma) f.set("diploma", new File([diploma], "diploma.jpg", { type: "image/jpeg" }));
  return f;
}
const post = (form, headers = {}) => new Request("https://site.test/api/apply", { method: "POST", body: form, headers });

test("dossier complet : Stripe ouvert, documents envoyés à l'équipe, rien n'est dit au candidat avant le paiement", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const { apply } = createHandlers({ env: ENV, fetchImpl });
  const res = await apply(post(formWith({}, { diploma: JPG })));
  assert.equal(res.status, 200);
  const body = await res.json();
  assert.match(body.ref, /^AB-[A-Z2-9]{8}$/);
  assert.equal(body.url, "https://checkout.stripe.test/pay/cs_test_1");
  const stripe = new URLSearchParams(calls[0].init.body);
  assert.equal(stripe.get("line_items[0][price_data][unit_amount]"), "2000");
  assert.equal(stripe.get("line_items[0][price_data][currency]"), "usd");
  assert.equal(stripe.get("customer_email"), "awa@example.com");
  assert.equal(stripe.get("metadata[ref]"), body.ref);
  assert.equal(stripe.get("success_url"), `https://site.test/application-received.html?ref=${body.ref}`);
  assert.equal(calls.length, 2);
  const mail = JSON.parse(calls[1].init.body);
  assert.deepEqual(mail.to, ["team@example.test"]);
  assert.equal(mail.reply_to, "awa@example.com");
  assert.deepEqual(mail.attachments.map((a) => a.filename), [`${body.ref}-id-document.pdf`, `${body.ref}-diploma.jpg`]);
  assert.equal(calls.filter((c) => c.url.includes("resend")).length, 1, "un seul e-mail, pour l’équipe : le candidat n’en reçoit pas avant le paiement");
});

test("diplôme facultatif", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const res = await createHandlers({ env: ENV, fetchImpl }).apply(post(formWith()));
  assert.equal(res.status, 200);
  assert.equal(JSON.parse(calls[1].init.body).attachments.length, 1);
  assert.equal(new URLSearchParams(calls[0].init.body).get("metadata[diploma]"), "no");
});

test("page française : paiement et retour en français", async () => {
  const { calls, fetchImpl } = fakeWorld();
  await createHandlers({ env: ENV, fetchImpl }).apply(post(formWith({ language: "fr" })));
  const stripe = new URLSearchParams(calls[0].init.body);
  assert.equal(stripe.get("locale"), "fr");
  assert.match(stripe.get("success_url"), /\/fr\/application-received\.html/);
});

test("refus : pièce d'identité absente, type faux, fichier trop lourd, case non cochée, e-mail invalide", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const { apply } = createHandlers({ env: ENV, fetchImpl });
  const cases = [
    [formWith({}, { skipId: true }), "id_document", "required"],
    [formWith({}, { id: new Uint8Array([0x4d, 0x5a, 1, 2]) }), "id_document", "type"],
    [formWith({}, { id: new Uint8Array(3 * 1024 * 1024 + 1).fill(0x25) }), "id_document", "too_large"],
    [formWith({ application_consent: null }), "application_consent", "consent"],
    [formWith({ email: "pas-un-mail" }), "email", "email"],
    [formWith({ english_level: "Native" }), "english_level", "required"],
  ];
  for (const [form, field, code] of cases) {
    const res = await apply(post(form));
    assert.equal(res.status, 422, field);
    assert.equal((await res.json()).fields[field], code, field);
  }
  assert.equal(calls.length, 0, "aucun appel Stripe ni e-mail sur un dossier invalide");
});

test("deux documents trop lourds ensemble", async () => {
  const big = (b) => { const a = new Uint8Array(2.5 * 1024 * 1024); a.set(b); return a; };
  const { fetchImpl } = fakeWorld();
  const res = await createHandlers({ env: ENV, fetchImpl }).apply(post(formWith({}, { id: big(PDF), diploma: big(JPG) })));
  assert.equal(res.status, 422);
  assert.equal((await res.json()).fields.id_document, "total_too_large");
});

test("champ piège rempli : refusé sans rien appeler", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const res = await createHandlers({ env: ENV, fetchImpl }).apply(post(formWith({ _gotcha: "bot" })));
  assert.equal(res.status, 400);
  assert.equal(calls.length, 0);
});

test("réglages manquants : service indisponible, jamais de faux succès", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const res = await createHandlers({ env: { ...ENV, RESEND_API_KEY: "" }, fetchImpl }).apply(post(formWith()));
  assert.equal(res.status, 503);
  assert.equal((await res.json()).error, "unavailable");
  assert.equal(calls.length, 0);
});

test("Stripe en panne : pas de documents envoyés ; e-mail en panne : pas de redirection vers le paiement", async () => {
  let world = fakeWorld();
  let res = await createHandlers({ env: ENV, fetchImpl: async () => new Response("{}", { status: 500 }) }).apply(post(formWith()));
  assert.equal(res.status, 502);
  assert.equal((await res.json()).error, "payment_unavailable");
  world = fakeWorld();
  const failMail = async (url, init) => url.includes("resend") ? new Response("{}", { status: 500 }) : world.fetchImpl(url, init);
  res = await createHandlers({ env: ENV, fetchImpl: failMail }).apply(post(formWith()));
  assert.equal(res.status, 502);
  assert.equal((await res.json()).error, "documents_not_sent");
});

test("sans JavaScript : redirection 303 vers Stripe, ou vers la page avec un code d'erreur", async () => {
  const { fetchImpl } = fakeWorld();
  const { apply } = createHandlers({ env: ENV, fetchImpl });
  let res = await apply(post(formWith(), { accept: "text/html" }));
  assert.equal(res.status, 303);
  assert.equal(res.headers.get("location"), "https://checkout.stripe.test/pay/cs_test_1");
  res = await apply(post(formWith({ email: "x" }), { accept: "text/html" }));
  assert.equal(res.status, 303);
  assert.equal(res.headers.get("location"), "https://site.test/english-program.html?apply=invalid_fields#register");
});

// ---------------------------------------------------------------- webhook
const NOW = 1_800_000_000_000;
const sign = (raw, secret = "whsec_x", t = Math.floor(NOW / 1000)) => `t=${t},v1=${createHmac("sha256", secret).update(`${t}.${raw}`).digest("hex")}`;
const event = (over = {}, type = "checkout.session.completed") => JSON.stringify({
  id: "evt_1", type, livemode: false,
  data: { object: { id: "cs_test_1", payment_status: "paid", amount_total: 2000, customer_details: { email: "awa@example.com" },
    metadata: { kind: "application", ref: "AB-ABCDEFGH", language: "en", full_name: "Awa Diallo", email: "awa@example.com", phone: "+221 77 123 45 67",
      country: "Senegal", english_level: "Beginner", learning_goal: "General English", diploma: "yes" }, ...over } },
});
const hook = (raw, signature) => new Request("https://site.test/api/stripe-webhook", { method: "POST", body: raw, headers: { "stripe-signature": signature } });

test("paiement confirmé : message automatique au candidat, avis à l'équipe", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const { webhook } = createHandlers({ env: ENV, fetchImpl, now: () => NOW });
  const raw = event();
  const res = await webhook(hook(raw, sign(raw)));
  assert.equal(res.status, 200);
  assert.equal(calls.length, 2);
  const [student, team] = calls.map((c) => JSON.parse(c.init.body));
  assert.deepEqual(student.to, ["awa@example.com"]);
  assert.match(student.subject, /We have received your application \(AB-ABCDEFGH\)/);
  assert.match(student.text, /your latest diploma/);
  assert.deepEqual(team.to, ["team@example.test"]);
  assert.match(team.subject, /\[AB-ABCDEFGH\] PAID/);
  assert.match(team.text, /TEST MODE/);
  assert.equal(calls[0].init.headers["idempotency-key"], "confirm-AB-ABCDEFGH");
});

test("message en français quand le candidat a postulé en français", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const raw = event({ metadata: { kind: "application", ref: "AB-ABCDEFGH", language: "fr", full_name: "Awa Diallo", email: "awa@example.com", diploma: "no" } });
  await createHandlers({ env: ENV, fetchImpl, now: () => NOW }).webhook(hook(raw, sign(raw)));
  const student = JSON.parse(calls[0].init.body);
  assert.match(student.subject, /Nous avons bien reçu votre dossier/);
  assert.doesNotMatch(student.text, /diplôme/);
});

test("signature fausse, périmée ou absente : rejet, aucun e-mail", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const { webhook } = createHandlers({ env: ENV, fetchImpl, now: () => NOW });
  const raw = event();
  for (const header of [sign(raw, "autre_secret"), sign(raw, "whsec_x", Math.floor(NOW / 1000) - 3600), "", "garbage"]) {
    assert.equal((await webhook(hook(raw, header))).status, 400);
  }
  assert.equal((await webhook(hook(raw + " ", sign(raw)))).status, 400, "corps modifié");
  assert.equal(calls.length, 0);
});

test("autres paiements du compte Stripe (ancien lien, impayé, autre type) : ignorés", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const { webhook } = createHandlers({ env: ENV, fetchImpl, now: () => NOW });
  for (const raw of [event({ metadata: {} }), event({ payment_status: "unpaid" }), event({}, "charge.refunded")]) {
    const res = await webhook(hook(raw, sign(raw)));
    assert.equal(res.status, 200);
    assert.equal((await res.json()).ignored, true);
  }
  assert.equal(calls.length, 0);
});

test("e-mail en panne : 500 pour que Stripe réessaie", async () => {
  const raw = event();
  const res = await createHandlers({ env: ENV, fetchImpl: async () => new Response("{}", { status: 500 }), now: () => NOW }).webhook(hook(raw, sign(raw)));
  assert.equal(res.status, 500);
});
