// Coffre privé : dépôt depuis le navigateur, pièces envoyées à l'équipe à la réception, anciens dossiers, repli en cas de panne.
import test from "node:test";
import assert from "node:assert/strict";
import { createHmac } from "node:crypto";
import { createHandlers } from "../server/handlers.js";
import { blobVault, VAULT_DAYS, VAULT_FILE_MAX } from "../server/vault.js";

const ENV = {
  STRIPE_SECRET_KEY: "sk_test_x", STRIPE_WEBHOOK_SECRET: "whsec_x", RESEND_API_KEY: "re_x",
  MAIL_FROM: "AmeriBridge <admissions@example.test>", ADMISSIONS_EMAIL: "team@example.test", SITE_URL: "https://site.test",
};
const NOW = 1_800_000_000_000;
const pdf = (size = 20) => { const bytes = new Uint8Array(size).fill(65); bytes.set(new TextEncoder().encode("%PDF-1.4")); return bytes; };

function world({ paid = [] } = {}) {
  const stored = new Map(), mails = [], sessions = [];
  const state = { down: false };
  const vault = {
    uploadTarget: async (path) => { if (state.down) throw new Error("down"); return { url: "https://vault.test/" + path, headers: {} }; },
    write: async (path, body) => { if (state.down) throw new Error("down"); stored.set(path, new Uint8Array(Buffer.from(body))); },
    read: async (path) => { if (state.down) throw new Error("down"); return stored.get(path) || null; },
  };
  const fetchImpl = async (url, init) => {
    if (url.includes("/payment_intents/search")) return new Response(JSON.stringify({ data: paid }), { status: 200 });
    if (url.includes("/payment_intents/")) return new Response(JSON.stringify({ metadata: {} }), { status: 200 });
    if (url.includes("resend.com")) { mails.push(JSON.parse(init.body)); return new Response("{}", { status: 200 }); }
    if (url.includes("stripe.com")) {
      const p = new URLSearchParams(init.body);
      sessions.push(Object.fromEntries([...p].filter(([k]) => k.startsWith("metadata[")).map(([k, v]) => [k.slice(9, -1), v])));
      return new Response(JSON.stringify({ id: "cs_test_1", url: "https://stripe.test/pay" }), { status: 200 });
    }
    throw new Error("appel inattendu " + url);
  };
  const handlers = createHandlers({ env: ENV, fetchImpl, now: () => NOW, vault });
  return { handlers, stored, mails, sessions, state };
}

function form(extra = {}, files = {}) {
  const f = new FormData();
  const fields = { program: "mgph", full_name: "Awa Diallo", email: "awa@example.com", phone: "+221 77 123 45 67", country: "Senegal",
    highest_degree: "Other", profession: "Nurse", english_level: "Not sure", motivation: "I want to study public health next year.",
    application_consent: "on", language: "en", flow: "2027", submission_id: "a".repeat(32), ...extra };
  for (const [k, v] of Object.entries(fields)) f.set(k, v);
  for (const [k, bytes] of Object.entries(files)) f.set(k, new File([bytes], k + ".pdf", { type: "application/pdf" }));
  return f;
}
const post = (handler, path, body) => handler(new Request("https://site.test" + path, { method: "POST", body, headers: { accept: "application/json" } }));
const deliver = (w, metadata) => {
  const session = { id: "cs_test_1", payment_status: "paid", amount_total: 2000, currency: "usd", payment_intent: "pi_1", customer_details: { email: "awa@example.com" }, metadata };
  const raw = JSON.stringify({ id: "evt_1", type: "checkout.session.completed", livemode: true, data: { object: session } });
  const t = Math.floor(NOW / 1000);
  const signature = `t=${t},v1=${createHmac("sha256", "whsec_x").update(`${t}.${raw}`).digest("hex")}`;
  return w.handlers.webhook(new Request("https://site.test/api/stripe-webhook", { method: "POST", body: raw, headers: { "stripe-signature": signature } }));
};
/** Le navigateur : demande les adresses, dépose les fichiers, envoie le formulaire sans eux. */
async function viaVault(w, files) {
  const names = Object.keys(files).join(",");
  const plan = await (await post(w.handlers.upload, "/api/upload", form({ vault_files: names }))).json();
  for (const file of plan.files) w.stored.set(file.url.replace("https://vault.test/", ""), files[file.field]);
  return { plan, res: await post(w.handlers.apply, "/api/apply", form({ vault: plan.id, vault_files: names })) };
}

/** Ancien dossier, déposé quand la candidature se payait à l'envoi : réponses et pièces restées dans le coffre. */
function oldDossier(w, size = 20) {
  const id = "0".repeat(32);
  const files = [{ field: "cv" }, { field: "diplomas" }];
  w.stored.set(`candidatures/${id}/application.json`, new TextEncoder().encode(JSON.stringify({ files, data: { motivation: "I want to study public health next year." } })));
  w.stored.set(`candidatures/${id}/cv-and-id.pdf`, pdf(size));
  w.stored.set(`candidatures/${id}/last-diploma.pdf`, pdf(size));
  return { kind: "application", ref: "AB-ABCDEFGH", language: "en", full_name: "Awa Diallo", email: "awa@example.com", program: "mgph", flow: "2027", vault: id };
}

