// Parcours de la campagne Admissions 2027, avec Stripe, Resend et Meta simulés : aucun envoi ni paiement réel.
import test from "node:test";
import assert from "node:assert/strict";
import { createHmac, createHash } from "node:crypto";
import { createHandlers } from "../server/handlers.js";

const ENV = {
  STRIPE_SECRET_KEY: "sk_test_x", STRIPE_WEBHOOK_SECRET: "whsec_x", RESEND_API_KEY: "re_x",
  MAIL_FROM: "AmeriBridge <admissions@example.test>", ADMISSIONS_EMAIL: "team@example.test", SITE_URL: "https://site.test",
};
const PDF = new Uint8Array([0x25, 0x50, 0x44, 0x46, 0x2d, 1, 2, 3]);
const NOW = 1_800_000_000_000;

const OPEN_SESSION = () => ({ id: "cs_test_abc123", url: "https://checkout.stripe.test/pay/cs_test_abc123", status: "open", payment_status: "unpaid", metadata: META });

function world({ paidBefore = false, searchStatus = 200, session = null, mailStatus = () => 200, metaStatus = 200, intentSession = OPEN_SESSION(), listStatus = 200 } = {}) {
  const calls = [];
  const fetchImpl = async (url, init) => {
    calls.push({ url, init });
    if (url.includes("/checkout/sessions?payment_intent=")) return new Response(JSON.stringify({ data: intentSession ? [intentSession] : [] }), { status: listStatus });
    if (url.includes("/payment_intents/search")) return new Response(JSON.stringify({ data: paidBefore ? [{ id: "pi_1" }] : [] }), { status: searchStatus });
    if (url.includes("/checkout/sessions/")) return session ? new Response(JSON.stringify(session), { status: 200 }) : new Response("{}", { status: 404 });
    if (url.includes("stripe.com")) return new Response(JSON.stringify({ id: "cs_test_abc123", url: "https://checkout.stripe.test/pay/cs_test_abc123" }), { status: 200 });
    if (url.includes("resend.com")) return new Response("{}", { status: mailStatus(JSON.parse(init.body)) });
    if (url.includes("graph.facebook.com")) return new Response("{}", { status: metaStatus });
    throw new Error("appel inattendu " + url);
  };
  const mails = () => calls.filter((c) => c.url.includes("resend")).map((c) => ({ ...JSON.parse(c.init.body), key: c.init.headers["idempotency-key"] }));
  const checkout = () => calls.find((c) => c.url === "https://api.stripe.com/v1/checkout/sessions");
  return { calls, fetchImpl, mails, checkout };
}

function form(overrides = {}, files = true) {
  const f = new FormData();
  const base = { program: "mgph", full_name: "Awa Diallo", email: "Awa@Example.com", phone: "+221 77 123 45 67", country: "Senegal",
    highest_degree: "Bachelor's degree", profession: "Nurse", english_level: "Intermediate",
    motivation: "I am a nurse in Dakar and I want to lead community health programs with stronger evidence.",
    application_consent: "on", language: "en", flow: "2027", submission_id: "0123456789abcdef0123456789abcdef", source: "facebook / cpc / master" };
  for (const [k, v] of Object.entries({ ...base, ...overrides })) if (v !== null) f.set(k, v);
  if (files) for (const name of ["cv", "diplomas"]) f.set(name, new File([PDF], name + ".pdf"));
  return f;
}
const post = (body, headers = {}, path = "apply") => new Request(`https://site.test/api/${path}`, { method: "POST", body, headers });
const sent = (w) => new URLSearchParams(w.checkout().init.body);
const make = (w, env = ENV) => createHandlers({ mode: "application", env, fetchImpl: w.fetchImpl, now: () => NOW });

