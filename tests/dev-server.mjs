// Serveur local de contrôle : le site réel, le vrai code de api/, mais Stripe et Resend sont simulés.
// Aucun paiement, aucun e-mail réel. Usage : node tests/dev-server.mjs [port]
import http from "node:http";
import { readFile } from "node:fs/promises";
import { createHmac } from "node:crypto";
import { extname, join, normalize } from "node:path";
import { fileURLToPath } from "node:url";
import { createHandlers } from "../server/handlers.js";
import { nodeAdapter } from "../server/node.js";

const ROOT = fileURLToPath(new URL("..", import.meta.url));
const PORT = Number(process.argv[2] || 4174);
const BASE = `http://localhost:${PORT}`;
const ENV = {
  STRIPE_SECRET_KEY: "sk_test_fake", STRIPE_WEBHOOK_SECRET: "whsec_fake", RESEND_API_KEY: "re_fake",
  MAIL_FROM: "AmeriBridge <admissions@example.test>", ADMISSIONS_EMAIL: "team@example.test", SITE_URL: BASE,
};
const sessions = new Map(), mails = [];
const sign = (raw) => { const t = Math.floor(Date.now() / 1000); return `t=${t},v1=${createHmac("sha256", ENV.STRIPE_WEBHOOK_SECRET).update(`${t}.${raw}`).digest("hex")}`; };
const intentOf = (id) => `pi_${id.slice(8)}`;
const asObject = (id, s) => ({ id, status: s.status, payment_status: s.paid ? "paid" : "unpaid", amount_total: 2000, currency: "usd", payment_intent: intentOf(id),
  customer_details: { email: s.meta.email }, metadata: s.meta, after_expiration: { recovery: { url: `${BASE}/_fake-stripe?s=${id}` } } });
const reply = (body, status = 200) => new Response(JSON.stringify(body), { status });
const listed = (id, s) => ({ ...asObject(id, s), created: s.created, url: s.status === "open" ? `${BASE}/_fake-stripe?s=${id}` : null });

const fakeFetch = async (url, init) => {
  if (url.includes("/payment_intents/search")) {
    const dedupe = new URL(url).searchParams.get("query").match(/'dedupe'\]:'([a-f0-9]+)'/)?.[1];
    return reply({ data: [...sessions].filter(([, s]) => s.paid && s.p["payment_intent_data[metadata][dedupe]"] === dedupe).map(([id]) => ({ id: intentOf(id) })) });
  }
  if (url.includes("/payment_intents/")) {
    const s = [...sessions].find(([id]) => url.endsWith(intentOf(id)))?.[1];
    if (!s) return reply({}, 404);
    if (init.method === "POST") s.notified = "1";
    return reply({ metadata: s.notified ? { notified: s.notified } : {} });
  }
  if (url.includes("/checkout/sessions?limit=")) return reply({ has_more: false, data: [...sessions].map(([id, s]) => listed(id, s)) });
  if (url.includes("/checkout/sessions/")) {
    const id = decodeURIComponent(url.split("/checkout/sessions/")[1]);
    return sessions.has(id) ? reply(asObject(id, sessions.get(id))) : reply({}, 404);
  }
  if (url.includes("stripe.com")) {
    const p = new URLSearchParams(init.body);
    const key = init.headers["idempotency-key"];
    const id = "cs_test_" + createHmac("sha256", "dev").update(key).digest("hex").slice(0, 24);
    if (!sessions.has(id)) {
      const meta = Object.fromEntries([...p].filter(([k]) => k.startsWith("metadata[")).map(([k, v]) => [k.slice(9, -1), v]));
      sessions.set(id, { p: Object.fromEntries(p), meta, status: "open", paid: false, created: Date.now() });
    }
    return reply({ id, url: `${BASE}/_fake-stripe?s=${id}` });
  }
  if (url.includes("resend.com")) {
    const m = JSON.parse(init.body);
    if (!mails.some((x) => x.key === init.headers["idempotency-key"])) {
      mails.push({ key: init.headers["idempotency-key"], to: m.to, subject: m.subject, attachments: (m.attachments || []).map((a) => a.filename), text: m.text });
    }
    return reply({ id: "x" });
  }
  if (url.includes("graph.facebook.com")) { console.log("meta (simulé)", init.body.replace(/"access_token":"[^"]*",/, "")); return reply({}); }
  throw new Error("appel inattendu " + url);
};
// Coffre simulé, en mémoire. /_vault-log liste les fichiers ; /_vault-down le met en panne (ou le répare).
const stored = new Map();
let vaultDown = false;
const vault = {
  uploadTarget: async (path) => ({ url: `${BASE}/_vault?path=${encodeURIComponent(path)}`, headers: { "x-content-type": "application/pdf" } }),
  write: async (path, body) => { if (vaultDown) throw new Error("vault down"); stored.set(path, Buffer.from(body)); },
  read: async (path) => { if (vaultDown) throw new Error("vault down"); return stored.get(path) || null; },
};
const handlers = createHandlers({ env: ENV, fetchImpl: fakeFetch, vault });
const api = { "/api/upload": nodeAdapter(handlers.upload), "/api/apply": nodeAdapter(handlers.apply), "/api/stripe-webhook": nodeAdapter(handlers.webhook),
  "/api/status": nodeAdapter(handlers.status), "/api/lead": nodeAdapter(handlers.lead) };
const payLink = nodeAdapter(handlers.pay); // comme les réécritures de vercel.json
const notify = (type, id) => {
  const raw = JSON.stringify({ id: "evt_" + Date.now(), type, livemode: false, data: { object: asObject(id, sessions.get(id)) } });
  return handlers.webhook(new Request(`${BASE}/api/stripe-webhook`, { method: "POST", body: raw, headers: { "stripe-signature": sign(raw) } }));
};
const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".webp": "image/webp", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".json": "application/json", ".png": "image/png", ".jpg": "image/jpeg", ".xml": "application/xml", ".txt": "text/plain", ".mp4": "video/mp4", ".vtt": "text/vtt; charset=utf-8" };

