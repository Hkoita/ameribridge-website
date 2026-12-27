/* AmeriBridge — comportements du site. Aucune bibliothèque, aucun cookie. */
(() => {
  "use strict";
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const lang = document.documentElement.lang === "fr" ? "fr" : "en";

  /* Mesure : événements déposés dans dataLayer. Aucun outil tiers n'est chargé ici. */
  const track = (event, detail = {}) => {
    (window.dataLayer = window.dataLayer || []).push({ event, lang, ...detail });
  };
  if (document.body.dataset.page === "english-program") track("view_preparation");
  document.addEventListener("click", (e) => {
    const a = e.target.closest("a[href]");
    if (!a) return;
    if (a.href.startsWith("https://wa.me/")) track("whatsapp_click", { page: location.pathname });
    else if (a.hash === "#register") track("register_click", { page: location.pathname });
  });

  /* Menu mobile */
  const burger = $(".burger"), nav = $(".nav");
  if (burger && nav) {
    const set = (open) => {
      burger.setAttribute("aria-expanded", String(open));
      nav.classList.toggle("open", open);
      document.documentElement.style.overflow = open ? "hidden" : "";
      if (open) window.scrollTo(0, 0);
    };
    burger.addEventListener("click", () => set(burger.getAttribute("aria-expanded") !== "true"));
    addEventListener("keydown", (e) => {
      if (e.key === "Escape" && nav.classList.contains("open")) { set(false); burger.focus(); }
    });
    nav.addEventListener("click", (e) => { if (e.target.closest("a")) set(false); });
    matchMedia("(min-width: 1061px)").addEventListener("change", () => set(false));
  }

  /* Méga-menu « Academics » */
  const wrap = $(".has-mega");
  if (wrap) {
    const btn = $(".mega-btn", wrap);
    const wide = matchMedia("(min-width: 1061px)"), mouse = matchMedia("(hover: hover) and (pointer: fine)");
    let timer, byHover = false;
    const open = (on) => {
      clearTimeout(timer);
      btn.setAttribute("aria-expanded", String(on));
      wrap.classList.toggle("open", on);
      if (!on) byHover = false;
    };
    btn.addEventListener("click", () => {
      // Ouvert par le survol : le premier clic le garde ouvert au lieu de le refermer.
      if (byHover) { byHover = false; return; }
      open(!wrap.classList.contains("open"));
    });
    wrap.addEventListener("pointerenter", () => {
      if (!wide.matches || !mouse.matches) return;
      clearTimeout(timer);
      timer = setTimeout(() => { if (!wrap.classList.contains("open")) { open(true); byHover = true; } }, 90);
    });
    wrap.addEventListener("pointerleave", () => {
      if (!wide.matches || !mouse.matches) return;
      clearTimeout(timer);
      timer = setTimeout(() => open(false), 240);
    });
    wrap.addEventListener("focusout", (e) => { if (wide.matches && !wrap.contains(e.relatedTarget)) open(false); });
    addEventListener("keydown", (e) => { if (e.key === "Escape" && wrap.classList.contains("open")) { open(false); btn.focus(); } });
    document.addEventListener("click", (e) => { if (wide.matches && !wrap.contains(e.target)) open(false); });
    wide.addEventListener("change", () => open(false));
  }

  /* Diaporama */
  const hero = $(".hero");
  if (hero) {
    const slides = $$(".slide", hero), dots = $$(".dots button", hero);
    const toggle = $(".play", hero);
    let i = 0, timer = 0, userPaused = calm.matches, held = false, visible = true;
    const load = (n) => {
      $$("[data-src],[data-srcset]", slides[(n + slides.length) % slides.length]).forEach((el) => {
        if (el.dataset.srcset) { el.srcset = el.dataset.srcset; el.removeAttribute("data-srcset"); }
        if (el.dataset.src) { el.src = el.dataset.src; el.removeAttribute("data-src"); }
      });
    };
    const schedule = () => {
      clearTimeout(timer);
      const run = !userPaused && !held && visible && !document.hidden;
      hero.classList.remove("playing");
      if (!run) return;
      void hero.offsetWidth;
      hero.classList.add("playing");
      timer = setTimeout(() => go(i + 1), 7000);
    };
    const go = (n) => {
      const next = (n + slides.length) % slides.length;
      load(next);
      slides.forEach((s, k) => {
        s.classList.toggle("on", k === next);
        s.inert = k !== next;
      });
      dots.forEach((d, k) => d.setAttribute("aria-current", String(k === next)));
      i = next;
      setTimeout(() => load(i + 1), 1200);
      schedule();
    };
    const label = () => {
      toggle.setAttribute("aria-label", toggle.dataset[userPaused ? "play" : "pause"]);
      $(".i-pause", toggle).style.display = userPaused ? "none" : "";
      $(".i-play", toggle).style.display = userPaused ? "" : "none";
    };
    $(".prev", hero).addEventListener("click", () => go(i - 1));
    $(".next", hero).addEventListener("click", () => go(i + 1));
    dots.forEach((d, k) => d.addEventListener("click", () => go(k)));
    toggle.addEventListener("click", () => { userPaused = !userPaused; label(); schedule(); });
    hero.addEventListener("focusin", (e) => { if (!e.target.closest(".controls")) { held = true; schedule(); } });
    hero.addEventListener("focusout", () => { held = false; schedule(); });
    hero.addEventListener("pointerover", (e) => { if (e.pointerType === "mouse" && e.target.closest(".btn")) { held = true; schedule(); } });
    hero.addEventListener("pointerout", (e) => { if (held && e.pointerType === "mouse" && e.target.closest(".btn")) { held = false; schedule(); } });
    let x0 = null, y0 = 0;
    hero.addEventListener("touchstart", (e) => { x0 = e.touches[0].clientX; y0 = e.touches[0].clientY; }, { passive: true });
    hero.addEventListener("touchend", (e) => {
      if (x0 === null) return;
      const dx = e.changedTouches[0].clientX - x0, dy = e.changedTouches[0].clientY - y0;
      if (Math.abs(dx) > 48 && Math.abs(dx) > Math.abs(dy) * 1.4) go(i + (dx < 0 ? 1 : -1));
      x0 = null;
    }, { passive: true });
    document.addEventListener("visibilitychange", schedule);
    new IntersectionObserver(([e]) => { visible = e.isIntersecting; schedule(); }, { threshold: 0.25 }).observe(hero);
    slides.forEach((s, k) => { s.inert = k !== 0; });
    label();
    addEventListener("load", () => { load(1); schedule(); });
  }

  /* Scène About (accueil) : trois temps pilotés par le défilement.
     Grand écran : scène épinglée. Ailleurs : seules les voies se tracent à l'arrivée de la carte. */
  const about = $(".about-ab");
  if (about) {
    const world = $(".ab-world", about);
    const pinned = matchMedia("(min-width: 1000px) and (min-height: 760px)");
    const clamp = (v) => Math.min(1, Math.max(0, v));
    let raf = 0, live = false;
    const put = (a, b, c) => {
      about.style.setProperty("--a", a.toFixed(3));
      about.style.setProperty("--b", b.toFixed(3));
      about.style.setProperty("--c", c.toFixed(3));
    };
    const frame = () => {
      raf = 0;
      const vh = innerHeight, r = about.getBoundingClientRect();
      if (pinned.matches) {
        const enter = clamp((vh - r.top) / vh);
        const p = clamp(-r.top / Math.max(1, r.height - vh));
        put(clamp((enter - 0.3) / 0.6), clamp(p / 0.62), clamp((p - 0.5) / 0.35));
      } else {
        const w = world.getBoundingClientRect();
        put(1, clamp((vh - w.top) / (vh * 0.75)), 1);
      }
    };
    const tick = () => { if (!raf) raf = requestAnimationFrame(frame); };
    const mode = () => {
      const on = !calm.matches;
      about.classList.toggle("scene", on && pinned.matches);
      if (on && !live) { addEventListener("scroll", tick, { passive: true }); addEventListener("resize", tick); live = true; }
      if (!on && live) { removeEventListener("scroll", tick); removeEventListener("resize", tick); live = false; }
      if (on) tick(); else ["--a", "--b", "--c"].forEach((k) => about.style.removeProperty(k));
    };
    pinned.addEventListener("change", mode);
    calm.addEventListener("change", mode);
    mode();
  }

  /* Apparitions au défilement */
  const seen = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); seen.unobserve(e.target); } });
  }, { rootMargin: "0px 0px -8% 0px" });
  $$(".reveal,.wipe").forEach((el) => seen.observe(el));

  /* Vidéo de présentation : bouton « Lire », chapitres qui suivent la lecture.
     Sur la landing (data-autoplay) : lecture sans le son dès que la section est visible, bouton « Activer le son ». */
  $$(".film").forEach((section) => {
    const video = $("video", section), play = $("[data-film-play]", section);
    const chips = $$(".film-chapters li", section), starts = chips.map((li) => Number($("button", li).dataset.at));
    chips.forEach((li, i) => li.style.setProperty("--i", i));
    video.controls = false;
    play.hidden = false;
    const start = () => { play.hidden = true; video.controls = true; section.classList.add("playing"); };
    const seek = (at) => {
      start();
      if (video.readyState >= 1) video.currentTime = at;
      else video.addEventListener("loadedmetadata", () => { video.currentTime = at; }, { once: true });
      video.play().catch(() => {});
    };
    play.addEventListener("click", () => { seek(0); video.focus({ preventScroll: true }); });
    chips.forEach((li, i) => $("button", li).addEventListener("click", () => seek(starts[i] + 0.01)));
    video.addEventListener("play", start);
    const sound = $("[data-film-sound]", section);
    if (section.hasAttribute("data-autoplay") && sound && !calm.matches && "IntersectionObserver" in window) {
      let auto = true; // tant que la personne n'a pas pris la main
      const stopAuto = () => { auto = false; sound.hidden = true; };
      sound.addEventListener("click", () => { stopAuto(); video.muted = false; video.currentTime = 0; video.play().catch(() => {}); });
      play.addEventListener("click", () => { if (auto) { stopAuto(); video.muted = false; } });
      chips.forEach((li) => $("button", li).addEventListener("click", () => { if (auto) { stopAuto(); video.muted = false; } }));
      video.addEventListener("volumechange", () => { if (auto && !video.muted) stopAuto(); });
      new IntersectionObserver(([e]) => {
        if (!auto) return;
        if (e.isIntersecting) {
          video.muted = true;
          video.play().then(() => { sound.hidden = false; }).catch(() => {});
        } else if (!video.paused) video.pause();
      }, { threshold: 0.5 }).observe(video);
    }
    const strip = $(".film-chapters", section);
    let shown = -1;
    video.addEventListener("timeupdate", () => {
      const now = video.currentTime, end = video.duration || 72.5;
      chips.forEach((li, i) => {
        const from = starts[i], to = starts[i + 1] ?? end;
        const on = now >= from && now < to;
        li.classList.toggle("now", on);
        // Sur téléphone, la bande des chapitres glisse vers le chapitre en cours (sans bouger la page).
        if (on && i !== shown) { shown = i; strip.scrollTo({ left: li.offsetLeft - strip.offsetLeft, behavior: calm.matches ? "auto" : "smooth" }); }
        li.querySelector("i").style.setProperty("--p", Math.max(0, Math.min(1, (now - from) / (to - from))).toFixed(3));
      });
    });
  });

  /* Le trajet d'inscription : les voies suivent le défilement */
  const route = $(".route");
  if (route && !calm.matches) {
    const fill = $(".fill", route), steps = $$("li", route);
    let queued = false;
    const draw = () => {
      queued = false;
      const r = route.getBoundingClientRect(), mark = innerHeight * 0.62;
      fill.style.setProperty("--p", Math.max(0, Math.min(1, (mark - r.top) / r.height)));
      steps.forEach((li) => li.classList.toggle("reached", li.getBoundingClientRect().top < mark));
    };
    addEventListener("scroll", () => { if (!queued) { queued = true; requestAnimationFrame(draw); } }, { passive: true });
    draw();
  } else if (route) {
    $$("li", route).forEach((li) => li.classList.add("reached"));
  }

  /* La barre mobile s'efface devant le formulaire et le pied de page */
  const dock = $(".dock");
  if (dock) {
    const blockers = new Set();
    const watch = new IntersectionObserver((entries) => {
      entries.forEach((e) => blockers[e.isIntersecting ? "add" : "delete"](e.target));
      dock.classList.toggle("away", blockers.size > 0);
    });
    $$("form.form, .foot, .home-hero .lp-actions").forEach((el) => watch.observe(el));
  }

  /* Formulaires. Contact et intérêt : Formspree. Candidature : /api/apply, puis la page « prenez rendez-vous ».
     Sans JavaScript, l'envoi natif fonctionne dans les deux cas. */
  const T = {
    en: { required: "This field is required.", email: "Enter a valid email address, like name@example.com.",
      phone: "Enter your number with the country code, like +221 77 123 45 67.", consent: "Please tick this box so we can contact you.",
      sending: "Sending…", fail: "Your request was not sent. Check your connection and try again, or write to us on WhatsApp.",
      agree: "Please tick this box to send your application.", noFile: "Add this document.", pick: "Choose the program you are applying to.", choose: "Choose a program.",
      tooShort: "Write at least one short sentence (20 characters).",
      badType: "Use a PDF or a photo (JPG, PNG).", tooBig: "This PDF is over {max} MB. Take photos of its pages instead: we turn them into one light PDF.",
      totalBig: "Your documents together are over 4 MB. Replace the largest PDF with photos of its pages: we make them lighter.",
      unreadable: "This photo could not be read. Try a JPG or PNG photo, or a PDF.", mix: "Choose one PDF, or one or several photos, not both.",
      tooMany: "Too many pages to stay under {max} MB. Remove some pages.", preparing: "Preparing your photos…",
      pages: (n) => (n > 1 ? `${n} pages` : "1 page"), addPage: "Add a page", remove: "Remove",
      sendingDocs: "Sending your documents…", finishing: "Almost done…", opening: "Application received…",
      unavailable: "Online applications are not available right now. Please write to us on WhatsApp.",
      documents_not_sent: "Your documents could not be sent, so your application was not received. Please try again, or write to us on WhatsApp.",
      invalid: "Your application could not be read. Please check the form and try again.",
      not_open: "Applications are not open yet: nothing was sent and nothing was charged. Reload this page to get notified.",
      already_paid: "A payment is already recorded for this e-mail and program. Do not pay again: check your inbox or write to us on WhatsApp.",
      cancelled: "The payment was not completed. The fee is paid after your call with an advisor: write to us on WhatsApp if you need help." },
    fr: { required: "Ce champ est obligatoire.", email: "Saisissez une adresse e-mail valide, comme nom@exemple.com.",
      phone: "Saisissez votre numéro avec l’indicatif du pays, comme +221 77 123 45 67.", consent: "Cochez cette case pour que nous puissions vous contacter.",
      sending: "Envoi en cours…", fail: "Votre demande n’a pas été envoyée. Vérifiez votre connexion et réessayez, ou écrivez-nous sur WhatsApp.",
      agree: "Cochez cette case pour envoyer votre candidature.", noFile: "Ajoutez ce document.", pick: "Choisissez le programme auquel vous candidatez.", choose: "Choisissez un programme.",
      tooShort: "Écrivez au moins une courte phrase (20 caractères).",
      badType: "Utilisez un PDF ou une photo (JPG, PNG).", tooBig: "Ce PDF dépasse {max} Mo. Photographiez plutôt ses pages : nous en faisons un seul PDF léger.",
      totalBig: "Vos pièces ensemble dépassent 4 Mo. Remplacez le PDF le plus lourd par des photos de ses pages : nous les allégeons.",
      unreadable: "Cette photo n’a pas pu être lue. Essayez une photo JPG ou PNG, ou un PDF.", mix: "Choisissez un seul PDF, ou une ou plusieurs photos, pas les deux.",
      tooMany: "Trop de pages pour rester sous {max} Mo. Retirez-en quelques-unes.", preparing: "Préparation de vos photos…",
      pages: (n) => (n > 1 ? `${n} pages` : "1 page"), addPage: "Ajouter une page", remove: "Retirer",
      sendingDocs: "Envoi de vos documents…", finishing: "Presque terminé…", opening: "Candidature reçue…",
      unavailable: "La candidature en ligne n’est pas disponible pour le moment. Écrivez-nous sur WhatsApp.",
      documents_not_sent: "Vos documents n’ont pas pu être envoyés : votre candidature n’est pas reçue. Réessayez, ou écrivez-nous sur WhatsApp.",
      invalid: "Votre candidature n’a pas pu être lue. Vérifiez le formulaire et réessayez.",
      not_open: "Les candidatures ne sont pas encore ouvertes : rien n’a été envoyé ni débité. Rechargez cette page pour être informé de l’ouverture.",
      already_paid: "Un paiement est déjà enregistré pour cette adresse et ce programme. Ne payez pas à nouveau : consultez votre boîte ou écrivez-nous sur WhatsApp.",
      cancelled: "Le paiement n’a pas été effectué. Les frais se paient après votre rendez-vous avec un conseiller : écrivez-nous sur WhatsApp si besoin." },
  }[lang];
  const TOTAL_MAX = 4 * 1024 * 1024; // envoi classique : la plateforme refuse 4,5 Mo par requête
  const size = (n) => {
    const fr = lang === "fr";
    return n < 1048576 ? Math.max(1, Math.round(n / 1024)) + (fr ? " Ko" : " KB") : (n / 1048576).toFixed(1).replace(".", fr ? "," : ".") + (fr ? " Mo" : " MB");
  };

  /* Des photos de pages deviennent un seul PDF, fabriqué sur l'appareil : une page A4 par photo, sans bibliothèque. */
  /* pdf:start */
  function pagesToPdf(pages) {
    const enc = new TextEncoder(), parts = [], at = [];
    let length = 0;
    const push = (x) => { const bytes = typeof x === "string" ? enc.encode(x) : x; parts.push(bytes); length += bytes.length; };
    const object = (n, head, stream) => {
      at[n] = length;
      push(`${n} 0 obj\n${head}\n`);
      if (stream) { push("stream\n"); push(stream); push("\nendstream\n"); }
      push("endobj\n");
    };
    push("%PDF-1.4\n");
    object(1, "<< /Type /Catalog /Pages 2 0 R >>");
    object(2, `<< /Type /Pages /Count ${pages.length} /Kids [${pages.map((_, i) => `${3 + 3 * i} 0 R`).join(" ")}] >>`);
    pages.forEach((page, i) => {
      const n = 3 + 3 * i;
      const [w, h] = page.width > page.height ? [842, 595] : [595, 842];
      const k = Math.min(w / page.width, h / page.height), iw = page.width * k, ih = page.height * k;
      const draw = `q ${iw.toFixed(2)} 0 0 ${ih.toFixed(2)} ${((w - iw) / 2).toFixed(2)} ${((h - ih) / 2).toFixed(2)} cm /Im0 Do Q`;
      object(n, `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${w} ${h}] /Resources << /XObject << /Im0 ${n + 2} 0 R >> >> /Contents ${n + 1} 0 R >>`);
      object(n + 1, `<< /Length ${draw.length} >>`, draw);
      object(n + 2, `<< /Type /XObject /Subtype /Image /Width ${page.width} /Height ${page.height} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${page.bytes.length} >>`, page.bytes);
    });
    const count = 3 + 3 * pages.length, xref = length;
    push(`xref\n0 ${count}\n0000000000 65535 f \n`);
    for (let n = 1; n < count; n += 1) push(`${String(at[n]).padStart(10, "0")} 00000 n \n`);
    push(`trailer\n<< /Size ${count} /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF\n`);
    return parts;
  }
  /* pdf:end */

  /* Réglages du plus net au plus léger : [grand côté en pixels, qualité JPEG]. Le dernier reste lisible sur une page A4. */
  const LEVELS = [[2200, 0.82], [2000, 0.74], [1800, 0.66], [1600, 0.58]];
  const decode = async (file) => {
    if (window.createImageBitmap) {
      try { return await createImageBitmap(file, { imageOrientation: "from-image" }); } catch (err) { /* essai par <img> */ }
    }
    const img = new Image(), url = URL.createObjectURL(file);
    try { img.src = url; await img.decode(); return img; } finally { URL.revokeObjectURL(url); }
  };
  const cache = new WeakMap(); // photo -> pages déjà encodées, par réglage
  async function encodePhoto(file, level) {
    const made = cache.get(file) || cache.set(file, []).get(file);
    if (made[level]) return made[level];
    const [side, quality] = LEVELS[level];
    const source = await decode(file);
    const k = Math.min(1, side / Math.max(source.width, source.height));
    const canvas = document.createElement("canvas");
    canvas.width = Math.round(source.width * k);
    canvas.height = Math.round(source.height * k);
    const ctx = canvas.getContext("2d");
    ctx.fillStyle = "#fff";
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    ctx.drawImage(source, 0, 0, canvas.width, canvas.height);
    source.close?.();
    const blob = await new Promise((ok) => canvas.toBlob(ok, "image/jpeg", quality));
    if (!blob) throw new Error("encode");
    made[level] = { width: canvas.width, height: canvas.height, bytes: new Uint8Array(await blob.arrayBuffer()) };
    return made[level];
  }
  const isPdf = (file) => file.type === "application/pdf" || /\.pdf$/i.test(file.name);
  const isPhoto = (file) => file.type.startsWith("image/") || /\.(jpe?g|png|heic|heif|webp)$/i.test(file.name);

  /* Envoi avec avancement réel : fetch ne le donne pas, XMLHttpRequest si. */
  const upload = (url, body, progress, method = "POST", headers = { Accept: "application/json" }) => new Promise((done, fail) => {
    const x = new XMLHttpRequest();
    x.open(method, url);
    Object.entries(headers).forEach(([name, value]) => x.setRequestHeader(name, value));
    x.upload.onprogress = (e) => { if (e.lengthComputable) progress(e.loaded / e.total); };
    x.onload = () => {
      let data = {};
      try { data = JSON.parse(x.responseText); } catch (err) { /* réponse de la plateforme, pas du serveur */ }
      done({ ok: x.status >= 200 && x.status < 300, status: x.status, data });
    };
    x.onerror = x.onabort = () => fail(new Error("network"));
    x.send(body);
  });

  $$("form[data-form]").forEach((form) => {
    form.noValidate = true;
    const kind = form.dataset.form, applying = kind === "apply";
    const status = $$(".status", form).pop(), button = $("button[type=submit]", form);
    const utm = new URLSearchParams(location.search);
    const source = ["utm_source", "utm_medium", "utm_campaign"].map((k) => utm.get(k)).filter(Boolean).join(" / ");
    if (source && form.elements.source) form.elements.source.value = source.slice(0, 120);
    const docs = {}, docError = {}, photos = {};
    let started = false, working = Promise.resolve();

    const show = (el, text) => {
      if (el.type === "radio") el = $("fieldset", form) || el;
      const host = el.closest(".field, .consent-wrap");
      if (!host) return !text;
      let note = $(".error", host);
      if (text) {
        if (!note) { note = document.createElement("span"); note.className = "error"; note.id = el.id + "-error"; host.append(note); }
        note.textContent = text;
        el.setAttribute("aria-invalid", "true");
        el.setAttribute("aria-describedby", note.id);
      } else {
        note?.remove();
        el.removeAttribute("aria-invalid");
        el.removeAttribute("aria-describedby");
      }
      return !text;
    };
    const message = (el) => {
      if (el.type === "file") return el.dataset.more ? "" : docError[el.name] || (el.required && !docs[el.name] ? T.noFile : "");
      if (el.type === "radio") return el.required && !form.elements[el.name].value ? (applying ? T.pick : T.choose) : "";
      const v = el.type === "checkbox" ? el.checked : el.value.trim();
      if (el.required && !v) return el.type === "checkbox" ? (applying ? T.agree : T.consent) : T.required;
      if (el.type === "email" && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) return T.email;
      if (el.type === "tel" && v && (v.replace(/\D/g, "").length < 7 || v.length > 24)) return T.phone;
      if (el.tagName === "TEXTAREA" && el.required && applying && v.length < 20) return T.tooShort;
      return "";
    };
    const check = (el) => show(el, message(el));
    const total = () => Object.values(docs).reduce((n, f) => n + f.size, 0);
    /* Coffre relié (/api/upload) : chaque document part seul, jusqu'à 10 Mo. Sinon, 4 Mo pour tout le dossier. */
    let vault = null;
    const vaultReady = !applying ? Promise.resolve() : fetch("/api/upload", { headers: { Accept: "application/json" }, signal: window.AbortSignal?.timeout?.(8000) })
      .then((r) => (r.ok ? r.json() : null))
      .then((v) => { if (v?.available) { vault = v; form.dataset.vault = String(v.fileMax); form.dispatchEvent(new CustomEvent("ab:docs")); } })
      .catch(() => {});
    const docMax = () => (vault ? vault.fileMax : TOTAL_MAX);
    const overTotal = () => !vault && total() > TOTAL_MAX;
    const limit = (text) => text.replace("{max}", String(Math.round(docMax() / 1048576)));

    form.addEventListener("input", (e) => {
      if (!started) { started = true; track(kind + "_start"); }
      if (e.target.type === "radio") show(e.target, "");
      else if (e.target.getAttribute("aria-invalid") && e.target.type !== "file") check(e.target);
    });

    if (applying) {
      /* Programme choisi : champs propres au programme (le résumé de recherche pour le PhD). */
      const program = () => form.elements.program?.value || "";
      const sync = () => {
        $$("[data-for]", form).forEach((box) => {
          const on = box.dataset.for === program();
          box.classList.toggle("shown", on);
          $$("textarea, input", box).forEach((el) => { el.required = on; if (!on) show(el, ""); });
        });
      };
      const wanted = new URLSearchParams(location.search).get("program");
      const preset = wanted && $(`input[name=program][value="${CSS.escape(wanted)}"]`, form);
      if (preset) preset.checked = true;
      $$("input[name=program]", form).forEach((r) => r.addEventListener("change", () => { sync(); show(r, ""); track("apply_program_" + r.value); }));
      sync();
      /* Pièces : un PDF tel quel, ou des photos réunies en un PDF. Les photos s'allègent ensemble
         jusqu'à ce que le dossier entier tienne dans la limite. */
      const inputs = $$("input[type=file]", form);
      const paint = (input) => {
        const name = input.name, doc = docs[name], note = input.closest(".field").querySelector(".picked");
        const label = doc ? (photos[name] ? `${T.pages(photos[name].length)} · ${size(doc.size)}` : `${doc.name} · ${size(doc.size)}`) : "";
        input.dataset.bytes = doc ? String(doc.size) : "";
        input.dataset.label = label;
        note.textContent = "";
        if (!doc) return;
        const add = (text, on) => {
          const b = document.createElement("button");
          b.type = "button"; b.className = "linkish"; b.textContent = text;
          b.addEventListener("click", on);
          note.append(" ", b);
        };
        note.append(`✓ ${label}`);
        if (photos[name]) add(T.addPage, () => input.closest(".field").querySelector("input[data-more]").click());
        add(T.remove, () => { input.value = ""; take(input, []); });
      };

      const fit = async () => {
        const fixed = inputs.filter((i) => docs[i.name] && !photos[i.name]).reduce((n, i) => n + docs[i.name].size, 0);
        const made = inputs.filter((i) => photos[i.name]);
        if (!made.length) return true;
        for (let level = 0; level < LEVELS.length; level += 1) {
          const built = [];
          let sum = fixed;
          for (const input of made) {
            const pages = [];
            for (const file of photos[input.name]) pages.push(await encodePhoto(file, level));
            const file = new File(pagesToPdf(pages), input.name + ".pdf", { type: "application/pdf" });
            built.push([input, file]);
            sum += file.size;
          }
          const fits = vault ? built.every(([, file]) => file.size <= vault.fileMax) : sum <= TOTAL_MAX;
          if (fits) { built.forEach(([input, file]) => { docs[input.name] = file; paint(input); }); return true; }
        }
        return false;
      };

      /* files : ce que la personne vient de choisir ; more : des pages à ajouter au document en cours. */
      const take = (input, files, more) => {
        const name = input.name;
        input.dataset.busy = "1";
        working = working.then(async () => {
          await vaultReady;
          const before = { doc: docs[name], pages: photos[name] };
          delete docError[name];
          if (!more) { delete docs[name]; delete photos[name]; }
          show(input, "");
          try {
            if (!files.length) await fit();
            else if (files.length === 1 && isPdf(files[0]) && !more) {
              if (files[0].size > docMax()) docError[name] = limit(T.tooBig);
              else { docs[name] = files[0]; if (!(await fit())) docError[name] = T.totalBig; }
            } else if (files.every(isPhoto)) {
              input.closest(".field").querySelector(".picked").textContent = T.preparing;
              photos[name] = [...(more ? before.pages || [] : []), ...files];
              if (!(await fit())) docError[name] = limit(T.tooMany);
            } else docError[name] = files.some(isPdf) ? T.mix : T.badType;
          } catch (err) { docError[name] = T.unreadable; }
          if (docError[name]) {
            /* Refus : on garde ce qui était déjà prêt quand on ajoutait une page, sinon le champ reste vide. */
            if (more && before.doc) { docs[name] = before.doc; photos[name] = before.pages; }
            else { delete docs[name]; delete photos[name]; input.value = ""; }
          }
          delete input.dataset.busy;
          paint(input);
          show(input, docError[name] || "");
          if (!docError[name] && overTotal()) show(input, T.totalBig);
          form.dispatchEvent(new CustomEvent("ab:docs"));
        });
      };

      inputs.forEach((input) => {
        const field = input.closest(".field");
        const note = document.createElement("small");
        note.className = "picked";
        note.setAttribute("aria-live", "polite");
        const more = document.createElement("input");
        more.type = "file"; more.accept = "image/*"; more.multiple = true; more.hidden = true; more.dataset.more = "1";
        field.append(note, more);
        /* Sans JavaScript le champ n'accepte que le PDF ; avec, les photos aussi. */
        input.accept = "application/pdf,.pdf,image/*";
        input.multiple = true;
        input.addEventListener("change", () => take(input, [...input.files]));
        more.addEventListener("change", (e) => {
          e.stopPropagation();
          const added = [...more.files];
          more.value = "";
          if (added.length) take(input, added, true);
        });
        more.addEventListener("input", (e) => e.stopPropagation());
      });
    }

    const fail = (text, el = status) => {
      el.className = el === status ? "status bad" : "status top bad";
      el.textContent = text;
    };
    const reset = (label) => { button.disabled = false; button.classList.remove("uploading"); button.innerHTML = label; };
    const label = button.innerHTML;

    if (applying) {
      const q = new URLSearchParams(location.search);
      const code = q.get("apply") || (q.get("payment") === "cancelled" ? "cancelled" : "");
      if (code) fail(T[code] || T.invalid, $(".status.top", form));
      addEventListener("pageshow", (e) => { if (e.persisted) reset(label); });
    }

    /* Dépôt direct dans le coffre : chaque PDF part seul, puis le formulaire sans les fichiers.
       Renvoie null si le coffre ne répond pas, pour repasser par l'envoi classique. */
    async function viaVault(body, progress) {
      const fields = new FormData();
      for (const [name, value] of body) if (typeof value === "string") fields.append(name, value);
      fields.set("vault_files", Object.keys(docs).join(","));
      try {
        const asked = await fetch("/api/upload", { method: "POST", body: fields, headers: { Accept: "application/json" } });
        const plan = await asked.json().catch(() => ({}));
        if (!asked.ok) return ["invalid_fields", "already_paid", "not_open"].includes(plan.error) ? { ok: false, status: asked.status, data: plan } : null;
        const all = total() || 1;
        let sent = 0;
        for (const file of plan.files) {
          const doc = docs[file.field];
          const put = await upload(file.url, doc, (ratio) => progress((sent + ratio * doc.size) / all), "PUT", file.headers);
          if (!put.ok) return null;
          sent += doc.size;
        }
        progress(1);
        fields.set("vault", plan.id);
      } catch (err) { return null; }
      const res = await upload(form.action, fields, () => {});
      return res.data.error === "documents_not_sent" ? null : res;
    }

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (form.elements._gotcha?.value) return;
      await working;
      const bad = [...form.elements].filter((el) => el.willValidate && !el.dataset.more && !(el.type === "radio" && el !== form.elements.program?.[0]) && !check(el));
      if (!bad.length && applying && overTotal()) { show($("input[type=file]", form), T.totalBig); bad.push($("input[type=file]", form)); }
      /* La candidature par étapes (lp.js) affiche d'abord l'étape du champ à corriger. */
      if (bad.length) { form.dispatchEvent(new CustomEvent("ab:invalid", { detail: bad[0] })); bad[0].focus(); return; }
      button.disabled = true;
      const closed = applying && form.dataset.closed === "1"; // candidature en ligne pas encore réglée (lp.js)
      button.textContent = applying && !closed ? T.sendingDocs : T.sending;
      status.className = "status";
      status.textContent = "";
      try {
        const body = new FormData(form);
        /* Les champs de fichier contiennent les choix bruts (photos) : on envoie les PDF prêts. */
        if (applying) $$("input[type=file][name]", form).forEach((i) => { body.delete(i.name); if (docs[i.name]) body.set(i.name, docs[i.name], docs[i.name].name); });
        let res = null, data = {};
        if (applying && !closed) {
          button.classList.add("uploading");
          const progress = (ratio) => {
            const percent = Math.round(ratio * 100);
            button.style.setProperty("--sent", percent + "%");
            button.textContent = ratio < 1 ? `${T.sendingDocs} ${percent}${lang === "fr" ? " " : ""}%` : T.finishing;
          };
          res = vault ? await viaVault(body, progress) : null;
          if (!res) { // pas de coffre, ou en panne : envoi classique, si le dossier tient dans une requête
            res = total() > TOTAL_MAX ? { ok: false, data: { error: "documents_not_sent" } } : await upload(form.action, body, progress);
          }
          data = res.data;
        } else if (!closed) {
          res = await fetch(form.action, { method: "POST", body, headers: { Accept: "application/json" } });
          data = await res.json().catch(() => ({}));
        }
        if (applying) {
          if ((closed || (!res.ok && data.error === "unavailable")) && form.dataset.fallback) {
            /* Service de candidature pas encore réglé : les informations (sans fichiers) partent par le formulaire habituel. */
            const text = new FormData();
            ["program", "full_name", "email", "phone", "country", "highest_degree", "profession", "english_level", "motivation", "research_summary", "language", "source", "call"]
              .forEach((n) => text.set(n, form.elements[n]?.value || ""));
            ["application_consent", "marketing_consent"].forEach((n) => { const box = form.elements[n]; if (box) text.set(n, box.checked ? "yes" : "no"); });
            text.set("application_type", "Application without documents (online upload unavailable)");
            text.set("_subject", "Application details only: " + ({ english: "English Preparation", mgph: "Master of Global Public Health", phd: "PhD in Health Sciences" }[form.elements.program?.value] || "Master of Global Public Health"));
            const sent = await fetch(form.dataset.fallback, { method: "POST", body: text, headers: { Accept: "application/json" } });
            if (!sent.ok) throw new Error(String(sent.status));
            track("apply_fallback");
            const done = $("#apply-fallback");
            form.hidden = true;
            done.hidden = false;
            done.focus();
            done.scrollIntoView({ block: "start" }); // le titre « bien reçu » reste visible sur téléphone
            return;
          }
          if (!res.ok) {
            const fields = data.fields || {};
            const text = { required: T.required, email: T.email, phone: T.phone, consent: T.agree, too_large: limit(T.tooBig), type: T.badType, total_too_large: T.totalBig, too_short: T.tooShort };
            const one = (name) => { const el = form.elements[name]; return el instanceof RadioNodeList ? el[0] : el; };
            Object.entries(fields).forEach(([name, c]) => { const el = one(name); if (el) show(el, name === "program" ? T.pick : c === "required" && el.type === "file" ? T.noFile : text[c] || T.required); });
            const firstBad = Object.keys(fields).map(one).find(Boolean);
            fail(T[data.error] || T.fail);
            if (firstBad) form.dispatchEvent(new CustomEvent("ab:invalid", { detail: firstBad }));
            firstBad?.focus();
            return reset(label);
          }
          track("apply_submit", { program: form.elements.program?.value || "" });
          form.dispatchEvent(new CustomEvent("ab:sent", { detail: data }));
          button.textContent = T.opening;
          /* Rendez-vous pas encore pris : la page suivante repropose le calendrier, déjà rempli. */
          if (!form.elements.call?.value) {
            try { sessionStorage.setItem(KEPT, JSON.stringify(Object.fromEntries(["full_name", "email", "phone", "program"].map((n) => [n, form.elements[n].value])))); } catch { /* stockage refusé */ }
          }
          location.href = data.url;
          return;
        }
        if (!res.ok) {
          /* « Être informé » : si nos e-mails ne sont pas réglés ou en panne, les coordonnées partent par le formulaire habituel. */
          if (res.status < 500 || !form.dataset.fallback) throw new Error(String(res.status));
          body.set("application_type", "Notify when applications open");
          body.set("_subject", "Interest: " + ({ english: "English Preparation", mgph: "Master of Global Public Health", phd: "PhD in Health Sciences" }[form.elements.program?.value] || "Master of Global Public Health"));
          const sent = await fetch(form.dataset.fallback, { method: "POST", body, headers: { Accept: "application/json" } });
          if (!sent.ok) throw new Error(String(sent.status));
        }
        track(kind + "_submit");
        /* L'e-mail de confirmation n'est annoncé que si le serveur dit qu'il est parti. */
        const done = $("#" + ((!data.confirmed && form.dataset.received) || form.dataset.done));
        form.hidden = true;
        done.hidden = false;
        done.classList.add("shown");
        done.focus();
        done.scrollIntoView({ block: "center" });
      } catch (err) {
        fail(T.fail);
        reset(label);
      }
    });
  });

  /* ---------------- Rendez-vous avec un conseiller : le calendrier Calendly s'ouvre dans la page.
     Le nom, l'adresse, le programme et la référence y sont déjà remplis. Calendly prévient la page quand c'est réservé. */
  const showBooked = (yes) => $$("[data-booked]").forEach((el) => { el.hidden = (el.dataset.booked === "yes") !== yes; });
  const pageRef = (/^AB-[A-Z2-9]{8}$/.exec(new URLSearchParams(location.search).get("ref") || "") || [""])[0];
  const CALENDLY = "https://calendly.com", KEPT = "ab-call";
  const kept = () => { try { return JSON.parse(sessionStorage.getItem(KEPT)) || {}; } catch { return {}; } };
  const PROGRAM_NAMES = { english: "English Preparation", mgph: "Master of Global Public Health", phd: "PhD in Health Sciences" };
  $$("[data-call]").forEach((box) => {
    const form = box.closest("form");
    const value = (name) => (form ? form.elements[name]?.value : kept()[name])?.trim() || "";
    const [open, wait, frame, help, told, done] = ["open", "wait", "frame", "help", "told", "done"].map((n) => $(`[data-call-${n}]`, box));
    const skip = $("[data-call-skip]", form || box);
    let iframe = null, ready = false, timer = 0, state = "", reference = "";
    const booked = () => (form ? form.elements.call.value : state);

    const paint = () => {
      const yes = Boolean(booked());
      open.hidden = yes || Boolean(iframe);
      wait.hidden = yes || !iframe || ready;
      frame.hidden = yes || !iframe;
      frame.classList.toggle("ready", ready);
      if (yes) help.hidden = true;
      done.hidden = !yes;
      if (skip) skip.hidden = yes;
      showBooked(yes);
    };

    /* La référence de la candidature, calculée comme sur le serveur (stableReference, server/shared.js). */
    const findReference = async () => {
      const id = value("submission_id");
      if (!form) return pageRef;
      if (!id || !window.crypto?.subtle) return "";
      const seed = new TextEncoder().encode(`${id}|${value("email").toLowerCase()}|${value("program")}`);
      const bytes = new Uint8Array(await crypto.subtle.digest("SHA-256", seed)).subarray(0, 8);
      return "AB-" + [...bytes].map((b) => "ABCDEFGHJKLMNPQRSTUVWXYZ23456789"[b % 32]).join("");
    };

    const show = async () => {
      if (booked()) return paint();
      reference = await findReference().catch(() => "");
      const link = new URL(box.dataset.call), phone = value("phone").replace(/^00/, "+");
      Object.entries({
        embed_domain: location.hostname, embed_type: "Inline", hide_event_type_details: "1",
        name: value("full_name"), email: value("email"), a1: [reference, PROGRAM_NAMES[value("program")]].filter(Boolean).join(" · "),
        a2: phone.startsWith("+") ? phone : "", // sans indicatif, Calendly devinerait un mauvais pays
      }).forEach(([k, v]) => { if (v) link.searchParams.set(k, v); });
      if (iframe?.src === link.href) return paint();
      iframe?.remove(); // réponses modifiées depuis : on rouvre avec les bonnes
      ready = false;
      iframe = document.createElement("iframe");
      iframe.title = lang === "fr" ? "Calendrier de rendez-vous (Calendly)" : "Appointment calendar (Calendly)";
      iframe.src = link.href;
      frame.append(iframe);
      help.hidden = true;
      clearTimeout(timer);
      timer = setTimeout(() => { if (!ready && !booked()) help.hidden = false; }, 9000);
      return paint();
    };

    const mark = (how) => {
      state = how;
      if (form) { form.elements.call.value = how; form.elements.call_ref.value = reference; }
      iframe?.remove();
      iframe = null;
      try { sessionStorage.removeItem(KEPT); } catch { /* stockage refusé */ }
      paint();
      track("call_booked", { how });
      box.dispatchEvent(new CustomEvent("ab:call-booked", { bubbles: true }));
      const target = form ? done : $("h1");
      if (!form) target.tabIndex = -1;
      target.focus({ preventScroll: true });
      target.scrollIntoView({ block: "center" });
    };

    open.addEventListener("click", (e) => { e.preventDefault(); show(); });
    $("a", help).addEventListener("click", () => { told.hidden = false; });
    told.addEventListener("click", () => mark("told"));
    box.addEventListener("ab:call", (e) => (e.detail?.open ? show() : paint())); // candidature par étapes (lp.js)
    if (!form) $("[data-call-go]")?.addEventListener("click", () => show());
    addEventListener("message", (e) => {
      if (!iframe || e.origin !== CALENDLY || e.source !== iframe.contentWindow) return;
      const { event, payload } = e.data || {};
      if (event === "calendly.event_type_viewed") { ready = true; help.hidden = true; paint(); }
      if (event === "calendly.page_height") {
        const height = parseInt(payload?.height, 10);
        // 800 px au moins : le bandeau de cookies de Calendly reste sous le calendrier au lieu de cacher les jours.
        if (height > 320 && !ready) { ready = true; help.hidden = true; paint(); }
        if (height > 320) iframe.style.height = Math.min(Math.max(height, 800), 1700) + "px";
      }
      if (event === "calendly.date_and_time_selected") box.scrollIntoView({ block: "start" });
      if (event === "calendly.event_scheduled") mark("booked");
    });
    if (form) paint();
  });
  if (new URLSearchParams(location.search).get("call") === "booked") showBooked(true);

  /* Page de confirmation : la référence vient de l'adresse, elle n'est affichée que si elle a la bonne forme. */
  const refBox = $("#ref");
  if (refBox && pageRef) { refBox.textContent = pageRef; $("#ref-line").hidden = false; }
  if (refBox) track("apply_received");
})();