test("campagne : rien à payer à l'envoi, page de paiement préparée sans reprise ni rappel", async () => {
  const w = world();
  const res = await make(w).apply(post(form()));
  assert.equal(res.status, 200);
  const { ref, url } = await res.json();
  assert.equal(url, `https://site.test/application-received.html?ref=${ref}`);
  const stripe = sent(w);
  assert.equal(stripe.get("success_url"), "https://site.test/admissions-2027/confirmation?session_id={CHECKOUT_SESSION_ID}");
  assert.equal(stripe.get("cancel_url"), `https://site.test/pay/${ref}`);
  assert.equal(stripe.get("after_expiration[recovery][enabled]"), null);
  assert.equal(stripe.get("metadata[hold]"), "call");
  assert.equal(stripe.get("metadata[flow]"), "2027");
  assert.match(stripe.get("payment_intent_data[metadata][dedupe]"), /^[a-f0-9]{32}$/);
  assert.doesNotMatch(stripe.get("payment_intent_data[metadata][dedupe]"), /awa/);
  assert.equal(w.mails().length, 2);
  const [team, ack] = w.mails();
  assert.deepEqual(team.to, ["team@example.test"]);
  assert.match(team.subject, /APPLICATION RECEIVED \(call, then payment\)/);
  assert.match(team.text, /book a call with an advisor/);
  assert.match(team.text, /Landing page: Admissions 2027/);
  assert.match(team.text, /Wants news about programs: no/);
  assert.deepEqual(ack.to, ["awa@example.com"]);
  assert.match(ack.text, /calendly\.com/);
});

test("la page préparée à l'envoi qui expire ne relance personne", async () => {
  const w = world();
  const res = await make(w).webhook(event("checkout.session.expired", { metadata: { ...META, hold: "call" } }));
  assert.equal((await res.json()).ignored, true);
  assert.equal(w.mails().length, 0);
});

test("français : adresses et messages en français", async () => {
  const w = world();
  await make(w).apply(post(form({ language: "fr" })));
  assert.equal(sent(w).get("success_url"), "https://site.test/fr/admissions-2027/confirmation?session_id={CHECKOUT_SESSION_ID}");
  assert.match(w.mails()[1].subject, /Candidature reçue .+ : prenez rendez-vous/);
});

test("double envoi identique : même référence et mêmes clés d'idempotence", async () => {
  const w = world();
  const { apply } = make(w);
  const first = await (await apply(post(form()))).json();
  const second = await (await apply(post(form()))).json();
  assert.equal(first.ref, second.ref);
  const keys = w.calls.filter((c) => c.url === "https://api.stripe.com/v1/checkout/sessions").map((c) => c.init.headers["idempotency-key"]);
  assert.equal(keys.length, 2);
  assert.equal(keys[0], keys[1]);
  const mails = w.mails().map((m) => m.key);
  assert.equal(mails.length, 4);
  assert.deepEqual(mails.slice(0, 2), mails.slice(2), "Resend écarte le second envoi");
  const changed = await (await apply(post(form({ profession: "Midwife" })))).json();
  assert.equal(changed.ref, first.ref, "même dossier");
  assert.notEqual(w.calls.filter((c) => c.url === "https://api.stripe.com/v1/checkout/sessions")[2].init.headers["idempotency-key"], keys[0]);
});

test("frais déjà payés pour cette adresse et ce programme : pas de second paiement", async () => {
  const w = world({ paidBefore: true });
  const res = await make(w).apply(post(form()));
  assert.equal(res.status, 409);
  assert.deepEqual(await res.json(), { error: "already_paid" });
  assert.equal(w.checkout(), undefined);
  assert.equal(w.mails().length, 0);
});

test("recherche Stripe indisponible : la candidature continue", async () => {
  const w = world({ searchStatus: 500 });
  assert.equal((await make(w).apply(post(form()))).status, 200);
});

test("identifiants publicitaires : enregistrés seulement avec l'accord", async () => {
  const extras = { fbp: "fb.1.1700000000.123456", fbc: "fb.1.1700000000.AbC_d-e", };
  let w = world();
  await make(w).apply(post(form({ ...extras }), { "user-agent": "TestPhone/1.0" }));
  for (const key of ["consent_ads", "fbp", "fbc", "ua"]) assert.equal(sent(w).get(`metadata[${key}]`), null, key);
  w = world();
  await make(w).apply(post(form({ ...extras, consent_ads: "1" }), { "user-agent": "TestPhone/1.0" }));
  assert.equal(sent(w).get("metadata[consent_ads]"), "1");
  assert.equal(sent(w).get("metadata[ua]"), "TestPhone/1.0");
  assert.equal(sent(w).get("metadata[fbp]"), extras.fbp);
  w = world();
  await make(w).apply(post(form({ consent_ads: "1", fbp: "<script>" })));
  assert.equal(sent(w).get("metadata[fbp]"), null);
});

