// Lien court de paiement : ameribridge-univ.org/payer/AB-XXXXXXXX (FR) et /pay/AB-XXXXXXXX (EN).
// La première page ne lit rien chez Stripe et n'affiche rien de personnel ; le paiement n'est cherché qu'au clic.
// Aucun lien de paiement n'est enregistré dans le dépôt : il est retrouvé chez Stripe à partir de la référence.
const REF = /^AB-[A-HJ-NP-Z2-9]{8}$/;

export function readPayLink(url) {
  const u = new URL(url);
  const path = u.pathname.match(/^\/(payer|pay)\/([^/]+)\/?$/);
  // Une messagerie colle souvent le point de fin de phrase au lien.
  const ref = String(path?.[2] || u.searchParams.get("ref") || "").toUpperCase().replace(/(%[0-9A-F]{2}|[^A-Z0-9-])+$/, "");
  const lang = path ? (path[1] === "payer" ? "fr" : "en") : u.searchParams.get("lang") === "en" ? "en" : "fr";
  return { ref: REF.test(ref) ? ref : "", lang, go: u.searchParams.get("go") === "1" };
}

/** Les sessions de paiement d'une référence, y compris celles rouvertes par le lien de reprise de Stripe. */
export async function sessionsForRef({ cfg, fetchImpl, ref, pages = 10 }) {
  const all = [];
  let after = "";
  for (let i = 0; i < pages; i++) {
    const res = await fetchImpl(`https://api.stripe.com/v1/checkout/sessions?limit=100${after ? `&starting_after=${after}` : ""}`, {
      method: "GET", headers: { authorization: `Bearer ${cfg.stripeKey}` },
    });
    if (!res.ok) throw new Error(`stripe ${res.status}`);
    const body = await res.json();
    const data = Array.isArray(body.data) ? body.data : [];
    all.push(...data);
    if (!data.length || !body.has_more || all.some((s) => s.metadata?.ref === ref && !s.recovered_from)) break;
    after = data[data.length - 1].id;
  }
  const ours = new Set(all.filter((s) => s.metadata?.ref === ref && s.metadata?.kind === "application").map((s) => s.id));
  return all.filter((s) => ours.has(s.id) || ours.has(s.recovered_from));
}

/** La page encore ouverte la plus récente, sinon le lien de reprise de Stripe tant qu'il est valable. */
export function payableUrl(sessions, nowMs) {
  const newest = [...sessions].sort((a, b) => (b.created || 0) - (a.created || 0));
  const open = newest.find((s) => s.status === "open" && s.url);
  if (open) return open.url;
  const recovery = newest.map((s) => s.after_expiration?.recovery)
    .find((r) => r?.url && (!r.expires_at || r.expires_at * 1000 > nowMs));
  return recovery?.url || null;
}

const TEXT = {
  fr: {
    tagline: "Université américaine, en ligne", ref: "Référence", question: "Une question ? Écrivez-nous sur WhatsApp :",
    ready: ["Frais de candidature", "20 $ US, non remboursables.", "Payer 20 $ US", "Le paiement se fait sur la page sécurisée de Stripe. Ce paiement ne vaut pas admission."],
    paid: ["Paiement déjà reçu", "Vous n’avez rien à payer."],
    unknown: ["Lien introuvable", "Vérifiez le lien reçu, ou écrivez-nous."],
    expired: ["Ce lien a expiré", "Vous pouvez remplir à nouveau le formulaire.", "Reprendre ma candidature"],
    retry: ["Le paiement ne s’ouvre pas", "Réessayez dans quelques minutes.", "Réessayer"],
    share: "Paiement sécurisé des frais de candidature, 20 $ US.",
  },
  en: {
    tagline: "An American university, fully online", ref: "Reference", question: "A question? Write to us on WhatsApp:",
    ready: ["Application fee", "USD 20, non-refundable.", "Pay USD 20", "You pay on Stripe’s secure page. This payment does not mean admission."],
    paid: ["Payment already received", "You have nothing to pay."],
    unknown: ["Link not found", "Check the link you received, or write to us."],
    expired: ["This link has expired", "You can fill in the form again.", "Apply again"],
    retry: ["The payment page is not opening", "Please try again in a few minutes.", "Try again"],
    share: "Secure payment of the application fee, USD 20.",
  },
};

export function payPage(status, { lang, state, ref = "", apply = "" }) {
  const t = TEXT[lang];
  const [title, text, button, note] = t[state];
  const self = `/${lang === "fr" ? "payer" : "pay"}/${ref}`;
  const href = state === "ready" || state === "retry" ? `${self}?go=1` : state === "expired" ? apply : "";
  const html = `<!doctype html>
<html lang="${lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>${title} · AmeriBridge University</title>
<meta property="og:title" content="AmeriBridge University: ${t.ready[0].toLowerCase()}">
<meta property="og:description" content="${t.share}">
<meta property="og:image" content="https://www.ameribridge-univ.org/assets/img/lp-share.jpg">
<link rel="icon" href="/assets/img/favicon.svg" type="image/svg+xml">
<style>
@font-face{font-family:'Outfit';src:url(/assets/fonts/outfit-latin.woff2) format('woff2');font-weight:100 900;font-display:swap}
body{margin:0;background:#001F3F;color:#001F3F;font:400 17px/1.5 'Outfit',system-ui,-apple-system,sans-serif}
main{max-width:440px;margin:0 auto;padding:28px 18px 40px}
header{text-align:center;color:#fff;margin-bottom:22px}
header img{width:190px;height:auto}
header p{margin:6px 0 0;font-size:15px;color:#8FD0DE}
section{background:#fff;padding:26px 22px;border-top:6px solid #0089AA;border-bottom:3px solid #F2BB26}
h1{margin:0 0 8px;font-size:28px;line-height:1}
p{margin:8px 0}
.ref{color:#4A5B6E;font-size:15px}
.btn{display:block;text-align:center;background:#F2BB26;color:#001F3F;font-weight:700;font-size:19px;text-decoration:none;border-radius:4px;padding:16px;margin:20px 0 12px}
.note{font-size:14px;color:#4A5B6E}
footer{color:#fff;text-align:center;font-size:14px;margin-top:22px}
footer a{color:#fff;font-weight:700}
footer address{font-style:normal;color:#8FD0DE;margin-top:12px;font-size:13px}
</style></head><body><main>
<header><img src="/assets/img/logo-white.svg" width="190" height="51" alt="AmeriBridge University"><p>${t.tagline}</p></header>
<section>
<h1>${title}</h1>
${ref ? `<p class="ref">${t.ref} ${ref}</p>` : ""}
<p>${text}</p>
${href && button ? `<a class="btn" href="${href}" rel="nofollow">${button}</a>` : ""}
${note ? `<p class="note">${note}</p>` : ""}
</section>
<footer><p>${t.question}<br><a href="https://wa.me/13022937499">+1 (302) 293-7499</a></p>
<address>1201 North Market Street, Suite 111-P25, Wilmington, DE 19801, United States</address></footer>
</main></body></html>`;
  return new Response(html, { status, headers: {
    "content-type": "text/html; charset=utf-8", "cache-control": "no-store", "referrer-policy": "no-referrer", "x-robots-tag": "noindex",
  } });
}
