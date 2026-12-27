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
    if (url.includes("/payment_intents")) return new Response(JSON.stringify({ data: [] }), { status: 200 });
    calls.push({ url, init });
    if (url.includes("stripe.com")) return new Response(JSON.stringify({ id: "cs_test_1", url: "https://checkout.stripe.test/pay/cs_test_1" }), { status: 200 });
    if (url.includes("resend.com")) return new Response(JSON.stringify({ id: "mail_1" }), { status: 200 });
    throw new Error("appel inattendu " + url);
  };
  return { calls, fetchImpl };
}

const LETTER = "I am a nurse in Dakar and I want to lead community health programs with stronger evidence.";
function formWith(overrides = {}, { cv = PDF, diplomas = PDF, other = null, skip = [] } = {}) {
  const f = new FormData();
  const base = { program: "mgph", full_name: "Awa Diallo", email: "Awa@Example.com", phone: "+221 77 123 45 67", country: "Senegal",
    highest_degree: "Bachelor's degree", profession: "Nurse", english_level: "Intermediate", motivation: LETTER,
    application_consent: "on", language: "en" };
  for (const [k, v] of Object.entries({ ...base, ...overrides })) if (v !== null) f.set(k, v);
  const files = { cv: [cv, "cv.pdf"], diplomas: [diplomas, "diploma.pdf"] };
  if (other) files.other_documents = [other, "certificate.pdf"];
  for (const [name, [bytes, file]] of Object.entries(files)) if (!skip.includes(name)) f.set(name, new File([bytes], file));
  return f;
}
const post = (form, headers = {}) => new Request("https://site.test/api/apply", { method: "POST", body: form, headers });

test("dossier complet : reçu sans paiement, documents à l'équipe, rendez-vous proposé au candidat", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const { apply } = createHandlers({ env: ENV, fetchImpl });
  const res = await apply(post(formWith()));
  assert.equal(res.status, 200);
  const body = await res.json();
  assert.match(body.ref, /^AB-[A-Z2-9]{8}$/);
  assert.equal(body.url, `https://site.test/application-received.html?ref=${body.ref}`);
  const stripe = new URLSearchParams(calls[0].init.body);
  assert.equal(stripe.get("line_items[0][price_data][unit_amount]"), "2000");
  assert.equal(stripe.get("line_items[0][price_data][currency]"), "usd");
  assert.equal(stripe.get("customer_email"), "awa@example.com");
  assert.equal(stripe.get("metadata[ref]"), body.ref);
  assert.equal(stripe.get("metadata[hold]"), "call");
  assert.equal(stripe.get("success_url"), "https://site.test/admissions-2027/confirmation?session_id={CHECKOUT_SESSION_ID}");
  assert.equal(stripe.get("cancel_url"), `https://site.test/pay/${body.ref}`);
  assert.equal(stripe.get("metadata[program]"), "mgph");
  assert.match(stripe.get("line_items[0][price_data][product_data][description]"), /Master of Global Public Health/);
  assert.equal(calls.length, 3);
  const mail = JSON.parse(calls[1].init.body);
  assert.deepEqual(mail.to, ["team@example.test"]);
  assert.equal(mail.reply_to, "awa@example.com");
  assert.deepEqual(mail.attachments.map((a) => a.filename), [`${body.ref}-cv-and-id.pdf`, `${body.ref}-last-diploma.pdf`]);
  assert.match(mail.subject, /APPLICATION RECEIVED \(call, then payment\), Master of Global Public Health/);
  assert.match(mail.text, new RegExp(`https://site\\.test/pay/${body.ref}`));
  assert.match(mail.text, /Profession: Nurse/);
  assert.match(mail.text, /Motivation:\nI am a nurse/);
  const ack = JSON.parse(calls[2].init.body);
  assert.deepEqual(ack.to, ["awa@example.com"]);
  assert.match(ack.subject, /book your call/);
  assert.match(ack.text, new RegExp(`calendly\\.com/.+\\?a1=${body.ref}`));
  assert.match(ack.text, /nothing to pay now/);
  assert.doesNotMatch(ack.text, /checkout\.stripe|\/pay\//, "aucun lien de paiement avant l'échange");
  assert.equal(ack.attachments, undefined);
});