test("sans JavaScript : les erreurs reviennent sur la page de la campagne", async () => {
  const res = await make(world()).apply(post(form({ email: "x", language: "fr" }), { accept: "text/html" }));
  assert.equal(res.status, 303);
  assert.equal(res.headers.get("location"), "https://site.test/fr/admissions-2027/apply?apply=invalid_fields");
});

// ---------------------------------------------------------------- vérification du paiement
const META = { kind: "application", flow: "2027", ref: "AB-ABCDEFGH", language: "en", full_name: "Awa Diallo", email: "awa@example.com",
  phone: "+221 77 123 45 67", country: "Senegal", program: "mgph", highest_degree: "Bachelor's degree", profession: "Nurse", english_level: "Intermediate" };
const ask = (id) => new Request(`https://site.test/api/status?session_id=${id}`);

test("statut : payé ou non d'après Stripe, sans aucune donnée personnelle", async () => {
  const session = { id: "cs_test_abc123", status: "complete", payment_status: "paid", amount_total: 2000, currency: "usd", customer_email: "awa@example.com", metadata: META };
  let res = await make(world({ session })).status(ask("cs_test_abc123"));
  assert.equal(res.status, 200);
  const body = await res.json();
  assert.deepEqual(body, { paid: true, processing: false, expired: false, ref: "AB-ABCDEFGH", program: "mgph", programName: "Master of Global Public Health", amount: 2000, currency: "USD" });
  assert.doesNotMatch(JSON.stringify(body), /awa|Diallo|221/i);
  res = await make(world({ session: { ...session, status: "open", payment_status: "unpaid" } })).status(ask("cs_test_abc123"));
  assert.equal((await res.json()).paid, false);
  res = await make(world({ session: { ...session, payment_status: "unpaid" } })).status(ask("cs_test_abc123"));
  assert.equal((await res.json()).processing, true);
});

test("statut : identifiant inventé, autre produit ou méthode refusés", async () => {
  assert.equal((await make(world()).status(ask("n-importe-quoi"))).status, 400);
  assert.equal((await make(world()).status(ask("cs_test_inconnue"))).status, 404);
  assert.equal((await make(world({ session: { metadata: {} } })).status(ask("cs_test_abc123"))).status, 404);
  assert.equal((await make(world()).status(post(new FormData(), {}, "status"))).status, 405);
});

// ---------------------------------------------------------------- prospects
const prospect = (over = {}) => {
  const f = form({ follow_up: "on", ...over }, false);
  return post(f, {}, "lead");
};

test("prospect : l'ancienne demande « recontactez-moi » est refusée, aucun e-mail", async () => {
  const w = world();
  for (const over of [{}, { follow_up: null }, { _gotcha: "bot" }]) assert.equal((await make(w).lead(prospect(over))).status, 400);
  assert.equal(w.mails().length, 0);
});

// ---------------------------------------------------------------- webhook
const sign = (raw) => { const t = Math.floor(NOW / 1000); return `t=${t},v1=${createHmac("sha256", "whsec_x").update(`${t}.${raw}`).digest("hex")}`; };
const event = (type, object = {}) => {
  const raw = JSON.stringify({ id: "evt_1", type, livemode: false, data: { object: { id: "cs_test_abc123", amount_total: 2000, currency: "usd", customer_details: { email: "awa@example.com" }, metadata: META, payment_status: "unpaid", ...object } } });
  return new Request("https://site.test/api/stripe-webhook", { method: "POST", body: raw, headers: { "stripe-signature": sign(raw) } });
};

test("paiement expiré : un seul rappel, avec le lien de reprise de Stripe", async () => {
  const w = world();
  const res = await make(w).webhook(event("checkout.session.expired", { after_expiration: { recovery: { url: "https://checkout.stripe.test/recover/1" } } }));
  assert.equal(res.status, 200);
  assert.equal(w.mails().length, 1);
  assert.equal(w.mails()[0].key, "expired-AB-ABCDEFGH");
  assert.ok(w.mails()[0].text.includes("https://checkout.stripe.test/recover/1"));
  assert.match(w.mails()[0].text, /sent only once/);
});

