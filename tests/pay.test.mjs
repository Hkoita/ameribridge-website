// Lien court de paiement /payer/AB-… : Stripe est simulé.
import test from "node:test";
import assert from "node:assert/strict";
import { createHandlers } from "../server/handlers.js";
import { readPayLink } from "../server/paylink.js";

const ENV = {
  STRIPE_SECRET_KEY: "sk_test_x", STRIPE_WEBHOOK_SECRET: "whsec_x", RESEND_API_KEY: "re_x",
  MAIL_FROM: "AmeriBridge <admissions@example.test>", ADMISSIONS_EMAIL: "team@example.test", SITE_URL: "https://site.test",
};
const NOW = 1_800_000_000_000;
const REF = "AB-ABCDEFGH";
const META = { kind: "application", ref: REF, flow: "2027", email: "awa@example.com", full_name: "Awa Diallo", program: "mgph" };
const OPEN = { id: "cs_1", status: "open", payment_status: "unpaid", url: "https://checkout.test/open", created: 10, metadata: META };
const EXPIRED = { ...OPEN, status: "expired", url: null, after_expiration: { recovery: { url: "https://buy.test/r", expires_at: NOW / 1000 + 100 } } };
const other = (i) => ({ id: `cs_o${i}`, status: "open", payment_status: "unpaid", url: "https://checkout.test/other", created: 1000 + i, metadata: { kind: "application", ref: "AB-ZZZZZZZZ" } });

function visit(path, { pages = [[OPEN]], paid = [], down = false } = {}) {
  const calls = [];
  const fetchImpl = async (url, init) => {
    calls.push(url);
    if (down) return new Response("{}", { status: 500 });
    if (init?.method === "POST") return new Response(JSON.stringify({ id: "cs_new", url: "https://checkout.test/new" }), { status: 200 });
    if (url.includes("/payment_intents/search")) return new Response(JSON.stringify({ data: paid }), { status: 200 });
    const after = new URL(url).searchParams.get("starting_after");
    const i = after ? pages.findIndex((p) => p.at(-1).id === after) + 1 : 0;
    return new Response(JSON.stringify({ data: pages[i] || [], has_more: i < pages.length - 1 }), { status: 200 });
  };
  const { pay } = createHandlers({ env: ENV, fetchImpl, now: () => NOW, vault: null });
  return pay(new Request(`https://site.test${path}`)).then(async (res) => ({ res, html: await res.text(), calls }));
}

test("la référence et la langue se lisent sur le lien court comme sur l'adresse réécrite", () => {
  assert.deepEqual(readPayLink(`https://s.test/payer/${REF.toLowerCase()}.`), { ref: REF, lang: "fr", go: false });
  assert.deepEqual(readPayLink(`https://s.test/pay/${REF}?go=1`), { ref: REF, lang: "en", go: true });
  assert.deepEqual(readPayLink(`https://s.test/api/pay?lang=en&ref=${REF}`), { ref: REF, lang: "en", go: false });
  assert.equal(readPayLink("https://s.test/payer/AB-<script>").ref, "");
});

test("première page : rien de personnel et aucun appel à Stripe (aperçu WhatsApp)", async () => {
  const { res, html, calls } = await visit(`/payer/${REF}`);
  assert.equal(res.status, 200);
  assert.equal(calls.length, 0);
  assert.match(html, /Payer 20 \$ US/);
  assert.match(html, new RegExp(`href="/payer/${REF}\\?go=1"`));
  assert.doesNotMatch(html, /awa@|Diallo|checkout\.test/);
});

test("au clic : la page de paiement encore ouverte, puis le lien de reprise quand elle a expiré", async () => {
  const open = await visit(`/payer/${REF}?go=1`);
  assert.equal(open.res.status, 303);
  assert.equal(open.res.headers.get("location"), "https://checkout.test/open");
  const expired = await visit(`/payer/${REF}?go=1`, { pages: [[EXPIRED]] });
  assert.equal(expired.res.headers.get("location"), "https://buy.test/r");
});

test("une page rouverte par la reprise, sans métadonnées, est retrouvée", async () => {
  const again = { id: "cs_2", status: "open", payment_status: "unpaid", url: "https://checkout.test/again", created: 20, recovered_from: "cs_1", metadata: {} };
  const { res } = await visit(`/pay/${REF}?go=1`, { pages: [[again, EXPIRED]] });
  assert.equal(res.headers.get("location"), "https://checkout.test/again");
});

test("une référence plus ancienne que les cent dernières sessions est trouvée", async () => {
  const { res } = await visit(`/payer/${REF}?go=1`, { pages: [[other(1), other(2)], [OPEN]] });
  assert.equal(res.headers.get("location"), "https://checkout.test/open");
});

test("déjà payé : aucune redirection vers un second paiement", async () => {
  const onRef = await visit(`/payer/${REF}?go=1`, { pages: [[{ ...OPEN, status: "complete", payment_status: "paid", url: null }]] });
  assert.equal(onRef.res.status, 200);
  assert.match(onRef.html, /Paiement déjà reçu/);
  const elsewhere = await visit(`/pay/${REF}?go=1`, { paid: [{ id: "pi_9" }] });
  assert.match(elsewhere.html, /Payment already received/);
  assert.doesNotMatch(elsewhere.html, /class="btn"/);
});

test("après un rendez-vous tardif, une nouvelle page de paiement est ouverte", async () => {
  const late = await visit(`/payer/${REF}?go=1`, { pages: [[{ ...EXPIRED, after_expiration: null }]] });
  assert.equal(late.res.status, 303);
  assert.equal(late.res.headers.get("location"), "https://checkout.test/new");
});

test("référence inconnue, dossier sans programme, Stripe en panne", async () => {
  const unknown = await visit(`/payer/AB-22222222?go=1`);
  assert.equal(unknown.res.status, 404);
  assert.match(unknown.html, /Lien introuvable/);
  const bare = await visit(`/payer/${REF}?go=1`, { pages: [[{ ...EXPIRED, after_expiration: null, metadata: { kind: "application", ref: REF } }]] });
  assert.match(bare.html, /https:\/\/site\.test\/fr\/admissions-2027\/apply/);
  const down = await visit(`/payer/${REF}?go=1`, { down: true });
  assert.equal(down.res.status, 502);
});