test("rendez-vous pris dans le formulaire : l'équipe le sait, le candidat ne reçoit pas un second lien", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const res = await createHandlers({ env: ENV, fetchImpl }).apply(post(formWith({ call: "booked", call_ref: "AB-ABCDEFGH" })));
  const { url, ref } = await res.json();
  assert.equal(url, `https://site.test/application-received.html?ref=${ref}&call=booked`);
  const [team, ack] = [calls[1], calls[2]].map((c) => JSON.parse(c.init.body));
  assert.match(team.text, /Advisor call: BOOKED in the form/);
  assert.match(team.text, /AB-ABCDEFGH, written before/, "la référence notée dans Calendly est signalée si elle diffère");
  assert.equal(ack.subject, `Application received (${ref})`);
  assert.match(ack.text, /An advisor calls you on WhatsApp at the time you chose/);
  assert.doesNotMatch(ack.text + ack.html, /calendly\.com/);
});

test("rendez-vous déclaré dans un autre onglet : à vérifier par l'équipe, lien gardé pour le candidat ; valeur inconnue ignorée", async () => {
  const told = fakeWorld();
  await createHandlers({ env: ENV, fetchImpl: told.fetchImpl }).apply(post(formWith({ call: "told", language: "fr" })));
  assert.match(JSON.parse(told.calls[1].init.body).text, /says it is booked in another tab/);
  assert.match(JSON.parse(told.calls[2].init.body).text, /Vous n’avez pas reçu l’e-mail de Calendly \? .*calendly\.com/);
  const odd = fakeWorld();
  const res = await createHandlers({ env: ENV, fetchImpl: odd.fetchImpl }).apply(post(formWith({ call: "<b>yes</b>" })));
  assert.doesNotMatch((await res.json()).url, /call=/);
  assert.match(JSON.parse(odd.calls[1].init.body).text, /NOT BOOKED yet/);
});

test("PhD : le résumé du projet de recherche est exigé et transmis à l'équipe", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const { apply } = createHandlers({ env: ENV, fetchImpl });
  let res = await apply(post(formWith({ program: "phd", highest_degree: "Doctor of Medicine (MD)" })));
  assert.equal(res.status, 422);
  assert.equal((await res.json()).fields.research_summary, "required");
  res = await apply(post(formWith({ program: "phd", research_summary: "Short." })));
  assert.equal((await res.json()).fields.research_summary, "too_short");
  res = await apply(post(formWith({ program: "phd", research_summary: "Antimicrobial resistance in community pharmacies of Bamako: a mixed-methods study." })));
  assert.equal(res.status, 200);
  assert.equal(new URLSearchParams(calls[0].init.body).get("metadata[program]"), "phd");
  assert.match(JSON.parse(calls[1].init.body).text, /Research project \(summary\):\nAntimicrobial/);
});

test("Master : un résumé de recherche envoyé par erreur n'est pas transmis", async () => {
  const { calls, fetchImpl } = fakeWorld();
  await createHandlers({ env: ENV, fetchImpl }).apply(post(formWith({ research_summary: "Something typed before switching to the Master." })));
  assert.doesNotMatch(JSON.parse(calls[1].init.body).text, /Research project/);
});

test("page française : paiement et retour en français", async () => {
  const { calls, fetchImpl } = fakeWorld();
  await createHandlers({ env: ENV, fetchImpl }).apply(post(formWith({ language: "fr" })));
  const stripe = new URLSearchParams(calls[0].init.body);
  assert.equal(stripe.get("locale"), "fr");
  assert.match(stripe.get("success_url"), /\/fr\/admissions-2027\/confirmation/);
  assert.match(stripe.get("cancel_url"), /\/payer\/AB-/);
  assert.match(JSON.parse(calls[2].init.body).subject, /prenez rendez-vous/);
});

