/* heynovi.app (Novi 2.0): the dive into the phone, a week with Novi, panels that slide past,
   Novi as a guide, the try-it box, and the language switch. English first; 中文 is remembered. */
(() => {
  "use strict";
  const root = document.documentElement;
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const seg = (p, a, b) => clamp((p - a) / (b - a));
  const mix = (a, b, t) => a + (b - a) * t;
  const inOut = (t) => (t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2);
  const easeIn = (t) => t * t;
  const still = matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (still) root.classList.add("still");

  /* ---------- language ---------- */
  const KEY = "novi-lang";
  const TAG = { zh: "zh-Hant", en: "en" };
  // Kept in step with TITLE_* and DESC_* in tools/build_index.py.
  const META = {
    zh: { title: "Novi：你的日常 AI 秘書", description: "Novi 是 iPhone 上懂你一週的 AI 秘書。它先排好、在你忘記前提醒你，生活大小事都幫你處理。你只要說好。" },
    en: { title: "Novi: AI Planner. Your everyday AI agent.", description: "Novi is an AI agent on your iPhone that knows your week. It plans ahead, reminds you before you forget, and handles life's small stuff. You just say yes." },
  };
  const fromHash = () => (location.hash === "#zh" ? "zh" : location.hash === "#en" ? "en" : null);
  let lang = root.dataset.lang === "zh" ? "zh" : "en";
  const changed = [];
  function setLang(next, keep) {
    lang = next;
    root.dataset.lang = next;
    root.lang = TAG[next];
    document.title = META[next].title;
    const d = $('meta[name="description"]');
    if (d) d.content = META[next].description;
    $$("[data-set-lang]").forEach((b) => b.setAttribute("aria-pressed", String(b.dataset.setLang === next)));
    if (keep) { try { localStorage.setItem(KEY, next); } catch (e) { /* private window: lasts for this page */ } }
    changed.forEach((run) => run());
  }
  $$("[data-set-lang]").forEach((b) => b.addEventListener("click", () => {
    if (fromHash()) history.replaceState(null, "", location.pathname + location.search);
    setLang(b.dataset.setLang, true);
  }));
  // The old support page linked #zh and #en, so those anchors still choose the language.
  addEventListener("hashchange", () => { const want = fromHash(); if (want && want !== lang) setLang(want); });

  const nav = $("[data-nav]"), journey = $("[data-journey]"), stage = $("[data-stage]"), copy = $("[data-copy]");
  const bezel = $("[data-bezel]"), screen = $("[data-screen]"), world = $("[data-world]"), status = $(".status", screen);
  const typed = $("[data-typed]"), captions = $$("[data-captions] li"), banners = $$(".banner", stage);
  const reveals = $$(".rev[data-at]", stage), acts = $$(".act", stage);
  const clockDay = $("[data-day]"), clockTime = $("[data-time]"), clockAmpm = $("[data-ampm]");
  const chips = $$("[data-chips] .chip").map((el) => {
    const d = [parseFloat(el.style.getPropertyValue("--x")), parseFloat(el.style.getPropertyValue("--y"))];
    const m = el.dataset.m ? el.dataset.m.split(",").map(Number) : d;
    return { el, d, m, x: d[0] / 100, y: d[1] / 100, z: parseFloat(el.style.getPropertyValue("--z")) };
  });
  const guide = $("[data-guide]"), tilt = $("[data-tilt]"), poses = $$("[data-pose]", guide);
  const consoleBox = $("[data-console]");
  const more = $("[data-more]"), track = $("[data-track]"), props = $$(".panel .prop", more);
  const MESSAGE = { en: "Dentist Thursday at 3, and my Bio midterm is next Wednesday", zh: "週四下午三點看牙醫，還有下週三生物期中考" };
  const ASPECT = 390 / 844;

  /* ---------- the journey's script, in scroll progress (0 to 1) ---------- */
  const T = { rise: [0, .1], zoom: [.1, .2], type: [.21, .27], out: [.87, .96] };
  const SHOW = { sent: .275, think: .283, reply: .3, d1: .5, d3: .64, d4: .71, d5: .78 };
  const CLASSES = [["s-r1", .31], ["s-r2", .32], ["s-r3", .33], ["s-r4", .34], ["s-land", .39], ["s-day", .455], ["d1", .5], ["d2", .57], ["d3", .64], ["d4", .71], ["d5", .78]];
  const ACTS = { a1: [.355, .37], a3: [.665, .675], a4: [.735, .745], a5: [.805, .815] };
  const CAPS = [.2, .28, .355, .39, .455, .5, .57, .64, .71, .78, .87];
  const DAYS = [.5, .57, .64, .71, .78];
  const CLOCK = {
    en: [["Monday", "7:30", "AM"], ["Monday", "6:00", "PM"], ["Monday", "9:15", "PM"], ["Friday", "9:00", "PM"], ["Sunday", "8:00", "PM"]],
    zh: [["週一", "07:30", ""], ["週一", "18:00", ""], ["週一", "21:15", ""], ["週五", "21:00", ""], ["週日", "20:00", ""]],
  };
  const THEME = ["day", "morning", "day", "evening", "night", "night"];

  /* ---------- layout ---------- */
  let L = null;
  function measure() {
    const vw = innerWidth, vh = stage.clientHeight, navH = nav.offsetHeight, desk = vw >= 1100;
    const avail = vh - (desk ? navH + 28 : 0);
    const colw = Math.min(desk ? 400 : vw, avail * ASPECT), colh = colw / ASPECT;
    const heroTop = copy.offsetTop + copy.offsetHeight + (desk ? 40 : 26);
    const heroH = Math.min(680, Math.max(vh - heroTop - (desk ? 30 : 0), vh * (desk ? .62 : .52)));
    const hero = { x: (vw - heroH * ASPECT) / 2, y: heroTop, w: heroH * ASPECT, h: heroH };
    const midH = Math.min((vh - navH) * .84, 740);
    const mid = { x: (vw - midH * ASPECT) / 2, y: navH + (vh - navH - midH) / 2, w: midH * ASPECT, h: midH };
    const cover = Math.max(vw / mid.w, vh / mid.h) * 1.06;
    const fullCy = desk ? navH + (vh - navH) / 2 : vh / 2;
    L = { vw, vh, navH, desk, colw, colh, hero, mid, cover, fullCy };
    world.style.setProperty("--vw", vw + "px");
    world.style.setProperty("--vh", vh + "px");
    root.style.setProperty("--colw", colw + "px");
    root.style.setProperty("--colh", colh + "px");
    for (const c of chips) {
      const [x, y] = vw < 720 ? c.m : c.d;
      c.x = x / 100; c.y = y / 100;
      c.el.style.setProperty("--x", x); c.el.style.setProperty("--y", y);
    }
  }
  const scaleRect = (r, k) => { const cx = r.x + r.w / 2, cy = r.y + r.h / 2; return { x: cx - (r.w * k) / 2, y: cy - (r.h * k) / 2, w: r.w * k, h: r.h * k }; };
  const mixRect = (a, b, t) => ({ x: mix(a.x, b.x, t), y: mix(a.y, b.y, t), w: mix(a.w, b.w, t), h: mix(a.h, b.h, t) });

  /* ---------- one frame of the journey ---------- */
  let lastCaption = -2, lastStep = -1, mx = 0, my = 0;
  function frame(p) {
    const { vw, vh, colw, hero, mid, cover, fullCy } = L;

    /* the phone rises to the middle, the camera pushes in until the screen is the page, then pulls back out */
    let r = p <= T.rise[1] ? mixRect(hero, mid, inOut(seg(p, ...T.rise))) : { ...mid };
    let k = 1;
    if (p > T.zoom[0] && p < T.out[0]) k = Math.pow(cover, inOut(seg(p, ...T.zoom)));
    else if (p >= T.out[0]) k = Math.pow(cover, 1 - inOut(seg(p, ...T.out)));
    if (k !== 1) r = scaleRect(r, k);

    const rad = r.w * .14, b = Math.min(r.w * .03 + 2, 13);
    Object.assign(screen.style, { left: r.x + "px", top: r.y + "px", width: r.w + "px", height: r.h + "px", borderRadius: rad + "px" });
    Object.assign(bezel.style, { left: r.x - b + "px", top: r.y - b + "px", width: r.w + 2 * b + "px", height: r.h + 2 * b + "px", borderRadius: rad + b + "px" });
    screen.style.setProperty("--sw", Math.min(r.w, 420) + "px");
    bezel.style.setProperty("--bw", r.w + "px");
    status.style.opacity = 1 - seg(k, 1, 1.3);
    bezel.style.opacity = 1 - seg(k, 1.35, 2.1);

    /* the app inside grows to its real size, then the world opens around it */
    const sMid = mid.w / colw, s = Math.min(1, r.w / colw);
    const grown = sMid >= 1 ? 1 : clamp((s - sMid) / (1 - sMid));
    const cx = r.x + r.w / 2, cy = mix(r.y + r.h / 2, fullCy, k > 1 ? grown : 0);
    world.style.transform = `translate(${cx - r.x - vw / 2}px, ${cy - r.y - vh / 2}px) scale(${s})`;

    /* the small stuff around you flies past the camera */
    const d = easeIn(seg(p, 0, .13));
    for (const c of chips) {
      const push = d * 2.4 * c.z;
      const dx = (c.x * vw - vw / 2) * push + mx * c.z * 16, dy = (c.y * vh - vh / 2) * push + my * c.z * 10;
      const sc = (.72 + c.z * .28) * (1 + d * 3 * c.z);
      c.el.style.transform = `translate(-50%, -50%) translate(${dx}px, ${dy}px) scale(${sc}) rotate(${mx * c.z * 4 + d * 20 * (c.x - .5)}deg)`;
      c.el.style.opacity = (.6 + c.z * .4) * (1 - seg(d, .25, .8));
    }
    const lift = seg(p, 0, .07);
    copy.style.transform = `translateY(${-lift * 70}px) scale(${1 - lift * .04})`;
    copy.style.opacity = 1 - seg(p, 0, .05);
    copy.style.visibility = p > .06 ? "hidden" : "";

    /* the conversation, then a week with Novi, step by step */
    const letters = Array.from(MESSAGE[lang]);
    const n = p < T.type[0] || p >= SHOW.sent ? 0 : Math.round(letters.length * seg(p, T.type[0], T.type[1]));
    const text = letters.slice(0, n).join("");
    if (typed.textContent !== text) typed.textContent = text;
    stage.classList.toggle("typing", n > 0);
    for (const el of reveals) {
      const at = el.dataset.at;
      el.classList.toggle("show", p >= SHOW[at] && !(at === "think" && p >= SHOW.reply));
    }
    for (const [cls, at] of CLASSES) stage.classList.toggle(cls, p >= at);
    for (const el of acts) {
      const key = [...el.classList].find((c) => ACTS[c]);
      if (!key) continue;
      const [press, done] = ACTS[key];
      el.classList.toggle("pressed", p >= press && p < done);
      el.classList.toggle("done", p >= done);
    }
    const full = k > cover * .7 && p < .9;
    stage.classList.toggle("s-full", full);

    const step = p >= T.out[0] ? 5 : DAYS.filter((at) => p >= at).length;
    if (step !== lastStep) {
      stage.dataset.theme = THEME[step];
      const [day, time, ampm] = CLOCK[lang][clamp(step - 1, 0, 4)];
      clockDay.textContent = day; clockTime.textContent = time; clockAmpm.textContent = ampm;
      lastStep = step;
    }
    const live = p >= DAYS[0] && p < T.out[0] ? DAYS.filter((at) => p >= at).length - 1 : -1;
    let ping = false;
    banners.forEach((el, i) => { const on = i === live && p - DAYS[i] < .045; el.classList.toggle("on", on); ping = ping || on; });
    stage.classList.toggle("ping", ping);
    root.classList.toggle("night-nav", THEME[step] === "night" && full);

    let cap = -1;
    for (let i = 0; i < CAPS.length - 1; i++) if (p >= CAPS[i] && p < CAPS[i + 1]) cap = i;
    if (cap !== lastCaption) { captions.forEach((li, i) => li.classList.toggle("on", i === cap)); lastCaption = cap; }
  }

  /* ---------- Novi, the guide ---------- */
  const GW = 240, GH = 300;
  let pose = "wave", poseHold = 0;
  function setPose(name) {
    if (name === pose) return;
    pose = name;
    poses.forEach((img) => img.classList.toggle("on", img.dataset.pose === name));
  }
  function guideSpot(kind) {
    const { vw, vh, desk, hero, colw } = L;
    if (kind === "hero") {
      if (vw >= 720) { const h = Math.min(hero.h * .6, 360); return { x: hero.x + hero.w - h * .08, y: Math.min(hero.y + hero.h * .34, vh - h - 26), h }; }
      // The Chinese headline is one line, so the phone sits wider; keep Novi's head on screen.
      const h = Math.min(170, hero.h * .42);
      return { x: Math.min(hero.x + hero.w - h * .3, vw - h * GW / GH * .9), y: Math.min(hero.y + hero.h * .42, vh - h - 26), h };
    }
    if (kind === "world" && desk) {
      const h = Math.min(330, vh * .38), cx = vw / 2 + colw / 2 + 64 + Math.min(200, (vw / 2 - colw / 2 - 64) / 2);
      return { x: cx - (h * GW / GH) / 2, y: (vh - h) / 2 + 40, h };
    }
    const h = desk ? 132 : vw < 720 ? 86 : 112;
    return { x: vw - h * GW / GH - (desk ? 28 : 10), y: vh - h - (desk ? 22 : 14), h };
  }
  const placeGuide = (s) => { guide.style.transform = `translate3d(${s.x}px, ${s.y}px, 0) scale(${s.h / GH})`; };
  const mixSpot = (a, b, t) => ({ x: mix(a.x, b.x, t), y: mix(a.y, b.y, t), h: mix(a.h, b.h, t) });
  const sections = ["say", "more", "try", "privacy", "pricing", "end", "support"].map((id) => document.getElementById(id) || $("." + id));
  let tryState = "idle", typingOnPhone = false;

  /* Novi dresses for the moment: hoodie for the morning brief, pajamas at night, asleep once the week is planned. */
  function journeyPose(p) {
    if (p < .2) return "wave";
    if (p < .28) return "idle";
    if (p < .355) return "think";
    if (p < .455) return "happy";
    if (p < .5) return "idle";
    if (p < .57) return "hoodie";
    if (p < .64) return "idle";
    if (p < .71) return "think";
    if (p < .83) return "pajamas";
    if (p < T.out[0]) return "sleep";
    return "idle";
  }

  function updateGuide(p, journeyDone) {
    if (still) { placeGuide(guideSpot("dock")); return; }
    const heroSpot = guideSpot("hero"), worldSpot = guideSpot("world"), dock = guideSpot("dock");
    let spot, next = "idle", gone = false;
    if (!journeyDone) {
      if (p <= .2) spot = mixSpot(heroSpot, worldSpot, inOut(seg(p, 0, .2)));
      else if (p < T.out[0]) spot = worldSpot;
      else spot = mixSpot(worldSpot, dock, inOut(seg(p, T.out[0], .95)));
      next = journeyPose(p);
      if (L.vw < 720 && p > .14) gone = true;
    } else {
      spot = dock;
      const mark = innerHeight * .55;
      let here = null;
      for (const sec of sections) if (sec && sec.getBoundingClientRect().top < mark) here = sec;
      const id = here && (here.id || here.classList[0]);
      if (id === "try") {
        next = tryState === "busy" ? "think" : tryState === "done" ? "happy" : "idle";
        const box = consoleBox.getBoundingClientRect();
        if (box.left > 300) { const h = 250; spot = { x: box.left - h * GW / GH - 36, y: box.top + box.height / 2 - h / 2, h }; }
      }
      if (id === "more" || id === "end" || id === "support") gone = true;
      if (L.vw < 720) gone = true;
    }
    guide.classList.toggle("free", journeyDone);
    placeGuide(spot);
    if (Date.now() > poseHold) setPose(next);
    guide.classList.toggle("gone", gone || (typingOnPhone && L.vw < 720));
  }

  /* ---------- more than a chat: the panels slide sideways while you scroll down ---------- */
  function slide() {
    if (still) return;
    const box = more.getBoundingClientRect(), run = more.offsetHeight - innerHeight;
    if (box.bottom < 0 || box.top > innerHeight) return;
    const q = run > 0 ? clamp(-box.top / run) : 0;
    const span = Math.max(0, track.scrollWidth - innerWidth);
    track.style.transform = `translate3d(${-q * span}px, 0, 0)`;
    for (const img of props) {
      const b = img.parentElement.getBoundingClientRect();
      img.style.setProperty("--lift", ((b.left + b.width / 2 - innerWidth / 2) / innerWidth * -36).toFixed(1));
    }
  }

  /* ---------- scroll loop: progress eases toward the scroll position ---------- */
  let target = 0, shown = 0, ticking = false;
  function readTarget() {
    const box = journey.getBoundingClientRect(), run = journey.offsetHeight - stage.clientHeight;
    return run > 0 ? clamp(-box.top / run) : 0;
  }
  function tick() {
    ticking = false;
    target = still ? 0 : readTarget();
    const gap = target - shown;
    shown = Math.abs(gap) < .0003 ? target : shown + gap * .16;
    const done = journey.getBoundingClientRect().bottom <= 0;
    if (!done || shown < 1) frame(shown);
    updateGuide(shown, done && shown >= .999);
    slide();
    nav.classList.toggle("lined", scrollY > 8);
    if (shown !== target) request();
  }
  function request() { if (!ticking) { ticking = true; requestAnimationFrame(tick); } }
  function start() {
    measure();
    shown = target = still ? 0 : readTarget();
    lastStep = -1; lastCaption = -2;
    frame(shown);
    updateGuide(shown, journey.getBoundingClientRect().bottom <= 0 && shown >= .999);
    slide();
  }
  addEventListener("scroll", request, { passive: true });
  addEventListener("resize", () => { measure(); lastStep = -1; request(); });

  /* Novi turns a little toward the pointer; the small stuff leans with it on the first screen. */
  if (matchMedia("(pointer: fine)").matches && !still) {
    addEventListener("pointermove", (e) => {
      const box = guide.getBoundingClientRect();
      const gx = box.left + box.width / 2, gy = box.top + box.height / 2;
      tilt.style.setProperty("--tx", clamp((e.clientX - gx) / (innerWidth / 2), -1, 1).toFixed(3));
      tilt.style.setProperty("--ty", clamp((e.clientY - gy) / (innerHeight / 2), -1, 1).toFixed(3));
      mx = (e.clientX / innerWidth - .5) * 2; my = (e.clientY / innerHeight - .5) * 2;
      if (shown < .05) frame(shown);
    }, { passive: true });
  }

  /* ---------- try it: a small stand-in for the app's reader ---------- */
  const WORDS = {
    zh: { homework: "作業", exam: "考試", event: "行程", todo: "待辦", expense: "支出", income: "收入", nodate: "沒有日期", notime: "沒寫日期",
          remind: { homework: "提醒：前 1 天、前 2 小時", exam: "提醒：前 3 天、前 1 天、前 1 小時", event: "提醒：前 1 小時、前 5 分鐘" },
          cats: { food: "餐飲", move: "交通", fun: "娛樂", other: "其他" }, in: "收入 · ",
          placeholder: "一件要做的事…", send: "送出" },
    en: { homework: "Homework", exam: "Exam", event: "Event", todo: "To-do", expense: "Spending", income: "Income", nodate: "No date", notime: "No date given",
          remind: { homework: "Reminders 1 day and 2 hours before", exam: "Reminders 3 days, 1 day and 1 hour before", event: "Reminders 1 hour and 5 minutes before" },
          cats: { food: "Food", move: "Transport", fun: "Fun", other: "Other" }, in: "Money in · ",
          placeholder: "Something you need to do…", send: "Send" },
  };
  const ICON = { homework: "i-homework", exam: "i-exam", event: "i-event", todo: "i-todo", expense: "i-expense", income: "i-income" };
  const WHEN = /(今天|今晚|明天|後天|大後天|下?(?:週|星期|禮拜)[一二三四五六日天]|下個?月\s*\d{1,2}[號日]?|\d{1,2}月\d{1,2}[日號]?|\d{1,2}\/\d{1,2}|(?:早上|上午|中午|下午|晚上)?\s*\d{1,2}(?:[:：]\d{2}|[點点]半?(?:\d{1,2}分)?)|\b(?:today|tonight|tomorrow)\b|\bnext\s+(?:week|mon|tue|wed|thu|fri|sat|sun)[a-z]*|\b(?:mon|tue|wed|thu|fri|sat|sun)(?:day|sday|nesday|rsday|urday)?\b|\b\d{1,2}(?::\d{2})?\s*(?:am|pm)\b|\b\d{1,2}:\d{2}\b|\bat\s+\d{1,2}\b)/gi;
  const EXAM = /(考試|小考|段考|期中|期末|測驗|\b(?:quiz|exam|test|midterm|final)s?\b)/i;
  const HOMEWORK = /(作業|報告|習題|功課|論文|作文|截止|\b(?:essay|homework|assignment|report|paper|hw|worksheet)\b|\bdue\b)/i;
  const MONEY = /^(.*?)[\s　]*(?:nt\$|\$|＄)?\s*(\d+(?:\.\d{1,2})?)\s*(?:元|塊|块|dollars?|bucks)?$/i;
  // A bare number is money only in a Chinese line ("午餐 120"); "Read chapter 5" stays a to-do unless it has $ or 元.
  const MARKED = /(\$|＄|元|塊|块|\bdollars?\b|\bbucks\b)/i, HAN = /[\u4e00-\u9fff]/;
  const INCOME = /(薪水|入帳|收入|零用錢|獎學金|\b(?:got paid|paid me|salary|allowance|income|earned|made)\b)/i;
  const CAT = [
    ["food", /(餐|飯|吃|喝|咖啡|奶茶|手搖|便當|麵|lunch|dinner|breakfast|brunch|coffee|boba|tea|food|pizza|snack|groceries)/i],
    ["move", /(車|捷運|公車|高鐵|加油|油錢|uber|bus|taxi|train|gas|parking|transit)/i],
    ["fun", /(電影|遊戲|唱歌|球|movie|game|golf|concert|ticket)/i],
  ];

  function sort(line, which) {
    const w = WORDS[which], text = line.trim().replace(/\s+/g, " ");
    const times = text.match(WHEN) || [];
    const bare = text.replace(WHEN, " ").replace(/\b(?:due|on|at|by)\b/gi, " ").replace(/截止/g, " ").replace(/\s+/g, " ").trim();
    const when = times.map((t) => t.replace(/^at\s+/i, "")).join(" ").replace(/\s+/g, " ").trim();
    if (EXAM.test(text)) return { type: "exam", title: bare || text, line: when || w.notime, fine: when ? w.remind.exam : "" };
    if (HOMEWORK.test(text)) return { type: "homework", title: bare || text, line: when || w.notime, fine: when ? w.remind.homework : "" };
    const paid = !times.length && (MARKED.test(text) || HAN.test(text)) && text.match(MONEY);
    if (paid && paid[1].trim()) {
      const note = paid[1].trim(), amount = Number(paid[2]);
      const shown = which === "zh" ? amount + " 元" : "$" + (Number.isInteger(amount) ? amount : amount.toFixed(2));
      if (INCOME.test(note)) return { type: "income", title: shown, line: w.in + note, fine: "" };
      const cat = (CAT.find((c) => c[1].test(note)) || ["other"])[0];
      return { type: "expense", title: shown, line: w.cats[cat] + " · " + note, fine: "" };
    }
    if (times.length) return { type: "event", title: bare || text, line: when, fine: w.remind.event };
    return { type: "todo", title: text.replace(/^(記得|要|remember to|don't forget to)\s*/i, "") || text, line: w.nodate, fine: "" };
  }

  const out = $("[data-thread]", consoleBox), form = $("[data-composer]", consoleBox), input = $("[data-input]", consoleBox);
  let touched = false, run = 0, started = false;
  const el = (tag, cls, text) => { const n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; };

  function add(line, quiet) {
    const r = sort(line, lang), w = WORDS[lang];
    const item = el("li");
    item.append(el("p", "said", line));
    const card = el("div", "card t-" + r.type);
    const tile = el("span", "tile " + r.type);
    tile.innerHTML = '<svg class="i" viewBox="0 0 24 24" aria-hidden="true"><use href="#' + ICON[r.type] + '"/></svg>';
    const body = el("div"), head = el("p", "ct");
    head.append(el("b", "", r.title), el("span", "tag", w[r.type]));
    body.append(head, el("p", "", r.line));
    if (r.fine) body.append(el("p", "", r.fine));
    card.append(tile, body);
    item.append(card);
    out.append(item);
    while (out.children.length > 2) out.firstElementChild.remove();
    if (!quiet) { tryState = "done"; setPose("happy"); poseHold = Date.now() + 2400; setTimeout(() => { tryState = "idle"; request(); }, 2400); }
  }

  const wait = (ms) => new Promise((done) => setTimeout(done, ms));
  const examples = () => $$('[data-line][lang="' + TAG[lang] + '"]', consoleBox).map((b) => b.textContent.trim());
  async function auto() {
    const id = ++run, lines = examples().slice(0, 2);
    out.replaceChildren();
    if (still) { lines.forEach((l) => add(l, true)); return; }
    for (const line of lines) {
      input.value = "";
      for (const letter of Array.from(line)) {
        if (id !== run || touched) return;
        input.value += letter;
        await wait(letter === " " ? 50 : 75);
      }
      await wait(420);
      if (id !== run || touched) return;
      input.value = "";
      add(line, true);
      await wait(1400);
    }
  }
  function stopAuto() { if (touched) return; touched = true; run += 1; input.value = ""; }
  function label() {
    const w = WORDS[lang];
    input.placeholder = w.placeholder;
    input.setAttribute("aria-label", w.placeholder);
    const send = form.querySelector("button");
    if (send) send.setAttribute("aria-label", w.send);
  }

  input.addEventListener("focus", () => { stopAuto(); tryState = "busy"; typingOnPhone = true; request(); });
  input.addEventListener("blur", () => { if (tryState === "busy") tryState = "idle"; typingOnPhone = false; request(); });
  input.addEventListener("pointerdown", stopAuto);
  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const line = input.value.trim();
    stopAuto();
    if (!line) { input.focus(); return; }
    add(line.slice(0, 80));
    input.value = "";
  });
  $$("[data-line]", consoleBox).forEach((chip) => chip.addEventListener("click", () => { stopAuto(); add(chip.textContent.trim()); }));
  $$("[data-say]").forEach((btn) => btn.addEventListener("click", () => {
    stopAuto();
    document.getElementById("try").scrollIntoView({ behavior: still ? "auto" : "smooth", block: "center" });
    setTimeout(() => add(btn.dataset.say), still ? 0 : 900);
  }));

  /* A language change redraws the frame (new clock and message) and restarts the try-it demo if nobody has typed yet. */
  changed.push(() => {
    label();
    if (L) { lastStep = -1; lastCaption = -2; measure(); frame(shown); }
    if (started && !touched) auto(); else if (!touched) out.replaceChildren();
  });

  if ("IntersectionObserver" in window) {
    const seen = new IntersectionObserver((entries) => {
      if (entries.some((e) => e.isIntersecting)) { seen.disconnect(); started = true; if (!touched) auto(); }
    }, { threshold: .45 });
    seen.observe(consoleBox);
  } else { started = true; auto(); }

  setLang(fromHash() || lang);
  start();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(start);
})();
