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
  if (document.body.dataset.page === "english-program") track("view_program");
  document.addEventListener("click", (e) => {
    const a = e.target.closest("a[href]");
    if (!a) return;
    if (a.href.startsWith("https://wa.me/")) track("whatsapp_click", { page: location.pathname });
    else if (a.href.startsWith("https://buy.stripe.com/")) track("payment_click", { page: location.pathname });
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

  /* Apparitions au défilement */
  const seen = new IntersectionObserver((entries) => {
    entries.forEach((e) => { if (e.isIntersecting) { e.target.classList.add("in"); seen.unobserve(e.target); } });
  }, { rootMargin: "0px 0px -8% 0px" });
  $$(".reveal,.wipe").forEach((el) => seen.observe(el));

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
    $$("form.form, .foot").forEach((el) => watch.observe(el));
  }

  /* Formulaires (Formspree). Sans JavaScript, l'envoi natif fonctionne. */
  const T = {
    en: { required: "This field is required.", email: "Enter a valid email address, like name@example.com.",
      phone: "Enter your number with the country code, like +221 77 123 45 67.", consent: "Please tick this box so we can contact you.",
      sending: "Sending…", fail: "Your request was not sent. Check your connection and try again, or write to us on WhatsApp." },
    fr: { required: "Ce champ est obligatoire.", email: "Saisissez une adresse e-mail valide, comme nom@exemple.com.",
      phone: "Saisissez votre numéro avec l’indicatif du pays, comme +221 77 123 45 67.", consent: "Cochez cette case pour que nous puissions vous contacter.",
      sending: "Envoi en cours…", fail: "Votre demande n’a pas été envoyée. Vérifiez votre connexion et réessayez, ou écrivez-nous sur WhatsApp." },
  }[lang];
  $$("form[data-form]").forEach((form) => {
    form.noValidate = true;
    const kind = form.dataset.form;
    const status = $(".status", form), button = $("button[type=submit]", form);
    const utm = new URLSearchParams(location.search);
    const source = ["utm_source", "utm_medium", "utm_campaign"].map((k) => utm.get(k)).filter(Boolean).join(" / ");
    if (source && form.elements.source) form.elements.source.value = source.slice(0, 120);
    let started = false;
    form.addEventListener("input", (e) => {
      if (!started) { started = true; track(kind + "_start"); }
      if (e.target.getAttribute("aria-invalid")) check(e.target);
    });
    const message = (el) => {
      const v = el.type === "checkbox" ? el.checked : el.value.trim();
      if (el.required && !v) return el.type === "checkbox" ? T.consent : T.required;
      if (el.type === "email" && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) return T.email;
      if (el.type === "tel" && v && (v.replace(/\D/g, "").length < 7 || v.length > 24)) return T.phone;
      return "";
    };
    const check = (el) => {
      const text = message(el), host = el.closest(".field, .consent-wrap");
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
    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (form.elements._gotcha?.value) return;
      const bad = [...form.elements].filter((el) => el.willValidate && !check(el));
      if (bad.length) { bad[0].focus(); return; }
      const label = button.innerHTML;
      button.disabled = true;
      button.textContent = T.sending;
      status.className = "status";
      status.textContent = "";
      try {
        const res = await fetch(form.action, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
        if (!res.ok) throw new Error(String(res.status));
        track(kind + "_submit");
        const done = $("#" + form.dataset.done);
        form.hidden = true;
        done.hidden = false;
        done.focus();
        done.scrollIntoView({ block: "center" });
      } catch (err) {
        status.className = "status bad";
        status.textContent = T.fail;
        button.disabled = false;
        button.innerHTML = label;
      }
    });
  });
})();