http.createServer(async (req, res) => {
  const url = new URL(req.url, BASE);
  if (api[url.pathname]) return api[url.pathname](req, res);
  if (/^\/(payer|pay)\//.test(url.pathname)) return payLink(req, res);
  if (url.pathname === "/_vault" && req.method === "PUT") {
    const chunks = [];
    for await (const chunk of req) chunks.push(chunk);
    if (vaultDown) { res.statusCode = 503; return res.end("{}"); }
    stored.set(url.searchParams.get("path"), Buffer.concat(chunks));
    return res.end("{}");
  }
  if (url.pathname === "/_vault-down") { vaultDown = !vaultDown; return res.end(String(vaultDown)); }
  if (url.pathname === "/_vault-log") { res.setHeader("content-type", "application/json"); return res.end(JSON.stringify([...stored].map(([path, b]) => [path, b.length]))); }
  if (url.pathname === "/_mail-log") { res.setHeader("content-type", "application/json"); return res.end(JSON.stringify(mails)); }
  const sid = url.searchParams.get("s");
  const session = sessions.get(sid);
  if (url.pathname.startsWith("/_fake-stripe")) {
    if (!session) { res.statusCode = 404; return res.end("unknown session"); }
    const go = (to) => { res.statusCode = 303; res.setHeader("location", to); return res.end(); };
    if (url.pathname === "/_fake-stripe/pay") {
      session.paid = true; session.status = "complete";
      await notify("checkout.session.completed", sid);
      return go(session.p.success_url.replace("{CHECKOUT_SESSION_ID}", sid));
    }
    if (url.pathname === "/_fake-stripe/cancel") return go(session.p.cancel_url);
    if (url.pathname === "/_fake-stripe/expire") { session.status = "expired"; await notify("checkout.session.expired", sid); return go(`/_fake-stripe?s=${sid}&done=expired`); }
    res.setHeader("content-type", "text/html; charset=utf-8");
    const button = (action, label) => `<form method="post" action="/_fake-stripe/${action}?s=${sid}"><button style="font-size:18px;padding:12px 20px;margin:6px 0">${label}</button></form>`;
    return res.end(`<meta name="viewport" content="width=device-width,initial-scale=1"><body style="font-family:sans-serif;padding:20px"><h1 id="fake-stripe">Fake Stripe Checkout</h1><p>USD 20.00 · simulation, no real payment</p>${url.searchParams.get("done") ? "<p><strong>Session expired.</strong></p>" : ""}${button("pay", "Pay (simulation)")}${button("cancel", "Cancel and go back")}${button("expire", "Let the session expire")}`);
  }
  let path = normalize(decodeURIComponent(url.pathname));
  // Comme sur Vercel : /dossier et /dossier/ servent dossier/index.html.
  if (path.endsWith("/")) path += "index.html";
  else if (!extname(path)) path += "/index.html";
  try {
    const body = await readFile(join(ROOT, path));
    res.setHeader("content-type", TYPES[extname(path)] || "application/octet-stream");
    res.setHeader("cache-control", "no-store");
    res.setHeader("accept-ranges", "bytes");
    // Plages d'octets, comme Vercel : sans elles, une vidéo ne peut pas sauter à un chapitre.
    const range = /^bytes=(\d*)-(\d*)$/.exec(req.headers.range || "");
    if (range) {
      const start = range[1] ? Number(range[1]) : Math.max(0, body.length - Number(range[2]));
      const end = range[1] && range[2] ? Math.min(Number(range[2]), body.length - 1) : body.length - 1;
      res.statusCode = 206;
      res.setHeader("content-range", `bytes ${start}-${end}/${body.length}`);
      return res.end(body.subarray(start, end + 1));
    }
    res.end(body);
  } catch { res.statusCode = 404; res.end("not found"); }
}).listen(PORT, () => console.log("dev server " + BASE));
