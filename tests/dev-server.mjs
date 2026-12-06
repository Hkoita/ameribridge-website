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

const fakeFetch = async (url, init) => {
  if (url.includes("stripe.com")) {
    const p = new URLSearchParams(init.body);
    const id = "cs_test_" + p.get("metadata[ref]");
    const meta = Object.fromEntries([...p].filter(([k]) => k.startsWith("metadata[")).map(([k, v]) => [k.slice(9, -1), v]));
    sessions.set(id, { p: Object.fromEntries(p), meta });
    return new Response(JSON.stringify({ id, url: `${BASE}/_fake-stripe?s=${id}` }), { status: 200 });
  }
  if (url.includes("resend.com")) {
    const m = JSON.parse(init.body);
    mails.push({ to: m.to, subject: m.subject, attachments: (m.attachments || []).map((a) => a.filename), text: m.text });
    return new Response('{"id":"x"}', { status: 200 });
  }
  throw new Error("appel inattendu " + url);
};
const handlers = createHandlers({ env: ENV, fetchImpl: fakeFetch });
const api = { "/api/apply": nodeAdapter(handlers.apply), "/api/stripe-webhook": nodeAdapter(handlers.webhook) };
const TYPES = { ".html": "text/html; charset=utf-8", ".css": "text/css", ".js": "text/javascript", ".webp": "image/webp", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".json": "application/json", ".png": "image/png", ".jpg": "image/jpeg", ".xml": "application/xml", ".txt": "text/plain" };

http.createServer(async (req, res) => {
  const url = new URL(req.url, BASE);
  if (api[url.pathname]) return api[url.pathname](req, res);
  if (url.pathname === "/_mail-log") { res.setHeader("content-type", "application/json"); return res.end(JSON.stringify(mails)); }
  if (url.pathname === "/_fake-stripe") {
    res.setHeader("content-type", "text/html");
    return res.end(`<h1 id="fake-stripe">Fake Stripe Checkout</h1><p>USD 20.00 · ${url.searchParams.get("s")}</p><form method="post" action="/_fake-stripe/pay?s=${url.searchParams.get("s")}"><button>Pay (simulation)</button></form>`);
  }
  if (url.pathname === "/_fake-stripe/pay") {
    const s = sessions.get(url.searchParams.get("s"));
    const raw = JSON.stringify({ id: "evt_1", type: "checkout.session.completed", livemode: false,
      data: { object: { id: url.searchParams.get("s"), payment_status: "paid", amount_total: 2000, customer_details: { email: s.meta.email }, metadata: s.meta } } });
    const t = Math.floor(Date.now() / 1000);
    const sig = `t=${t},v1=${createHmac("sha256", ENV.STRIPE_WEBHOOK_SECRET).update(`${t}.${raw}`).digest("hex")}`;
    await handlers.webhook(new Request(`${BASE}/api/stripe-webhook`, { method: "POST", body: raw, headers: { "stripe-signature": sig } }));
    res.statusCode = 303; res.setHeader("location", s.p.success_url); return res.end();
  }
  let path = normalize(decodeURIComponent(url.pathname));
  if (path.endsWith("/")) path += "index.html";
  try {
    const body = await readFile(join(ROOT, path));
    res.setHeader("content-type", TYPES[extname(path)] || "application/octet-stream");
    res.setHeader("cache-control", "no-store");
    res.end(body);
  } catch { res.statusCode = 404; res.end("not found"); }
}).listen(PORT, () => console.log("dev server " + BASE));