test("coffre : les documents partent à l'équipe dès l'envoi, avant tout paiement", async () => {
  const w = world();
  const { res } = await viaVault(w, { cv: pdf(), diplomas: pdf() });
  assert.equal(res.status, 200);
  assert.deepEqual(w.mails.map((m) => m.to[0]), ["team@example.test", "awa@example.com"]);
  const [team] = w.mails;
  assert.match(team.subject, /APPLICATION RECEIVED/);
  assert.equal(team.attachments.length, 2);
  assert.equal(w.sessions[0].vault, undefined);
  w.mails.length = 0;
  assert.equal((await deliver(w, w.sessions[0])).status, 200);
  assert.deepEqual(w.mails.map((m) => m.to[0]), ["awa@example.com", "team@example.test"]);
  assert.match(w.mails[1].subject, /APPLICATION SUBMITTED \(paid\)/);
  assert.equal(w.mails[1].attachments, undefined);
});

test("dossier lourd : un e-mail par document", async () => {
  const w = world();
  await viaVault(w, { cv: pdf(9_500_000), diplomas: pdf(9_500_000) });
  assert.equal(w.mails.length, 4);
  assert.equal(w.mails[0].attachments, undefined);
  assert.deepEqual(w.mails.slice(1, 3).map((m) => m.attachments.length), [1, 1]);
  assert.deepEqual(w.mails[3].to, ["awa@example.com"]);
});

test("coffre en panne : l'envoi classique garde les pièces par e-mail", async () => {
  const w = world();
  w.state.down = true;
  assert.equal((await post(w.handlers.upload, "/api/upload", form({ vault_files: "cv,diplomas" }))).status, 502);
  const res = await post(w.handlers.apply, "/api/apply", form({}, { cv: pdf(), diplomas: pdf() }));
  assert.equal(res.status, 200);
  assert.equal(w.mails[0].attachments.length, 2);
});

test("ancien dossier payé maintenant : pièces du coffre jointes pour l'équipe", async () => {
  const w = world();
  assert.equal((await deliver(w, oldDossier(w))).status, 200);
  const team = w.mails[1];
  assert.match(team.text, /I want to study public health next year\./);
  assert.deepEqual(team.attachments.map((a) => a.filename.slice(12)), ["cv-and-id.pdf", "last-diploma.pdf"]);
});

test("coffre illisible au moment du paiement : Stripe réessaie, le candidat est déjà confirmé", async () => {
  const w = world();
  const meta = oldDossier(w);
  w.state.down = true;
  assert.equal((await deliver(w, meta)).status, 500);
  assert.deepEqual(w.mails.map((m) => m.to[0]), ["awa@example.com"]);
});

test("pas d'adresse de dépôt sans formulaire complet, ni après un paiement ; un faux PDF est refusé", async () => {
  const w = world();
  assert.equal((await post(w.handlers.upload, "/api/upload", form({ email: "x", vault_files: "cv,diplomas" }))).status, 422);
  assert.equal((await post(w.handlers.upload, "/api/upload", form({ vault_files: "cv" }))).status, 422);
  assert.equal((await post(world({ paid: [{ id: "pi_0" }] }).handlers.upload, "/api/upload", form({ vault_files: "cv,diplomas" }))).status, 409);
  const { res } = await viaVault(w, { cv: new TextEncoder().encode("pas un pdf"), diplomas: pdf() });
  assert.equal(res.status, 422);
  assert.equal(w.sessions.length, 0);
});

test("le coffre réel : accès privé, adresse limitée à un PDF, effacement automatique", async () => {
  assert.equal(blobVault({}), null);
  const calls = [];
  const sdk = {
    issueSignedToken: async (o) => (calls.push(["token", o]), {}),
    presignUrl: async (t, o) => (calls.push(["url", o]), { presignedUrl: "https://blob.test/x" }),
    put: async (path, body, o) => calls.push(["put", o]),
    get: async () => null,
  };
  const real = blobVault({ BLOB_STORE_ID: "store_abc" }, async () => sdk);
  const target = await real.uploadTarget("candidatures/x/cv-and-id.pdf");
  assert.equal(target.headers["x-vercel-blob-store-id"], "abc");
  await real.write("candidatures/x/application.json", "{}", "application/json");
  assert.equal(await real.read("candidatures/x/none.pdf"), null);
  const [token, url, put] = calls.map((c) => c[1]);
  assert.deepEqual([token.operations, token.allowedContentTypes, token.maximumSizeInBytes], [["put"], ["application/pdf"], VAULT_FILE_MAX]);
  assert.equal(url.access, "private");
  assert.equal(url.ttlDays, VAULT_DAYS);
  assert.deepEqual([put.access, put.ttlDays], ["private", VAULT_DAYS]);
});