test("refus : programme absent, pièce manquante, type faux, fichier trop lourd, case non cochée, e-mail invalide", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const { apply } = createHandlers({ env: ENV, fetchImpl });
  const cases = [
    [formWith({}, { skip: ["cv"] }), "cv", "required"],
    [formWith({}, { skip: ["diplomas"] }), "diplomas", "required"],
    [formWith({}, { diplomas: JPG }), "diplomas", "type"],
    [formWith({ program: "toefl" }), "program", "required"],
    [formWith({ program: null }), "program", "required"],
    [formWith({ highest_degree: "None" }), "highest_degree", "required"],
    [formWith({ motivation: "Hi" }), "motivation", "too_short"],
    [formWith({}, { cv: new Uint8Array([0x4d, 0x5a, 1, 2]) }), "cv", "type"],
    [formWith({}, { cv: new Uint8Array(4 * 1024 * 1024 + 1).fill(0x25) }), "cv", "too_large"],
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

test("documents trop lourds ensemble", async () => {
  const big = (b) => { const a = new Uint8Array(2.5 * 1024 * 1024); a.set(b); return a; };
  const { fetchImpl } = fakeWorld();
  const res = await createHandlers({ env: ENV, fetchImpl }).apply(post(formWith({}, { cv: big(PDF), diplomas: big(PDF) })));
  assert.equal(res.status, 422);
  assert.equal((await res.json()).fields.cv, "total_too_large");
});

test("autre document facultatif joint s'il est fourni", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const res = await createHandlers({ env: ENV, fetchImpl }).apply(post(formWith({}, { other: PDF })));
  const body = await res.json();
  assert.equal(res.status, 200);
  const mail = JSON.parse(calls[1].init.body);
  assert.equal(mail.attachments.length, 3);
  assert.equal(mail.attachments[2].filename, `${body.ref}-program-documents.pdf`);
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

test("Stripe en panne : la candidature est gardée et l'équipe est avertie ; e-mail à l'équipe en panne : pas de faux succès", async () => {
  const world = fakeWorld();
  const noStripe = async (url, init) => url.includes("stripe.com/v1/checkout") ? new Response("{}", { status: 500 }) : world.fetchImpl(url, init);
  let res = await createHandlers({ env: ENV, fetchImpl: noStripe }).apply(post(formWith()));
  assert.equal(res.status, 200);
  assert.match(JSON.parse(world.calls[0].init.body).text, /WARNING: the payment link could not be prepared/);
  const failMail = async (url, init) => url.includes("resend") ? new Response("{}", { status: 500 }) : fakeWorld().fetchImpl(url, init);
  res = await createHandlers({ env: ENV, fetchImpl: failMail }).apply(post(formWith()));
  assert.equal(res.status, 502);
  assert.equal((await res.json()).error, "documents_not_sent");
});

test("sans JavaScript : redirection 303 vers la page « rendez-vous », ou vers le formulaire avec un code d'erreur", async () => {
  const { fetchImpl } = fakeWorld();
  const { apply } = createHandlers({ env: ENV, fetchImpl });
  let res = await apply(post(formWith(), { accept: "text/html" }));
  assert.equal(res.status, 303);
  assert.match(res.headers.get("location"), /^https:\/\/site\.test\/application-received\.html\?ref=AB-/);
  res = await apply(post(formWith({ email: "x" }), { accept: "text/html" }));
  assert.equal(res.status, 303);
  assert.equal(res.headers.get("location"), "https://site.test/apply.html?apply=invalid_fields");
});

// ---------------------------------------------------------------- webhook
const NOW = 1_800_000_000_000;
const sign = (raw, secret = "whsec_x", t = Math.floor(NOW / 1000)) => `t=${t},v1=${createHmac("sha256", secret).update(`${t}.${raw}`).digest("hex")}`;
const event = (over = {}, type = "checkout.session.completed") => JSON.stringify({
  id: "evt_1", type, livemode: false,
  data: { object: { id: "cs_test_1", payment_status: "paid", amount_total: 2000, currency: "usd", customer_details: { email: "awa@example.com" },
    metadata: { kind: "application", ref: "AB-ABCDEFGH", language: "en", full_name: "Awa Diallo", email: "awa@example.com", phone: "+221 77 123 45 67",
      country: "Senegal", program: "mgph", highest_degree: "Bachelor's degree", profession: "Nurse", english_level: "Intermediate" }, ...over } },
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
  assert.match(student.subject, /Application successfully submitted \(AB-ABCDEFGH\)/);
  assert.match(student.text, /application to the Master of Global Public Health/);
  assert.match(student.text, /English preparation, starting January 18, 2027\. The program starts on June 18, 2027\./);
  assert.match(student.text, /paying it is not an admission/);
  assert.deepEqual(team.to, ["team@example.test"]);
  assert.match(team.subject, /\[AB-ABCDEFGH\] APPLICATION SUBMITTED \(paid\), Master of Global Public Health/);
  assert.match(team.text, /TEST MODE/);
  assert.equal(calls[0].init.headers["idempotency-key"], "confirm-AB-ABCDEFGH");
});

test("message en français quand le candidat a postulé en français", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const raw = event({ metadata: { kind: "application", ref: "AB-ABCDEFGH", language: "fr", full_name: "Awa Diallo", email: "awa@example.com", program: "phd" } });
  await createHandlers({ env: ENV, fetchImpl, now: () => NOW }).webhook(hook(raw, sign(raw)));
  const student = JSON.parse(calls[0].init.body);
  assert.match(student.subject, /Candidature soumise/);
  assert.match(student.text, /PhD in Health Sciences/);
  assert.match(student.text, /Le programme débute le 18 juin 2027\./);
  assert.match(student.text, /Référence : AB-ABCDEFGH/);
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

test("les clés collées avec des espaces ou des retours à la ligne sont nettoyées, et jamais écrites dans les journaux", async () => {
  const { settings, redact } = await import("../server/shared.js");
  const cfg = settings({
    STRIPE_SECRET_KEY: "\n \n sk_test_abc123DEF456 \n", RESEND_API_KEY: "  re_abc123_DEF456\n", STRIPE_WEBHOOK_SECRET: " whsec_abc123 ",
    MAIL_FROM: " AmeriBridge University <admissions@ameribridge-univ.org> ", ADMISSIONS_EMAIL: " contact@ameribridge-univ.org\n",
  });
  assert.equal(cfg.stripeKey, "sk_test_abc123DEF456");
  assert.equal(cfg.resendKey, "re_abc123_DEF456");
  assert.equal(cfg.webhookSecret, "whsec_abc123");
  assert.equal(cfg.mailFrom, "AmeriBridge University <admissions@ameribridge-univ.org>");
  assert.equal(cfg.admissionsEmail, "contact@ameribridge-univ.org");
  assert.deepEqual(cfg.missing, []);
  const msg = redact('Headers.append: "Bearer sk_test_51UjOVORt4ug7kgVw8Er" is invalid; re_2hsLYPtiXYZ; whsec_abcdefgh');
  assert.ok(!/sk_test_51|re_2hs|whsec_abc/.test(msg), msg);
  assert.equal(redact("resend 401"), "resend 401");
});

test("anglais seul : candidature acceptée, Stripe et e-mail parlent de la préparation en anglais", async () => {
  const { calls, fetchImpl } = fakeWorld();
  const res = await createHandlers({ env: ENV, fetchImpl }).apply(post(formWith({ program: "english" })));
  assert.equal(res.status, 200);
  const stripe = new URLSearchParams(calls[0].init.body);
  assert.match(stripe.get("line_items[0][price_data][product_data][description]"), /^English Preparation/);
  assert.match(JSON.parse(calls[1].init.body).subject, /English Preparation/);
});
