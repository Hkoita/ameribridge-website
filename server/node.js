// Passerelle entre les fonctions Node de la plateforme (req, res) et des gestionnaires qui lisent une Request web.
import { Readable } from "node:stream";
import { redact } from "./shared.js";

export function nodeAdapter(handle) {
  return async function (req, res) {
    try {
      const proto = req.headers["x-forwarded-proto"] || "https";
      const hasBody = !["GET", "HEAD"].includes(req.method);
      const request = new Request(`${proto}://${req.headers.host}${req.url}`, {
        method: req.method,
        headers: req.headers,
        body: hasBody ? Readable.toWeb(req) : undefined,
        duplex: "half",
      });
      const response = await handle(request);
      res.statusCode = response.status;
      response.headers.forEach((value, name) => res.setHeader(name, value));
      res.end(Buffer.from(await response.arrayBuffer()));
    } catch (err) {
      console.error("function error", redact(err?.message));
      res.statusCode = 500;
      res.setHeader("content-type", "application/json");
      res.end('{"error":"server"}');
    }
  };
}