test("pas de rappel : déjà payé autrement, session déjà reprise, ancien formulaire", async () => {
  const cases = [
    [world({ paidBefore: true }), {}],
    [world(), { recovered_from: "cs_test_old" }],
    [world(), { metadata: { ...META, flow: undefined } }],
    [world(), { metadata: {} }],
  ];
  for (const [w, object] of cases) {
    const res = await make(w).webhook(event("checkout.session.expired", object));
    assert.equal(res.status, 200);
    assert.equal((await res.json()).ignored, true);
    assert.equal(w.mails().length, 0);
  }
});

test("paiement échoué : message d'aide qui interdit de payer deux fois", async () => {
  const w = world();
  await make(w).webhook(event("checkout.session.async_payment_failed"));
  assert.equal(w.mails()[0].key, "failed-AB-ABCDEFGH");
  assert.match(w.mails()[0].text, /do not pay again/);
  assert.match(w.mails()[0].text, /\/pay\/AB-ABCDEFGH/);
});

// Carte ou portefeuille refusé : Stripe garde la page ouverte et envoie payment_intent.payment_failed.
const declinedEvent = (object = {}) => {
  const raw = JSON.stringify({ id: "evt_2", type: "payment_intent.payment_failed", livemode: true, data: { object: {
    id: "pi_test_1", receipt_email: "awa@example.com", metadata: { ref: "AB-ABCDEFGH", dedupe: "a".repeat(32) }, ...object } } });
  return new Request("https://site.test/api/stripe-webhook", { method: "POST", body: raw, headers: { "stripe-signature": sign(raw) } });
};

test("carte refusée : message d'aide tout de suite, avec le lien de la même page de paiement", async () => {
  const w = world();
  const res = await make(w).webhook(declinedEvent());
  assert.equal(res.status, 200);
  assert.equal(w.mails().length, 1);
  const [mail] = w.mails();
  assert.equal(mail.key, "failed-AB-ABCDEFGH");
  assert.deepEqual(mail.to, ["awa@example.com"]);
  assert.match(mail.subject, /did not go through/);
  assert.ok(mail.text.includes("https://checkout.stripe.test/pay/cs_test_abc123"), "le lien rouvre la même page de paiement");
  assert.match(mail.text, /Try the payment again/);
  assert.match(mail.text, /not submitted yet/);
  assert.match(mail.text, /do not pay again/);
  assert.equal(mail.attachments, undefined);
});

test("carte refusée : en français, message en français", async () => {
  const w = world({ intentSession: { ...OPEN_SESSION(), metadata: { ...META, language: "fr" } } });
  await make(w).webhook(declinedEvent());
  assert.match(w.mails()[0].subject, /Le paiement n’a pas abouti/);
  assert.match(w.mails()[0].text, /Réessayer le paiement/);
});

test("carte refusée : rien si déjà payé, page fermée, session inconnue ou paiement étranger à la campagne", async () => {
  const cases = [
    [world({ paidBefore: true }), {}],
    [world({ intentSession: { ...OPEN_SESSION(), status: "expired" } }), {}],
    [world({ intentSession: { ...OPEN_SESSION(), status: "complete", payment_status: "paid" } }), {}],
    [world({ intentSession: null }), {}],
    [world({ intentSession: { ...OPEN_SESSION(), metadata: {} } }), {}],
    [world({ intentSession: { ...OPEN_SESSION(), metadata: { ...META, flow: undefined } } }), {}],
    [world(), { metadata: { ref: "AB-ABCDEFGH" } }],
    [world(), { metadata: {} }],
  ];
  for (const [w, object] of cases) {
    const res = await make(w).webhook(declinedEvent(object));
    assert.equal(res.status, 200);
    assert.equal((await res.json()).ignored, true);
    assert.equal(w.mails().length, 0);
  }
});

test("carte refusée deux fois de suite : un seul message (Resend refuse le doublon)", async () => {
  const res = await make(world({ mailStatus: () => 409 })).webhook(declinedEvent());
  assert.equal(res.status, 200);
  assert.equal((await res.json()).already, true);
});

test("carte refusée : Stripe ou Resend en panne = 500, pour que Stripe réessaie", async () => {
  const a = world({ listStatus: 500 });
  assert.equal((await make(a).webhook(declinedEvent())).status, 500);
  assert.equal(a.mails().length, 0);
  assert.equal((await make(world({ mailStatus: () => 500 })).webhook(declinedEvent())).status, 500);
});

