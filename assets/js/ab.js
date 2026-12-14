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

  /* Formulaires. Contact et intérêt : Formspree. Candidature : /api/apply, puis page de paiement Stripe.
     Sans JavaScript, l'envoi natif fonctionne dans les deux cas. */
  const T = {
    en: { required: "This field is required.", email: "Enter a valid email address, like name@example.com.",
      phone: "Enter your number with the country code, like +221 77 123 45 67.", consent: "Please tick this box so we can contact you.",
      sending: "Sending…", fail: "Your request was not sent. Check your connection and try again, or write to us on WhatsApp.",
      agree: "Please tick this box to send your application.", noFile: "Add this document.", pick: "Choose the program you are applying to.", choose: "Choose a program.",
      tooShort: "Write at least one short sentence (20 characters).",
      badType: "Use a PDF file.", tooBig: "This file is larger than 3 MB. Make the PDF lighter, then add it again.",
      totalBig: "Your files together are larger than 4 MB. Make the PDFs lighter, then add them again.",
      sendingDocs: "Sending your documents…", opening: "Opening the secure payment page…",
      unavailable: "Online applications are not available right now. Please write to us on WhatsApp.",
      payment_unavailable: "The payment page could not be opened and nothing was sent. Please try again in a moment, or write to us on WhatsApp.",
      documents_not_sent: "Your documents could not be sent, and nothing was charged. Please try again, or write to us on WhatsApp.",
      invalid: "Your application could not be read. Please check the form and try again.",
      not_open: "Applications are not open yet: nothing was sent and nothing was charged. Reload this page to get notified.",
      already_paid: "A payment is already recorded for this e-mail and program. Do not pay again: check your inbox or write to us on WhatsApp.",
      cancelled: "The payment was not completed, so your application is not complete. You can send it again, or write to us on WhatsApp." },
    fr: { required: "Ce champ est obligatoire.", email: "Saisissez une adresse e-mail valide, comme nom@exemple.com.",
      phone: "Saisissez votre numéro avec l’indicatif du pays, comme +221 77 123 45 67.", consent: "Cochez cette case pour que nous puissions vous contacter.",
      sending: "Envoi en cours…", fail: "Votre demande n’a pas été envoyée. Vérifiez votre connexion et réessayez, ou écrivez-nous sur WhatsApp.",
      agree: "Cochez cette case pour envoyer votre candidature.", noFile: "Ajoutez ce document.", pick: "Choisissez le programme auquel vous candidatez.", choose: "Choisissez un programme.",
      tooShort: "Écrivez au moins une courte phrase (20 caractères).",
      badType: "Utilisez un fichier PDF.", tooBig: "Ce fichier dépasse 3 Mo. Allégez le PDF, puis ajoutez-le à nouveau.",
      totalBig: "Vos fichiers ensemble dépassent 4 Mo. Allégez les PDF, puis ajoutez-les à nouveau.",
      sendingDocs: "Envoi de vos documents…", opening: "Ouverture de la page de paiement sécurisée…",
      unavailable: "La candidature en ligne n’est pas disponible pour le moment. Écrivez-nous sur WhatsApp.",
      payment_unavailable: "La page de paiement n’a pas pu s’ouvrir et rien n’a été envoyé. Réessayez dans un instant, ou écrivez-nous sur WhatsApp.",
      documents_not_sent: "Vos documents n’ont pas pu être envoyés, et rien n’a été débité. Réessayez, ou écrivez-nous sur WhatsApp.",
      invalid: "Votre candidature n’a pas pu être lue. Vérifiez le formulaire et réessayez.",
      not_open: "Les candidatures ne sont pas encore ouvertes : rien n’a été envoyé ni débité. Rechargez cette page pour être informé de l’ouverture.",
      already_paid: "Un paiement est déjà enregistré pour cette adresse et ce programme. Ne payez pas à nouveau : consultez votre boîte ou écrivez-nous sur WhatsApp.",
      cancelled: "Le paiement n’a pas été effectué : votre candidature n’est donc pas complète. Vous pouvez la renvoyer, ou nous écrire sur WhatsApp." },
  }[lang];
  const FILE_MAX = 3 * 1024 * 1024, TOTAL_MAX = 4 * 1024 * 1024, KINDS = ["application/pdf"];
  const size = (n) => (n < 1048576 ? Math.max(1, Math.round(n / 1024)) + " KB" : (n / 1048576).toFixed(1) + " MB");

  /* Une photo de téléphone pèse souvent plus de 3 Mo : on la réduit avant l'envoi (2200 px, JPEG). */
  async function shrink(file) {
    if (!file.type.startsWith("image/") || !window.createImageBitmap) return file;
    try {
      const bmp = await createImageBitmap(file, { imageOrientation: "from-image" });
      const k = Math.min(1, 2200 / Math.max(bmp.width, bmp.height));
      const canvas = document.createElement("canvas");
      canvas.width = Math.round(bmp.width * k);
      canvas.height = Math.round(bmp.height * k);
      const ctx = canvas.getContext("2d");
      ctx.fillStyle = "#fff";
      ctx.fillRect(0, 0, canvas.width, canvas.height);
      ctx.drawImage(bmp, 0, 0, canvas.width, canvas.height);
      const blob = await new Promise((ok) => canvas.toBlob(ok, "image/jpeg", 0.85));
      if (!blob || blob.size >= file.size) return file;
      return new File([blob], file.name.replace(/\.[^.]+$/, "") + ".jpg", { type: "image/jpeg" });
    } catch (err) { return file; }
  }

  $$("form[data-form]").forEach((form) => {
    form.noValidate = true;
    const kind = form.dataset.form, applying = kind === "apply";
    const status = $$(".status", form).pop(), button = $("button[type=submit]", form);
    const utm = new URLSearchParams(location.search);
    const source = ["utm_source", "utm_medium", "utm_campaign"].map((k) => utm.get(k)).filter(Boolean).join(" / ");
    if (source && form.elements.source) form.elements.source.value = source.slice(0, 120);
    const docs = {}, docError = {};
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
      if (el.type === "file") return docError[el.name] || (el.required && !docs[el.name] ? T.noFile : "");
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
      $$("input[type=file]", form).forEach((input) => {
        const note = document.createElement("small");
        note.className = "picked";
        note.setAttribute("aria-live", "polite");
        input.closest(".field").append(note);
        input.addEventListener("change", () => {
          working = (async () => {
            delete docs[input.name]; delete docError[input.name];
            note.textContent = "";
            const original = input.files[0];
            if (original) {
              const file = await shrink(original);
              if (!KINDS.includes(file.type)) docError[input.name] = T.badType;
              else if (file.size > FILE_MAX) docError[input.name] = T.tooBig;
              else { docs[input.name] = file; note.textContent = file.name + " · " + size(file.size); }
            }
            check(input);
            if (!docError[input.name] && total() > TOTAL_MAX) show(input, T.totalBig);
          })();
        });
      });
    }

    const fail = (text, el = status) => {
      el.className = el === status ? "status bad" : "status top bad";
      el.textContent = text;
    };
    const reset = (label) => { button.disabled = false; button.innerHTML = label; };
    const label = button.innerHTML;

    if (applying) {
      const q = new URLSearchParams(location.search);
      const code = q.get("apply") || (q.get("payment") === "cancelled" ? "cancelled" : "");
      if (code) fail(T[code] || T.invalid, $(".status.top", form));
      addEventListener("pageshow", (e) => { if (e.persisted) reset(label); });
    }

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (form.elements._gotcha?.value) return;
      await working;
      const bad = [...form.elements].filter((el) => el.willValidate && !(el.type === "radio" && el !== form.elements.program?.[0]) && !check(el));
      if (!bad.length && applying && total() > TOTAL_MAX) { show($("input[type=file]", form), T.totalBig); bad.push($("input[type=file]", form)); }
      /* La candidature par étapes (lp.js) affiche d'abord l'étape du champ à corriger. */
      if (bad.length) { form.dispatchEvent(new CustomEvent("ab:invalid", { detail: bad[0] })); bad[0].focus(); return; }
      button.disabled = true;
      const closed = applying && form.dataset.closed === "1"; // paiement pas encore réglé (lp.js)
      button.textContent = applying && !closed ? T.sendingDocs : T.sending;
      status.className = "status";
      status.textContent = "";
      try {
        const body = new FormData(form);
        if (applying) Object.entries(docs).forEach(([name, file]) => body.set(name, file, file.name));
        const res = closed ? null : await fetch(form.action, { method: "POST", body, headers: { Accept: "application/json" } });
        const data = res ? await res.json().catch(() => ({})) : {};
        if (applying) {
          if ((closed || (!res.ok && data.error === "unavailable")) && form.dataset.fallback) {
            /* Service de candidature pas encore réglé : les informations (sans fichiers) partent par le formulaire habituel. */
            const text = new FormData();
            ["program", "full_name", "email", "phone", "country", "highest_degree", "profession", "english_level", "motivation", "research_summary", "language", "source"]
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
            const text = { required: T.required, email: T.email, phone: T.phone, consent: T.agree, too_large: T.tooBig, type: T.badType, total_too_large: T.totalBig, too_short: T.tooShort };
            const one = (name) => { const el = form.elements[name]; return el instanceof RadioNodeList ? el[0] : el; };
            Object.entries(fields).forEach(([name, c]) => { const el = one(name); if (el) show(el, name === "program" ? T.pick : c === "required" && el.type === "file" ? T.noFile : text[c] || T.required); });
            const firstBad = Object.keys(fields).map(one).find(Boolean);
            fail(T[data.error] || T.fail);
            if (firstBad) form.dispatchEvent(new CustomEvent("ab:invalid", { detail: firstBad }));
            firstBad?.focus();
            return reset(label);
          }
          track("apply_submit", { program: form.elements.program?.value || "" });
          form.dispatchEvent(new CustomEvent("ab:checkout", { detail: data }));
          button.textContent = T.opening;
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

  /* Page de confirmation : la référence vient de l'adresse, elle n'est affichée que si elle a la bonne forme. */
  const refBox = $("#ref");
  const ref = new URLSearchParams(location.search).get("ref") || "";
  if (refBox && /^AB-[A-Z2-9]{8}$/.test(ref)) { refBox.textContent = ref; $("#ref-line").hidden = false; }
  if (refBox) track("apply_received");
})();
