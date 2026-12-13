/* Campagne Admissions 2027 : provenance, consentement et mesure, candidature par étapes, confirmation.
   Aucune bibliothèque. Aucun outil tiers n'est chargé sans identifiant configuré ET accord du visiteur. */
(() => {
  "use strict";
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const calm = matchMedia("(prefers-reduced-motion: reduce)");
  const fr = document.documentElement.lang === "fr";
  const t = (en, other) => (fr ? other : en);
  const query = new URLSearchParams(location.search);
  const store = {
    get(key, session) { try { return JSON.parse((session ? sessionStorage : localStorage).getItem(key)); } catch { return null; } },
    set(key, value, session) { try { (session ? sessionStorage : localStorage).setItem(key, JSON.stringify(value)); return true; } catch { return false; } },
    del(key, session) { try { (session ? sessionStorage : localStorage).removeItem(key); } catch { /* stockage refusé */ } },
  };

  /* ------------------------------------------------ provenance de l'annonce */
  const UTM = ["utm_source", "utm_medium", "utm_campaign", "utm_content", "utm_term"];
  const arrived = Object.fromEntries([...UTM, "fbclid"].map((k) => [k, query.get(k)]).filter(([, v]) => v));
  if (Object.keys(arrived).length) store.set("ab-origin", arrived, true);
  const origin = Object.keys(arrived).length ? arrived : store.get("ab-origin", true) || {};
  /* Les liens internes de la campagne gardent la provenance, même si le stockage est bloqué. */
  $$('a[href*="/admissions-2027"]').forEach((a) => {
    const link = new URL(a.getAttribute("href"), location.origin);
    Object.entries(origin).forEach(([k, v]) => { if (!link.searchParams.has(k)) link.searchParams.set(k, v); });
    if (a.hasAttribute("data-keep-query")) query.forEach((v, k) => { if (!link.searchParams.has(k)) link.searchParams.set(k, v); });
    a.setAttribute("href", link.pathname + link.search + link.hash);
  });

  /* ------------------------------------------------ consentement et mesure */
  const cfg = window.AB_MEASURE || {};
  const local = /^(localhost|127\.0\.0\.1|\[::1\])$/.test(location.hostname);
  const measured = Boolean(cfg.pixel || cfg.ga4);
  let consent = store.get("ab-consent"); // "yes" | "no" | null
  let loaded = false;

  const load = () => {
    if (loaded || !measured || consent !== "yes") return;
    loaded = true;
    const script = (src) => { const s = document.createElement("script"); s.async = true; s.src = src; document.head.append(s); };
    if (cfg.pixel) {
      if (!window.fbq) {
        const f = (...a) => { f.callMethod ? f.callMethod(...a) : f.queue.push(a); };
        f.queue = []; f.push = f; f.loaded = true; f.version = "2.0";
        window.fbq = window._fbq = f;
        if (!local) script("https://connect.facebook.net/en_US/fbevents.js");
      }
      // Pas de collecte automatique : ni textes de boutons ni champs du formulaire.
      window.fbq("set", "autoConfig", false, cfg.pixel);
      window.fbq("init", cfg.pixel);
      window.fbq("track", "PageView");
    }
    if (cfg.ga4) {
      window.dataLayer = window.dataLayer || [];
      window.gtag = window.gtag || function gtag() { window.dataLayer.push(arguments); };
      window.gtag("js", new Date());
      window.gtag("config", cfg.ga4, { allow_google_signals: false, allow_ad_personalization_signals: false });
      if (!local) script(`https://www.googletagmanager.com/gtag/js?id=${encodeURIComponent(cfg.ga4)}`);
    }
  };

  /* Événements du parcours. Jamais d'information personnelle : le programme, la valeur, rien d'autre. */
  const log = (window.AB_EVENTS = []);
  const send = (name, data = {}, eventID) => {
    // Choisi sur la page puis confirmé dans la candidature : un seul « programme choisi ».
    if (name === "program_selected") {
      if (store.get("ab-picked", true) === data.program) return;
      store.set("ab-picked", data.program, true);
    }
    log.push({ name, data, eventID: eventID || null, sent: loaded });
    if (!loaded) return;
    const meta = {
      view_program: [["track", "ViewContent", { content_name: data.program, content_category: "program" }]],
      program_selected: [["trackCustom", "ProgramSelected", { program: data.program }]],
      landing_view: [["trackCustom", "LandingPageView", { program: data.program }]],
      application_started: [["trackCustom", "ApplicationStarted", { program: data.program }]],
      lead: [["track", "Lead", { content_name: data.program }]],
      application_completed: [["track", "SubmitApplication", { content_name: data.program }], ["trackCustom", "ApplicationCompleted", { program: data.program }]],
      checkout_started: [["track", "InitiateCheckout", { value: 20, currency: "USD", content_name: data.program }]],
      application_fee_paid: [["track", "Purchase", { value: data.value, currency: data.currency, content_name: data.program, content_category: "application_fee" }],
        ["trackCustom", "ApplicationFeePaid", { program: data.program, value: data.value, currency: data.currency }]],
      contact: [["track", "Contact", {}]],
      call_click: [["trackCustom", "CallClick", {}]], // le rendez-vous lui-même se compte dans l'outil de réservation
      video_start: [["trackCustom", "VideoStart", { video: data.video }]],
      video_progress: [["trackCustom", "VideoProgress", { video: data.video, percent: data.percent }]],
      video_complete: [["trackCustom", "VideoComplete", { video: data.video }]],
      apply_after_video: [["trackCustom", "ApplyAfterVideo", { program: data.program, percent: data.percent }]],
    }[name] || [];
    if (window.fbq && cfg.pixel) {
      meta.forEach(([how, event, params], i) => window.fbq(how, event, params, eventID ? { eventID: i ? `fee-${eventID}` : eventID } : {}));
    }
    if (window.gtag && cfg.ga4) {
      const ga = { application_fee_paid: "purchase", checkout_started: "begin_checkout", view_program: "view_item", program_selected: "select_item", lead: "generate_lead" }[name] || name;
      const extra = name === "application_fee_paid"
        ? { transaction_id: data.ref, value: data.value, currency: data.currency, items: [{ item_id: data.program, item_name: "application_fee" }] }
        : name.startsWith("video_") ? Object.fromEntries(Object.entries({ video_title: data.video, video_percent: data.percent }).filter(([, v]) => v !== undefined))
        : name === "apply_after_video" ? { program: data.program, video_percent: data.percent }
        : { program: data.program };
      window.gtag("event", ga, extra);
    }
  };

  const banner = () => {
    if (!measured || $(".lp-consent")) return;
    const box = document.createElement("div");
    box.className = "lp-consent";
    box.setAttribute("role", "dialog");
    box.setAttribute("aria-label", t("Measurement choices", "Choix de mesure"));
    const who = [cfg.pixel && "Meta", cfg.ga4 && "Google"].filter(Boolean); // ne nommer que les outils réglés
    box.innerHTML = `<p>${t(`Allow ${who.join(" and ")} cookies to measure our ads? The page works either way.`,
      `Autoriser les cookies ${who.join(" et ")} pour mesurer nos annonces ? La page fonctionne aussi sans.`)}
      <a href="${cfg.policy}">${t("Cookie policy", "Cookies")}</a></p>
      <div><button type="button" class="btn" data-no>${t("Refuse", "Refuser")}</button><button type="button" class="btn" data-yes>${t("Accept", "Accepter")}</button></div>`;
    const choose = (value) => {
      const was = consent;
      consent = value;
      store.set("ab-consent", value);
      box.remove();
      document.dispatchEvent(new Event("ab:consent"));
      if (value === "yes" && was !== "yes") { load(); pageEvents(); }
      // Retrait de l'accord après chargement : on recharge sans les outils.
      if (value === "no" && loaded) location.reload();
    };
    $("[data-yes]", box).addEventListener("click", () => choose("yes"));
    $("[data-no]", box).addEventListener("click", () => choose("no"));
    document.body.append(box);
    document.dispatchEvent(new Event("ab:consent"));
  };
  if (measured) {
    $$("[data-measure]").forEach((el) => { el.hidden = false; });
    $$("[data-consent-open]").forEach((b) => b.addEventListener("click", banner));
    if (consent === null) banner();
  }

  const landing = $("[data-landing]");
  const pageEvents = () => {
    if (!landing) return;
    const program = landing.dataset.landing;
    send("landing_view", { program });
    if (program !== "all") send("view_program", { program });
  };
  load();
  pageEvents();

  /* Les événements déposés par ab.js sont relayés vers la mesure. */
  const relay = (e) => {
    if (e.event === "apply_start") send("application_started", { program: chosen() });
    if (e.event === "apply_submit") { send("application_completed", { program: e.program }); send("checkout_started", { program: e.program }); }
    if (e.event === "whatsapp_click") send("contact");
    // Mode « intérêt » : les coordonnées sont bien arrivées. Une fois par programme et par visite.
    if (e.event === "interest_submit" && store.get("ab-lead", true) !== chosen()) {
      store.set("ab-lead", chosen(), true);
      send("lead", { program: chosen() });
    }
  };
  const chosen = () => $("input[name=program]:checked")?.value || query.get("program") || "";
  window.dataLayer = window.dataLayer || [];
  const push = window.dataLayer.push.bind(window.dataLayer);
  window.dataLayer.push = (...items) => { items.forEach((item) => item && item.event && relay(item)); return push(...items); };

  /* ------------------------------------------------ page d'arrivée */
  const top = $(".lp-top");
  if (top && landing) {
    const solid = () => top.classList.toggle("solid", scrollY > 24);
    addEventListener("scroll", solid, { passive: true });
    solid();
  }

  /* La barre mobile n'apparaît que lorsqu'aucun bouton principal n'est à l'écran. */
  const dock = $(".lp-dock");
  if (dock) {
    const busy = new Set();
    const refresh = () => dock.classList.toggle("waiting", busy.size > 0 || Boolean($(".lp-consent")));
    const watch = new IntersectionObserver((entries) => {
      entries.forEach((e) => busy[e.isIntersecting ? "add" : "delete"](e.target));
      refresh();
    });
    $$(".lp-main, .film-cta .btn, .lp-now .btn, .lp-how .actions .btn, .lp-notify .formbox, .lp-final .actions").forEach((el) => watch.observe(el));
    document.addEventListener("ab:consent", () => setTimeout(refresh));
    refresh();
  }

  /* ------------------------------------------------ vidéo de la campagne
     Jamais de lecture automatique : la vidéo (et son son) ne part qu'au clic. Mesure seulement avec l'accord,
     comme le reste : lecture, paliers 10/25/50/75/90 % (la courbe des abandons), fin, candidature après la vidéo. */
  const watched = { started: false, done: false, max: 0, marks: new Set() };
  const film = $("[data-film]");
  if (film) {
    const video = $("video", film), name = film.dataset.film;
    // Lecture et chapitres : ab.js. Ici, seulement la mesure (avec l'accord).
    video.addEventListener("play", () => {
      if (!watched.started) { watched.started = true; send("video_start", { video: name }); }
    });
    video.addEventListener("timeupdate", () => {
      if (!video.duration) return;
      const p = Math.min(100, Math.floor((video.currentTime / video.duration) * 100));
      watched.max = Math.max(watched.max, p);
      [10, 25, 50, 75, 90].forEach((m) => { if (p >= m && !watched.marks.has(m)) { watched.marks.add(m); send("video_progress", { video: name, percent: m }); } });
    });
    video.addEventListener("ended", () => {
      watched.max = 100;
      if (!watched.done) { watched.done = true; send("video_complete", { video: name }); }
    });
  }

  if (landing) {
    /* Programme regardé : une fois par programme. */
    const seen = new Set(landing.dataset.landing === "all" ? [] : [landing.dataset.landing]);
    const view = (program) => { if (!seen.has(program)) { seen.add(program); send("view_program", { program }); } };
    const cards = new IntersectionObserver((entries) => {
      entries.forEach((e) => { if (e.isIntersecting) view(e.target.dataset.program); });
    }, { threshold: 0.6 });
    $$(".lp-program-body").forEach((body) => { body.dataset.program = body.closest("[data-program]").dataset.program; cards.observe(body); });
    document.addEventListener("click", (e) => {
      const cta = e.target.closest("[data-cta]");
      if (!cta) return;
      const program = cta.dataset.pick || new URL(cta.href, location.origin).searchParams.get("program");
      (window.dataLayer = window.dataLayer || []).push({ event: "cta_click", place: cta.dataset.cta, program: program || "" });
      if (program) send("program_selected", { program });
      if (watched.started && /\/apply\b/.test(cta.getAttribute("href") || "")) send("apply_after_video", { program: program || "", percent: watched.max });
    });
  }

  /* ------------------------------------------------ mode « intérêt » : être informé de l'ouverture
     Contrôle et envoi : ab.js. Ici, la provenance et le programme choisi sur la page. */
  const notify = $(".lp-notify-form");
  if (notify) {
    notify.elements.source.value = [origin.utm_source, origin.utm_medium, origin.utm_campaign, origin.utm_content].filter(Boolean).join(" / ").slice(0, 120);
    const pick = (code) => {
      const radio = $$("input[name=program]", notify).find((el) => el.value === code);
      if (radio && !radio.checked) { radio.checked = true; radio.dispatchEvent(new Event("input", { bubbles: true })); }
    };
    if (query.get("program")) pick(query.get("program"));
    document.addEventListener("click", (e) => { const link = e.target.closest("[data-pick]"); if (link) pick(link.dataset.pick); });
  }

  /* Appel de 15 minutes : la provenance suit le lien (jamais d'information personnelle). */
  $$("[data-booking]").forEach((a) => {
    const link = new URL(a.href);
    UTM.forEach((k) => { if (origin[k] && !link.searchParams.has(k)) link.searchParams.set(k, origin[k]); });
    a.href = link.href;
    a.addEventListener("click", () => send("call_click"));
  });

  /* La route du parcours se remplit au défilement. */
  const road = $("[data-road]");
  if (road) {
    const steps = $$("li", road);
    const wide = matchMedia("(min-width: 1000px)");
    let queued = false;
    const draw = () => {
      queued = false;
      const box = road.getBoundingClientRect();
      const p = Math.max(0, Math.min(1, wide.matches
        ? (innerHeight * 0.92 - box.top) / (innerHeight * 0.55)
        : (innerHeight * 0.7 - box.top) / box.height));
      road.style.setProperty("--p", p.toFixed(3));
      steps.forEach((li, i) => li.classList.toggle("reached", wide.matches ? p > i / steps.length : li.getBoundingClientRect().top < innerHeight * 0.7));
    };
    if (calm.matches) steps.forEach((li) => li.classList.add("reached"));
    else {
      addEventListener("scroll", () => { if (!queued) { queued = true; requestAnimationFrame(draw); } }, { passive: true });
      addEventListener("resize", draw);
      draw();
    }
  }

  /* Onglets Master / PhD */
  const tabs = $$('[role="tab"]');
  const select = (tab, focus) => {
    tabs.forEach((other) => {
      const on = other === tab;
      other.setAttribute("aria-selected", String(on));
      other.tabIndex = on ? 0 : -1;
      document.getElementById(other.getAttribute("aria-controls")).hidden = !on;
    });
    if (focus) tab.focus();
  };
  if (tabs.length) {
    tabs.forEach((tab, i) => {
      tab.addEventListener("click", () => select(tab));
      tab.addEventListener("keydown", (e) => {
        const step = { ArrowRight: 1, ArrowLeft: -1 }[e.key];
        if (step) { e.preventDefault(); select(tabs[(i + step + tabs.length) % tabs.length], true); }
      });
    });
    select(tabs.find((x) => x.getAttribute("aria-selected") === "true") || tabs[0]);
  }

  /* Test d'éligibilité indicatif : tout reste sur l'appareil, et seul le comité décide. */
  const check = $("[data-check]");
  if (check) {
    const interest = check.dataset.check === "interest";
    const out = $("[data-result]", check);
    const value = (name) => check.elements[name].value;
    const goal = (program, label, cls = "dark") => `<a class="btn small ${cls}" data-cta="check" ${interest ? `data-pick="${program}" href="#notify"`
      : `href="${(fr ? "/fr" : "") + "/admissions-2027/apply?program=" + program}"`}>${label}</a>`;
    const ask = `<a class="btn small dark" href="https://wa.me/13022937499?text=${encodeURIComponent(t("Hello, I have a question about my eligibility.", "Bonjour, j’ai une question sur mon éligibilité."))}" rel="noopener">${t("Write to us", "Nous écrire")}</a>`;
    const render = () => {
      const program = value("c_program"), degree = value("c_degree"), docs = value("c_docs"), research = value("c_research");
      $$("[data-only]", check).forEach((box) => { box.hidden = box.dataset.only !== program; });
      if (program) { const tab = $("#tab-" + program); if (tab) select(tab); }
      if (!program || !degree || !docs || (program === "phd" && !research)) { out.textContent = ""; out.className = "lp-result"; return; }
      const points = [];
      if (degree === "other") {
        points.push(program === "phd"
          ? t("The PhD normally asks for a master’s in a health field, an MD or a PharmD.", "Le PhD demande en principe un master en santé, un MD ou un PharmD.")
          : t("The Master’s asks for a previous degree certificate.", "Le Master demande un diplôme antérieur."));
      } else if (program === "phd" && !["master-health", "md"].includes(degree)) {
        points.push(t("The PhD normally asks for a master’s in a health field, an MD or a PharmD. Exceptional applicants may be accepted provisionally.",
          "Le PhD demande en principe un master en santé, un MD ou un PharmD. Des profils exceptionnels peuvent être admis à titre provisoire."));
      }
      if (docs === "no") points.push(t("Your transcripts are required to apply. Ask the institution where you studied.", "Vos relevés de notes sont nécessaires pour candidater. Demandez-les à votre établissement."));
      if (program === "phd" && research === "no") points.push(t("The PhD asks for a research project.", "Le PhD demande un projet de recherche."));
      const warn = points.length > 0;
      const title = !warn ? t("Your profile seems to match.", "Votre profil semble correspondre.")
        : points.length > 1 ? t("A few points need checking.", "Quelques points restent à vérifier.") : t("One point needs checking.", "Un point reste à vérifier.");
      const before = interest ? t("Write to us before you apply.", "Écrivez-nous avant de candidater.") : t("Write to us before you pay.", "Écrivez-nous avant de payer.");
      const later = docs === "soon" ? " " + t("Keep your transcripts ready for your application.", "Gardez vos relevés prêts pour votre candidature.") : "";
      const text = warn ? (points.length > 1 ? `</p><ul>${points.map((x) => `<li>${x}</li>`).join("")}</ul><p>${before}` : `${points[0]} ${before}`) : t("Only the Admissions Committee can confirm it.", "Seul le comité d’admission peut le confirmer.") + later;
      const main = interest ? t("Get notified", "Être informé de l’ouverture") : t("Start my application", "Commencer ma candidature");
      const actions = !warn ? goal(program, main) : ask + (interest ? goal(program, main, "ghost")
        : program === "phd" && degree !== "other" ? goal("mgph", t("Apply to the Master’s", "Candidater au Master"), "ghost") : "");
      out.className = "lp-result" + (warn ? " warn" : "");
      out.innerHTML = `<strong>${title}</strong>${`<p>${text}</p>`.replace("<p></p>", "")}<div class="lp-seg">${actions}</div>`;
    };
    check.addEventListener("change", render);
    check.addEventListener("submit", (e) => e.preventDefault());
    render();
  }

  /* ------------------------------------------------ candidature par étapes */
  const form = $("[data-funnel] form.lp-form");
  if (form) {
    const steps = $$("[data-step]", form), marks = $$("[data-progress] li");
    const back = $("[data-back]", form), next = $("[data-next]", form), submit = $("button[type=submit]", form);
    /* Message d'erreur près du bouton : on le montre au-dessus de la barre fixe du téléphone. */
    $$(".status", form).forEach((box) => new MutationObserver(() => {
      if (box.textContent.trim() && box.classList.contains("bad")) box.scrollIntoView({ block: "center", behavior: matchMedia("(prefers-reduced-motion: reduce)").matches ? "auto" : "smooth" });
    }).observe(box, { childList: true, characterData: true, subtree: true, attributes: true, attributeFilter: ["class"] }));
    const DRAFT = "ab-draft", PENDING = "ab-pending";
    const SAVED = ["program", "full_name", "email", "phone", "country", "follow_up", "highest_degree", "profession", "english_level", "motivation", "research_summary", "marketing_consent"];
    const LABELS = [t("Program", "Programme"), t("You", "Vous"), t("Background", "Parcours"), t("Documents", "Pièces"), t("Review", "Vérification")];
    /* closed : paiement en ligne pas encore réglé, on ne demande ni pièces ni paiement. */
    let current = 1, closed = false;

    const randomId = () => Array.from(crypto.getRandomValues(new Uint8Array(16)), (b) => b.toString(16).padStart(2, "0")).join("");
    const draft = store.get(DRAFT);
    const fresh = draft && Date.now() - draft.at < 14 * 864e5 ? draft : null;
    if (draft && !fresh) store.del(DRAFT); // périmé : on ne le garde pas sur l'appareil
    form.elements.submission_id.value = fresh?.id || randomId();
    form.elements.source.value = [origin.utm_source, origin.utm_medium, origin.utm_campaign, origin.utm_content].filter(Boolean).join(" / ").slice(0, 120);

    const values = () => Object.fromEntries(SAVED.map((name) => {
      const el = form.elements[name];
      if (!el) return [name, ""];
      return [name, el.type === "checkbox" ? el.checked : el.value];
    }));
    const saved = $("[data-saved]", form), erase = $("[data-erase]", form);
    let touched = Boolean(fresh);
    const save = () => {
      if (!touched) return;
      const ok = store.set(DRAFT, { at: Date.now(), id: form.elements.submission_id.value, step: current, values: values() });
      saved.textContent = !ok ? "" : closed ? t("Answers saved on this device.", "Réponses enregistrées sur cet appareil.")
        : t("Answers saved on this device. Files are not saved.", "Réponses enregistrées sur cet appareil. Les fichiers ne le sont pas.");
      erase.hidden = !ok;
    };
    if (fresh) {
      Object.entries(fresh.values).forEach(([name, v]) => {
        const el = form.elements[name];
        if (!el || v === "" || v === undefined) return;
        if (el.type === "checkbox") el.checked = Boolean(v); else el.value = v;
      });
    }
    const wanted = query.get("program");
    if (wanted && ["english", "mgph", "phd"].includes(wanted)) form.elements.program.value = wanted;
    erase.addEventListener("click", () => {
      store.del(DRAFT); store.del(PENDING);
      location.href = location.pathname;
    });

    const program = () => form.elements.program.value;
    const programName = (code) => ({ english: "English Preparation", mgph: "Master of Global Public Health", phd: "PhD in Health Sciences" }[code] || "");
    const aside = $("[data-aside-program]");
    const phdHint = $("[data-phd-hint]", form);
    const syncProgram = () => {
      if (aside) aside.textContent = programName(program()) || t("Choose a program", "Choisissez un programme");
      const degree = form.elements.highest_degree.value;
      phdHint.hidden = !(program() === "phd" && degree && ["Bachelor's degree", "Other"].includes(degree));
      // Le champ propre au PhD suit le programme restauré du brouillon (ab.js ne le voit qu'au clic).
      $$("[data-for]", form).forEach((box) => {
        const on = box.dataset.for === program();
        box.classList.toggle("shown", on);
        $$("textarea", box).forEach((el) => { el.required = on; });
      });
    };

    /* Un champ est-il juste ? Mêmes règles que ab.js, appliquées à l'étape en cours. */
    const files = {};
    const problem = (el) => {
      if (el.type === "radio") return el.required && !form.elements[el.name].value;
      if (el.type === "checkbox") return el.required && !el.checked;
      if (el.type === "file") return el.required && !el.files.length;
      const v = el.value.trim();
      if (el.required && !v) return true;
      if (el.type === "email" && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) return true;
      if (el.type === "tel" && v && (v.replace(/\D/g, "").length < 7 || v.length > 24)) return true;
      if (el.tagName === "TEXTAREA" && el.required && v.length < 20) return true;
      return false;
    };
    const message = (el) => {
      if (el.type === "radio") return t("Choose the program you are applying to.", "Choisissez le programme auquel vous candidatez.");
      if (el.type === "file") return t("Add this document.", "Ajoutez ce document.");
      if (el.type === "email" && el.value.trim()) return t("Enter a valid email address, like name@example.com.", "Saisissez une adresse e-mail valide, comme nom@exemple.com.");
      if (el.type === "tel" && el.value.trim()) return t("Enter your number with the country code, like +221 77 123 45 67.", "Saisissez votre numéro avec l’indicatif, comme +221 77 123 45 67.");
      if (el.tagName === "TEXTAREA" && el.value.trim()) return t("Write at least one short sentence (20 characters).", "Écrivez au moins une courte phrase (20 caractères).");
      return t("This field is required.", "Ce champ est obligatoire.");
    };
    const note = (el, text) => {
      if (el.type === "radio") el = $("#program-field", form);
      const host = el.closest(".field, .consent-wrap");
      let box = $(".error", host);
      if (!text) { box?.remove(); el.removeAttribute("aria-invalid"); return; }
      if (!box) { box = document.createElement("span"); box.className = "error"; box.id = (el.id || "program") + "-error"; host.append(box); }
      box.textContent = text;
      el.setAttribute("aria-invalid", "true");
      el.setAttribute("aria-describedby", box.id);
    };
    const stepOk = (n) => {
      const bad = $$("input, select, textarea", steps[n - 1]).filter((el) => el.willValidate && !(el.type === "radio" && el !== form.elements.program[0]));
      let first = null;
      bad.forEach((el) => {
        const wrong = problem(el);
        // Les fichiers refusés par ab.js (type, taille) gardent leur propre message.
        if (el.type === "file" && el.getAttribute("aria-invalid") === "true") { first = first || el; return; }
        note(el, wrong ? message(el) : "");
        if (wrong) first = first || el;
      });
      if (n === 4 && !first && total() > 4 * 1048576) first = $("input[type=file]", steps[3]);
      if (first) { first.focus(); first.closest(".field, .consent-wrap")?.scrollIntoView({ block: "center", behavior: calm.matches ? "auto" : "smooth" }); }
      return !first;
    };

    /* Poids total des pièces (les photos sont réduites par ab.js avant l'envoi). */
    const meter = $("[data-meter]", form);
    const total = () => Object.values(files).reduce((n, f) => n + f, 0);
    const mb = (n) => (n / 1048576).toFixed(1).replace(".", fr ? "," : ".");
    const showMeter = () => {
      const sum = total();
      $("i", meter).style.transform = `scaleX(${Math.min(1, sum / (4 * 1048576))})`;
      meter.classList.toggle("over", sum > 4 * 1048576);
      $("p", meter).textContent = sum > 4 * 1048576
        ? t(`${mb(sum)} MB: over the 4 MB limit. Use lighter files or photos.`, `${mb(sum)} Mo : au-dessus des 4 Mo. Allégez les fichiers ou utilisez des photos.`)
        : t(`${mb(sum)} MB of 4 MB used.`, `${mb(sum)} Mo utilisés sur 4 Mo.`);
    };
    $$("input[type=file]", form).forEach((input) => {
      const picked = () => {
        // ab.js écrit « nom · taille » sous le champ une fois la photo réduite.
        const label = $(".picked", input.closest(".field"))?.textContent || "";
        const m = label.match(/· ([\d.]+) (KB|MB)$/);
        if (m) files[input.name] = Number(m[1]) * (m[2] === "MB" ? 1048576 : 1024); else delete files[input.name];
        showMeter();
      };
      new MutationObserver(picked).observe(input.closest(".field"), { childList: true, subtree: true, characterData: true });
    });

    /* Relecture */
    const review = $("[data-review]", form);
    const text = (name) => {
      const el = form.elements[name];
      if (el.tagName === "SELECT") return el.options[el.selectedIndex]?.text || "";
      return el.value;
    };
    const fillReview = () => {
      const rows = [
        [t("Program", "Programme"), programName(program()), 1],
        [t("Name", "Nom"), text("full_name"), 2],
        [t("E-mail", "E-mail"), text("email"), 2],
        ["WhatsApp", text("phone"), 2],
        [t("Country", "Pays"), text("country"), 2],
        [t("Degree", "Diplôme"), text("highest_degree"), 3],
        [t("Profession", "Profession"), text("profession"), 3],
        [t("English", "Anglais"), text("english_level"), 3],
        [t("Documents", "Pièces"), $$("input[type=file]", form).map((i) => i.files[0]?.name).filter(Boolean).join(", "), 4],
      ];
      review.textContent = "";
      rows.filter((row) => !(closed && row[2] === 4)).forEach(([k, v, step]) => {
        const div = document.createElement("div"), dt = document.createElement("dt"), dd = document.createElement("dd"), edit = document.createElement("button");
        dt.textContent = k;
        dd.textContent = v || "—";
        edit.type = "button"; edit.className = "linkish"; edit.textContent = t("Edit", "Modifier");
        edit.setAttribute("aria-label", `${t("Edit", "Modifier")} : ${k}`);
        edit.addEventListener("click", () => go(step));
        dd.append(edit);
        div.append(dt, dd);
        review.append(div);
      });
    };

    /* Prospect : seulement si la case « me recontacter » est cochée, et une seule fois. */
    let leadSent = "";
    const lead = () => {
      if (closed || !form.elements.follow_up.checked) return;
      const key = form.elements.email.value.trim().toLowerCase() + "|" + program();
      if (key === leadSent) return;
      leadSent = key;
      const body = new FormData();
      ["full_name", "email", "phone", "country", "program", "language", "source", "_gotcha"].forEach((n) => body.set(n, form.elements[n]?.value || ""));
      body.set("follow_up", "on");
      fetch("/api/lead", { method: "POST", body, headers: { Accept: "application/json" } })
        .then((r) => { if (r.ok) send("lead", { program: program() }); })
        .catch(() => { leadSent = ""; });
    };

    const go = (n, quiet) => {
      current = Math.max(1, Math.min(5, n));
      if (closed && current === 4) current = 5;
      steps.forEach((s, i) => s.classList.toggle("on", i === current - 1));
      marks.forEach((m, i) => { m.classList.toggle("now", i === current - 1); m.classList.toggle("past", i < current - 1); });
      const rank = closed && current === 5 ? 4 : current, last = closed ? 4 : 6;
      $("[data-step-count]").textContent = t(`Step ${rank} of ${last} · ${LABELS[current - 1]}`, `Étape ${rank} sur ${last} · ${LABELS[current - 1]}`);
      back.hidden = current === 1;
      next.hidden = current === 5;
      submit.hidden = current !== 5;
      if (current === 5) { fillReview(); setConsent(); }
      syncProgram();
      save();
      if (!quiet) {
        const title = $("h2", steps[current - 1]);
        title.focus({ preventScroll: true });
        const y = form.closest("[data-formbox]").getBoundingClientRect().top + scrollY - 80;
        if (scrollY > y) window.scrollTo({ top: y, behavior: calm.matches ? "auto" : "smooth" });
        (window.dataLayer = window.dataLayer || []).push({ event: "apply_step", step: current });
      }
    };
    /* Le bouton « retour » du téléphone revient à l'étape précédente au lieu de quitter la candidature. */
    const advance = () => {
      if (!stepOk(current)) return;
      if (current === 1) send("program_selected", { program: program() });
      if (current === 2) lead();
      const to = closed && current === 3 ? 5 : current + 1;
      history.pushState({ step: to }, "");
      go(to);
    };
    next.addEventListener("click", advance);
    back.addEventListener("click", () => history.back());
    addEventListener("popstate", (e) => go(e.state?.step || 1));
    form.addEventListener("keydown", (e) => {
      if (e.key === "Enter" && current < 5 && e.target.tagName !== "TEXTAREA" && e.target.type !== "file") { e.preventDefault(); advance(); }
    });
    form.addEventListener("ab:invalid", (e) => {
      const step = e.detail.closest("[data-step]");
      if (step) go(Number(step.dataset.step), true);
    });
    form.addEventListener("input", () => { touched = true; syncProgram(); save(); });
    form.addEventListener("change", (e) => { touched = true; syncProgram(); save(); if (e.target.name === "program") note(e.target, ""); });

    /* Mesure : l'accord et les identifiants publicitaires accompagnent le paiement pour la confirmation côté serveur. */
    const setConsent = () => {
      const yes = measured && consent === "yes" && Boolean(cfg.pixel);
      const cookie = (name) => document.cookie.split("; ").find((c) => c.startsWith(name + "="))?.split("=")[1] || "";
      form.elements.consent_ads.value = yes ? "1" : "";
      form.elements.fbp.value = yes ? cookie("_fbp") : "";
      form.elements.fbc.value = yes ? cookie("_fbc") || (origin.fbclid ? `fb.1.${Date.now()}.${origin.fbclid}` : "") : "";
    };

    /* Paiement commencé : on garde la page de paiement 23 heures, pour y revenir sans tout renvoyer. */
    form.addEventListener("ab:checkout", (e) => {
      store.set(PENDING, { at: Date.now(), url: e.detail.url, ref: e.detail.ref, session: e.detail.session || "", program: program() });
    });
    const pending = store.get(PENDING);
    const panel = $("[data-pending]");
    const usable = pending && Date.now() - pending.at < 23 * 36e5 && /^https?:\/\//.test(pending.url) && (!wanted || wanted === pending.program);
    if (usable) {
      $("[data-pending-ref]", panel).textContent = pending.ref;
      $("[data-pending-pay]", panel).href = pending.url;
      panel.hidden = false;
      $("[data-formbox]").hidden = true;
      $("[data-pending-pay]", panel).addEventListener("click", () => send("checkout_started", { program: pending.program }));
      $("[data-pending-restart]", panel).addEventListener("click", () => {
        store.del(PENDING);
        panel.hidden = true;
        $("[data-formbox]").hidden = false;
        go(current, true);
      });
      /* Stripe a le dernier mot : déjà payé, on va à la confirmation ; page expirée, on prend son lien de reprise. */
      if (/^cs_[\w-]+$/.test(pending.session || "")) {
        fetch(`/api/status?session_id=${encodeURIComponent(pending.session)}`, { headers: { Accept: "application/json" } })
          .then((r) => (r.ok ? r.json() : null))
          .then((s) => {
            if (!s) return;
            const done = location.pathname.replace(/\/apply\/?$/, "/confirmation") + `?session_id=${encodeURIComponent(pending.session)}`;
            if (s.paid || s.processing) { location.replace(done); return; }
            if (s.expired) {
              const pay = $("[data-pending-pay]", panel);
              if (s.recovery) { pay.href = s.recovery; store.set(PENDING, { ...pending, url: s.recovery }); }
              else { pay.hidden = true; $("[data-pending-gone]", panel).hidden = false; }
            }
          })
          .catch(() => { /* hors ligne : le lien reste celui de départ */ });
      }
    }

    history.replaceState({ step: 1 }, "");
    // Brouillon : on reprend où l'on était (les fichiers sont à rejoindre à l'étape 4).
    const startAt = fresh && !query.get("payment") ? Math.min(fresh.step || 1, 3) : 1;
    go(startAt, true);
    for (let i = 2; i <= startAt; i += 1) history.pushState({ step: i }, "");
    save();
    // Paiement en attente : la barre montre que seule la dernière étape reste.
    if (usable) {
      marks.forEach((m, i) => { m.classList.toggle("now", i === 5); m.classList.toggle("past", i < 5); });
      $("[data-step-count]").textContent = t("Step 6 of 6 · Payment", "Étape 6 sur 6 · Paiement");
    }
    showMeter();
    $("p", meter).textContent = t("All files together: 4 MB at most.", "Tous les fichiers ensemble : 4 Mo au maximum.");

    /* Le service de candidature dit lui-même s'il est réglé : 503 = pas encore, 405 = prêt. */
    fetch(form.getAttribute("action"), { headers: { Accept: "application/json" }, cache: "no-store" })
      .then((r) => {
        r.arrayBuffer().catch(() => {}); // réponse lue, sinon la requête reste ouverte
        if (r.status !== 503) return;
        closed = true;
        form.dataset.closed = "1";
        $("[data-funnel]").classList.add("closed");
        $$("input[type=file]", form).forEach((el) => { el.disabled = true; });
        marks[3].hidden = marks[5].hidden = true;
        if (!usable) go(current, true);
      })
      .catch(() => { /* hors ligne : le tunnel complet reste affiché, l'envoi dira ce qui manque */ });
  }

  /* ------------------------------------------------ confirmation : le serveur vérifie auprès de Stripe */
  const done = $("[data-confirmation]");
  if (done) {
    const show = (state) => {
      done.dataset.state = state;
      $$("[data-when]", done).forEach((el) => { el.hidden = el.dataset.when !== state; });
    };
    const id = query.get("session_id") || "";
    let tries = 0;
    const verify = async () => {
      if (!/^cs_[A-Za-z0-9_-]{6,200}$/.test(id)) return show("unknown");
      show("checking");
      try {
        const res = await fetch(`/api/status?session_id=${encodeURIComponent(id)}`, { headers: { Accept: "application/json" }, cache: "no-store" });
        if (!res.ok) throw new Error(String(res.status));
        const data = await res.json();
        $$("[data-ref]", done).forEach((el) => { el.textContent = data.ref || ""; });
        if (data.paid) {
          $("[data-program]", done).textContent = data.programName;
          $("[data-amount]", done).textContent = new Intl.NumberFormat(fr ? "fr-FR" : "en-US", { style: "currency", currency: data.currency }).format(data.amount / 100);
          show("paid");
          store.del("ab-draft"); store.del("ab-pending");
          // Une seule mesure par paiement, même si la page est rouverte.
          if (!store.get("ab-paid-" + data.ref)) {
            send("application_fee_paid", { program: data.program, value: data.amount / 100, currency: data.currency, ref: data.ref }, id);
            if (loaded || !measured) store.set("ab-paid-" + data.ref, Date.now());
          }
          return undefined;
        }
        if (data.processing && tries < 5) { tries += 1; return setTimeout(verify, 2500); }
        return show("open");
      } catch {
        if (tries < 3) { tries += 1; return setTimeout(verify, 2000); }
        return show("unknown");
      }
    };
    $("[data-retry]", done).addEventListener("click", () => { tries = 0; verify(); });
    verify();
  }
})();
