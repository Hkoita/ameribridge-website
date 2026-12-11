// Mode « interest » : être informé de l'ouverture. Resend et Stripe sont simulés : aucun envoi ni paiement réel.
import test from "node:test";
import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { createHandlers } from "../server/handlers.js";
import { MODE } from "../server/campaign.js";

const ENV = {
  STRIPE_SECRET_KEY: "sk_test_x", RESEND_API_KEY: "re_x", MAIL_FROM: "AmeriBridge <admissions@example.test>",
  ADMISSIONS_EMAIL: "team@example.test", SITE_URL: "https://site.test",
};
const NOW = 1_800_000_000_000;

function world(status = () => 200) {
  const calls = [];
  const fetchImpl = async (url, init) => {
    calls.push({ url, init });
    if (!url.includes("resend.com")) throw new Error("appel inattendu " + url);
    return new Response("{}", { status: status(JSON.parse(init.body)) });
  };
  return { calls, fetchImpl, mails: () => calls.map((c) => ({ ...JSON.parse(c.init.body), key: c.init.headers["idempotency-key"] })) };
}
const make = (w, over = {}) => createHandlers({ env: ENV, fetchImpl: w.fetchImpl, now: () => NOW, mode: "interest", ...over });
const ask = (over = {}, headers = {}) => {
  const f = new FormData();
  const base = { interest: "on", program: "mgph", full_name: "Awa Diallo", email: "Awa@Example.com", country: "Mali", phone: "", contact_consent: "on", language: "fr", source: "facebook / paid_social / r30_b_fr" };
  for (const [k, v] of Object.entries({ ...base, ...over })) if (v !== null) f.set(k, v);
  return new Request("https://site.test/api/lead", { method: "POST", body: f, headers });
};

test("intérêt : l'équipe est prévenue, puis la personne reçoit sa confirmation en français", async () => {
  const w = world();
  const res = await make(w).lead(ask());
  assert.equal(res.status, 200);
  assert.deepEqual(await res.json(), { ok: true, confirmed: true });
  const [team, person] = w.mails();
  assert.equal(w.mails().length, 2);
  assert.deepEqual(team.to, ["team@example.test"]);
  assert.equal(team.reply_to, "awa@example.com");
  assert.match(team.text, /Mali[\s\S]*facebook \/ paid_social \/ r30_b_fr/);
  assert.match(team.text, /by e-mail only/);
  assert.deepEqual(person.to, ["awa@example.com"]);
  assert.equal(person.subject, "C’est noté, Awa Diallo");
  assert.match(person.text, /Aucun paiement ne vous est demandé, et cela ne vaut pas admission/);
  assert.ok(person.text.includes("https://site.test/fr/admissions-2027/master"));
  assert.match(person.text, /Pour ne plus recevoir ces e-mails/);
  assert.match(person.headers["List-Unsubscribe"], /^<mailto:contact@ameribridge-univ\.org/);
});

test("intérêt : version anglaise, PhD, numéro WhatsApp transmis à l'équipe", async () => {
  const w = world();
  await make(w).lead(ask({ language: "en", program: "phd", phone: "+233 24 123 4567" }));
  const [team, person] = w.mails();
  assert.match(team.text, /by e-mail and WhatsApp/);
  assert.equal(person.subject, "You’re on the list, Awa Diallo");
  assert.match(person.text, /PhD in Health Sciences/);
  assert.ok(person.text.includes("https://site.test/admissions-2027/phd"));
});

test("intérêt : refusé sans accord, sans programme, avec une adresse ou un numéro faux, ou rempli par un robot", async () => {
  const w = world();
  for (const [over, field] of [[{ contact_consent: null }, "contact_consent"], [{ program: "" }, "program"], [{ email: "x" }, "email"], [{ phone: "12" }, "phone"], [{ country: "" }, "country"], [{ full_name: "" }, "full_name"]]) {
    const res = await make(w).lead(ask(over));
    assert.equal(res.status, 422);
    assert.deepEqual(Object.keys((await res.json()).fields), [field]);
  }
  assert.equal((await make(w).lead(ask({ _gotcha: "bot" }))).status, 400);
  assert.equal(w.calls.length, 0);
});

test("intérêt : la confirmation n'est annoncée que si elle est partie", async () => {
  const toPerson = (m) => m.to[0] === "awa@example.com";
  const lost = await make(world((m) => (toPerson(m) ? 500 : 200))).lead(ask());
  assert.deepEqual(await lost.json(), { ok: true, confirmed: false });
  const already = await make(world((m) => (toPerson(m) ? 409 : 200))).lead(ask());
  assert.deepEqual(await already.json(), { ok: true, confirmed: true });
  // L'équipe n'a rien reçu : ni succès, ni confirmation à la personne.
  const w = world(() => 500);
  assert.equal((await make(w).lead(ask())).status, 502);
  assert.equal(w.calls.length, 1);
  // E-mails pas réglés : la page passe par le formulaire habituel.
  assert.equal((await make(world(), { env: { ...ENV, RESEND_API_KEY: "" } }).lead(ask())).status, 503);
});

test("intérêt : une confirmation par adresse, programme et jour ; jamais de lien glissé dans le nom", async () => {
  const w = world();
  await make(w).lead(ask());
  await make(w).lead(ask({ full_name: "Win now http://spam.example" }));
  const people = w.mails().filter((m) => m.to[0] === "awa@example.com");
  assert.equal(people[0].key, people[1].key);
  assert.equal(people[1].subject, "C’est noté");
  assert.doesNotMatch(people[1].text + people[1].html, /spam\.example/);
});

test("intérêt sans JavaScript : retour sur la page, dans la bonne langue", async () => {
  const html = { accept: "text/html" };
  const to = async (over, status) => (await make(world(status)).lead(ask(over, html))).headers.get("location");
  assert.equal(await to({}), "https://site.test/fr/admissions-2027/apply#notified");
  assert.equal(await to({ language: "en" }), "https://site.test/admissions-2027/apply#notified");
  assert.equal(await to({}, (m) => (m.to[0] === "team@example.test" ? 200 : 500)), "https://site.test/fr/admissions-2027/apply#noted");
  assert.equal(await to({ email: "x" }), "https://site.test/fr/admissions-2027/apply#notify-error");
});

test("mode « interest » : aucune candidature de la campagne n'atteint Stripe", async () => {
  const w = world();
  const f = new FormData();
  f.set("flow", "2027"); f.set("language", "fr");
  const res = await make(w).apply(new Request("https://site.test/api/apply", { method: "POST", body: f }));
  assert.equal(res.status, 403);
  assert.deepEqual(await res.json(), { error: "not_open" });
  assert.equal(w.calls.length, 0);
});

test("pages générées : même mode que le serveur, sans paiement ni candidature en mode « interest »", () => {
  for (const folder of ["", "fr/"]) {
    for (const page of ["", "master/", "phd/", "apply/"]) {
      const html = readFileSync(new URL(`../${folder}admissions-2027/${page}index.html`, import.meta.url), "utf8");
      const interest = html.includes('name="interest" value="on"');
      assert.equal(interest, MODE === "interest", folder + page);
      if (!interest) continue;
      assert.doesNotMatch(html, /\/api\/apply|\/admissions-2027\/apply\?program/);
      assert.doesNotMatch(html, /Start your application|Commencer ma candidature|data-film/);
      assert.doesNotMatch(html, /\bprivate\b|privée|nonprofit|non lucratif/i);
      assert.equal(html.match(/id="notify"/g).length, 1);
    }
  }
});
