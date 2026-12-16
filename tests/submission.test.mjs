// « Soumise seulement une fois payée » : montant contrôlé, doublons, photos réunies en PDF. Tout est simulé.
import test from "node:test";
import assert from "node:assert/strict";
import { createHmac } from "node:crypto";
import { readFileSync } from "node:fs";
import { createHandlers } from "../server/handlers.js";
import { isFeePaid } from "../server/shared.js";

const ENV = {
  STRIPE_SECRET_KEY: "sk_test_x", STRIPE_WEBHOOK_SECRET: "whsec_x", RESEND_API_KEY: "re_x",
  MAIL_FROM: "AmeriBridge <admissions@example.test>", ADMISSIONS_EMAIL: "team@example.test", SITE_URL: "https://site.test",
};
const NOW = 1_800_000_000_000;
const META = { kind: "application", ref: "AB-ABCDEFGH", language: "en", full_name: "Awa Diallo", email: "awa@example.com", program: "mgph", flow: "2027" };
const SESSION = { id: "cs_test_1", payment_status: "paid", amount_total: 2000, currency: "usd", payment_intent: "pi_1", customer_details: { email: "awa@example.com" }, metadata: META };

function world({ others = [] } = {}) {
  const intents = new Map(), mails = [];
  const fetchImpl = async (url, init) => {
    if (url.includes("/payment_intents/search")) return new Response(JSON.stringify({ data: [{ id: "pi_1" }, ...others] }), { status: 200 });
    if (url.includes("/payment_intents/")) {
      const id = url.split("/payment_intents/")[1];
      if (init.method === "POST") intents.set(id, { notified: new URLSearchParams(init.body).get("metadata[notified]") });
      return new Response(JSON.stringify({ id, metadata: intents.get(id) || {} }), { status: 200 });
    }
    if (url.includes("resend.com")) { mails.push(JSON.parse(init.body)); return new Response("{}", { status: 200 }); }
    throw new Error("appel inattendu " + url);
  };
  return { fetchImpl, mails };
}
const deliver = (w, session) => {
  const raw = JSON.stringify({ id: "evt_1", type: "checkout.session.completed", livemode: true, data: { object: session } });
  const t = Math.floor(NOW / 1000);
  const signature = `t=${t},v1=${createHmac("sha256", "whsec_x").update(`${t}.${raw}`).digest("hex")}`;
  return createHandlers({ env: ENV, fetchImpl: w.fetchImpl, now: () => NOW })
    .webhook(new Request("https://site.test/api/stripe-webhook", { method: "POST", body: raw, headers: { "stripe-signature": signature } }));
};

test("les frais : 20 $ US exactement, y compris quand Stripe fait payer en monnaie locale", () => {
  assert.equal(isFeePaid(SESSION), true);
  assert.equal(isFeePaid({ ...SESSION, currency: "xof", amount_total: 11650, currency_conversion: { source_currency: "usd", amount_total: 2000 } }), true);
  assert.equal(isFeePaid({ ...SESSION, amount_total: 100 }), false);
  assert.equal(isFeePaid({ ...SESSION, currency: "xof" }), false);
  assert.equal(isFeePaid({ ...SESSION, payment_status: "unpaid" }), false);
});

test("montant inattendu : rien n'est confirmé au candidat, l'équipe est prévenue", async () => {
  const w = world();
  const res = await deliver(w, { ...SESSION, amount_total: 100 });
  assert.equal(res.status, 200);
  assert.equal(w.mails.length, 1);
  assert.deepEqual(w.mails[0].to, ["team@example.test"]);
  assert.match(w.mails[0].subject, /Payment to check/);
});

test("le même événement renvoyé plus tard : aucun second e-mail", async () => {
  const w = world();
  assert.equal((await deliver(w, SESSION)).status, 200);
  const again = await deliver(w, SESSION);
  assert.equal((await again.json()).already, true);
  assert.equal(w.mails.length, 2);
});

test("second paiement pour la même personne et le même programme : signalé à l'équipe", async () => {
  const w = world({ others: [{ id: "pi_2" }] });
  await deliver(w, SESSION);
  assert.match(w.mails[1].text, /WARNING: another successful payment exists.*pi_2/);
});

test("photos réunies en un PDF valide : une page par photo, table des objets exacte", () => {
  const source = readFileSync(new URL("../assets/js/ab.js", import.meta.url), "utf8");
  const code = source.split("/* pdf:start */")[1].split("/* pdf:end */")[0];
  const pagesToPdf = new Function(code + "return pagesToPdf;")();
  const jpeg = new Uint8Array([0xff, 0xd8, 0xff, 0xd9]);
  const pdf = Buffer.concat(pagesToPdf([{ width: 1200, height: 1600, bytes: jpeg }, { width: 1600, height: 900, bytes: jpeg }]).map((p) => Buffer.from(p)));
  const text = pdf.toString("latin1");
  assert.ok(text.startsWith("%PDF-1.4"));
  assert.ok(text.trimEnd().endsWith("%%EOF"));
  assert.match(text, /\/Count 2/);
  assert.match(text, /\/MediaBox \[0 0 595 842\]/);
  assert.match(text, /\/MediaBox \[0 0 842 595\]/);
  const xref = Number(text.match(/startxref\n(\d+)/)[1]);
  assert.ok(text.slice(xref).startsWith("xref"));
  const offsets = [...text.slice(xref).matchAll(/^(\d{10}) 00000 n $/gm)].map((m) => Number(m[1]));
  assert.equal(offsets.length, 8);
  offsets.forEach((at, i) => assert.ok(text.slice(at).startsWith(`${i + 1} 0 obj`), `objet ${i + 1}`));
});