test("conversion Meta : après paiement confirmé, avec accord, e-mail haché, sans donnée sensible", async () => {
  const env = { ...ENV, META_PIXEL_ID: "123", META_CAPI_TOKEN: "token_test" };
  const consented = { payment_status: "paid", metadata: { ...META, consent_ads: "1", ua: "TestPhone/1.0", fbp: "fb.1.1.2" } };
  const w = world();
  await make(w, env).webhook(event("checkout.session.completed", consented));
  const call = w.calls.find((c) => c.url.includes("graph.facebook.com"));
  assert.equal(call.url, "https://graph.facebook.com/v26.0/123/events");
  const payload = JSON.parse(call.init.body);
  assert.deepEqual(payload.data.map((e) => [e.event_name, e.event_id]), [["Purchase", "cs_test_abc123"], ["ApplicationFeePaid", "fee-cs_test_abc123"]]);
  assert.equal(payload.data[0].user_data.em[0], createHash("sha256").update("awa@example.com").digest("hex"));
  assert.equal(payload.data[0].custom_data.value, 20);
  assert.doesNotMatch(call.init.body, /Diallo|Nurse|Bachelor|221 77|awa@example/);

  for (const [w2, env2, object] of [
    [world(), env, { payment_status: "paid" }],
    [world(), ENV, consented],
  ]) {
    await make(w2, env2).webhook(event("checkout.session.completed", object));
    assert.equal(w2.calls.some((c) => c.url.includes("facebook")), false);
  }
  const down = world({ metaStatus: 500 });
  assert.equal((await make(down, env).webhook(event("checkout.session.completed", consented))).status, 200);
});

// ---------------------------------------------------------------- sessions reprises et expirées
function recoveredWorld(original) {
  const w = world();
  const base = w.fetchImpl;
  w.fetchImpl = async (url, init) => {
    if (url.includes("/checkout/sessions/cs_test_orig")) { w.calls.push({ url, init }); return new Response(JSON.stringify(original), { status: 200 }); }
    return base(url, init);
  };
  return w;
}

test("paiement depuis le lien de reprise : confirmation envoyée même sans métadonnées copiées", async () => {
  const w = recoveredWorld({ id: "cs_test_orig", metadata: META });
  const res = await make(w).webhook(event("checkout.session.completed", { id: "cs_test_new", payment_status: "paid", metadata: {}, recovered_from: "cs_test_orig" }));
  assert.equal(res.status, 200);
  assert.deepEqual(w.mails().map((m) => m.key), ["confirm-AB-ABCDEFGH", "paid-AB-ABCDEFGH"]);
  // Session reprise d'un autre produit : ignorée.
  const other = recoveredWorld({ id: "cs_test_orig", metadata: {} });
  const ignored = await make(other).webhook(event("checkout.session.completed", { id: "cs_test_new", payment_status: "paid", metadata: {}, recovered_from: "cs_test_orig" }));
  assert.equal((await ignored.json()).ignored, true);
  assert.equal(other.mails().length, 0);
});

test("statut : page expirée avec son lien de reprise ; session reprise reconnue", async () => {
  const expired = { id: "cs_test_abc123", status: "expired", payment_status: "unpaid", amount_total: 2000, currency: "usd", metadata: META,
    after_expiration: { recovery: { url: "https://checkout.stripe.test/recover/1" } } };
  let body = await (await make(world({ session: expired })).status(ask("cs_test_abc123"))).json();
  assert.equal(body.expired, true);
  assert.equal(body.recovery, "https://checkout.stripe.test/recover/1");
  body = await (await make(world({ session: { ...expired, status: "open", after_expiration: null } })).status(ask("cs_test_abc123"))).json();
  assert.equal(body.expired, false);
  assert.equal("recovery" in body, false);
  const w = recoveredWorld({ id: "cs_test_orig", metadata: META });
  const base = w.fetchImpl;
  w.fetchImpl = async (url, init) => url.includes("/checkout/sessions/cs_test_new")
    ? new Response(JSON.stringify({ id: "cs_test_new", status: "complete", payment_status: "paid", amount_total: 2000, currency: "usd", metadata: {}, recovered_from: "cs_test_orig" }), { status: 200 })
    : base(url, init);
  body = await (await make(w).status(ask("cs_test_new"))).json();
  assert.equal(body.paid, true);
  assert.equal(body.ref, "AB-ABCDEFGH");
});
