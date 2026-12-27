/* 自动控制原理题库 · 交互脚本（无依赖、可 file:// 直接打开） */
(function () {
  "use strict";
  var ROOT = document.documentElement.getAttribute("data-root") || "";
  var K_STATE = "zk-state-v1";
  var K_THEME = "zk-theme";

  function $(s, r) { return (r || document).querySelector(s); }
  function $all(s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); }
  function esc(s) { return String(s).replace(/[&<>"']/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]; }); }
  function load() { try { return JSON.parse(localStorage.getItem(K_STATE) || "{}") || {}; } catch (e) { return {}; } }
  function save(st) { try { localStorage.setItem(K_STATE, JSON.stringify(st)); return true; } catch (e) { return false; } }
  function ensure(st) { st.kp = st.kp || {}; st.ans = st.ans || {}; st.wrong = st.wrong || {}; st.tests = st.tests || {}; return st; }

  /* ---------- 主题 ---------- */
  function initTheme() {
    var saved = null;
    try { saved = localStorage.getItem(K_THEME); } catch (e) {}
    if (saved === "dark" || saved === "light") document.documentElement.setAttribute("data-theme", saved);
    var btn = $("#btn-theme");
    if (btn) btn.addEventListener("click", function () {
      var cur = document.documentElement.getAttribute("data-theme") === "dark" ? "light" : "dark";
      document.documentElement.setAttribute("data-theme", cur);
      try { localStorage.setItem(K_THEME, cur); } catch (e) {}
    });
  }

  /* ---------- 侧栏（移动端抽屉） ---------- */
  function closeSidebar() {
    var sb = $("#sidebar"), bd = $("#backdrop");
    if (sb) sb.classList.remove("open");
    if (bd) bd.hidden = true;
    if (sb) sb.inert = false;
  }
  function initSidebar() {
    var menu = $("#btn-menu"), bd = $("#backdrop"), sb = $("#sidebar");
    if (menu && sb) menu.addEventListener("click", function () {
      if (sb.classList.contains("open")) closeSidebar();
      else { sb.classList.add("open"); if (bd) bd.hidden = false; sb.inert = false; menu.setAttribute("aria-expanded", "true"); }
    });
    if (bd) bd.addEventListener("click", closeSidebar);
    function sync() {
      if (!sb) return;
      if (!window.matchMedia("(max-width: 900px)").matches) { closeSidebar(); sb.inert = false; }
    }
    sync();
    window.addEventListener("resize", sync);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeSidebar(); });
  }

  /* ---------- 全局进度 ---------- */
  function updateSideProgress() {
    var links = $all(".book-sidebar .ch-link[data-lesson]");
    var el = $("#side-progress");
    if (!links.length || !el) return;
    var st = ensure(load()), done = 0;
    links.forEach(function (a) {
      var id = a.getAttribute("data-lesson"), ok = st.kp[id] === true;
      a.classList.toggle("done", ok);
      if (ok) done++;
    });
    var pct = Math.round(done / links.length * 100);
    el.innerHTML = "<b>" + pct + "%</b> · " + done + "/" + links.length + " 知识点完成";
  }
  function updateMarkDone() {
    var st = ensure(load());
    $all(".mark-done[data-lesson]").forEach(function (btn) {
      var id = btn.getAttribute("data-lesson"), ok = st.kp[id] === true;
      btn.classList.toggle("done", ok);
      btn.setAttribute("aria-pressed", String(ok));
      btn.textContent = ok ? "已完成本知识点 ✓" : "标记为已完成";
    });
  }
  function initMarkDone() {
    $all(".mark-done[data-lesson]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var st = ensure(load()), id = btn.getAttribute("data-lesson");
        if (st.kp[id] === true) delete st.kp[id]; else st.kp[id] = true;
        if (save(st)) { updateMarkDone(); updateSideProgress(); }
        else { btn.textContent = "保存失败，请检查浏览器存储"; }
      });
    });
  }

  /* ---------- 搜索 ---------- */
  function initSearch() {
    var input = $("#search-input"), box = $("#search-results");
    if (!input || !box) return;
    function hide() { box.hidden = true; box.innerHTML = ""; }
    function run() {
      var q = input.value.trim().toLowerCase();
      if (!q) { hide(); return; }
      var idx = window.SEARCH_INDEX || [];
      var words = q.split(/\s+/).filter(Boolean);
      var hits = [];
      for (var i = 0; i < idx.length; i++) {
        var it = idx[i], blob = (it.t + " " + it.k + " " + it.s).toLowerCase();
        var ok = true;
        for (var w = 0; w < words.length; w++) if (blob.indexOf(words[w]) === -1) { ok = false; break; }
        if (ok) hits.push(it);
        if (hits.length >= 14) break;
      }
      box.hidden = false;
      if (!hits.length) { box.innerHTML = '<div class="search-empty">没有找到匹配的知识点或题目，换个关键词试试（如：劳斯、相角裕度、分离点）。</div>'; return; }
      box.innerHTML = hits.map(function (it) {
        return '<a class="search-item" href="' + esc(ROOT + it.u) + '"><span class="sm">' + esc(it.k) + '</span>' + esc(it.t) + '</a>';
      }).join("");
    }
    input.addEventListener("input", run);
    input.addEventListener("focus", function () { if (input.value.trim()) run(); });
    document.addEventListener("pointerdown", function (e) { if (e.target.closest && !e.target.closest(".search-wrap")) hide(); });
    input.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { hide(); input.blur(); }
      if (e.key === "ArrowDown" && !box.hidden) { var a = box.querySelector("a"); if (a) { e.preventDefault(); a.focus(); } }
    });
  }
  function loadSearchIndex() {
    if (window.SEARCH_INDEX) return;
    var s = document.createElement("script");
    s.src = ROOT + "assets/search-index.js";
    s.async = true;
    document.head.appendChild(s);
  }

  /* ---------- 题库卡片 ---------- */
  function answerText(card) {
    var ans = card.getAttribute("data-answer") || "";
    var opts = {};
    $all(".q-opt", card).forEach(function (o) { opts[o.getAttribute("data-opt")] = o.querySelector(".ot").textContent.trim(); });
    return ans.split("").map(function (c) { return c + (opts[c] ? "．" + opts[c] : ""); }).join("；");
  }
  function optionList(card) {
    return $all(".q-opt", card).map(function (o) { return { k: o.getAttribute("data-opt"), t: o.querySelector(".ot").textContent.trim() }; });
  }
  function recordWrong(card, on) {
    var st = ensure(load()), id = card.getAttribute("data-qid");
    if (on) {
      var kpTitle = "";
      var idEl = card.closest("[data-kp-title]");
      if (idEl) kpTitle = idEl.getAttribute("data-kp-title");
      st.wrong[id] = {
        id: id, col: card.getAttribute("data-col") || "", type: card.getAttribute("data-type") || "",
        stem: card.querySelector(".q-stem") ? card.querySelector(".q-stem").innerHTML : "",
        opts: optionList(card), ans: card.getAttribute("data-answer") || "",
        exp: card.querySelector(".q-ans-body") ? card.querySelector(".q-ans-body").innerHTML : "",
        src: card.getAttribute("data-src") || "", href: card.getAttribute("data-href") || "",
        kp: kpTitle, ts: Date.now()
      };
    } else { delete st.wrong[id]; }
    save(st);
  }
  function renderCardState(card, mark) {
    var st = ensure(load()), id = card.getAttribute("data-qid");
    card.classList.toggle("is-wrong", mark === "wrong");
    card.classList.toggle("is-done", mark === "right");
    $all(".q-btn[data-mark]", card).forEach(function (b) {
      var on = b.getAttribute("data-mark") === mark;
      b.classList.toggle("active", on);
      b.setAttribute("aria-pressed", String(on));
    });
    var fb = $(".q-fb", card);
    if (fb) {
      fb.textContent = mark === "right" ? "已标记：掌握了" : (mark === "wrong" ? "已标记：需复习（进入错题本）" : "");
      fb.className = "q-fb " + (mark === "right" ? "ok" : (mark === "wrong" ? "no" : ""));
    }
  }
  function setMark(card, mark) {
    var st = ensure(load()), id = card.getAttribute("data-qid");
    var cur = st.ans[id];
    if (cur === mark) { delete st.ans[id]; mark = ""; } else { st.ans[id] = mark; }
    recordWrong(card, mark === "wrong");
    save(st);
    renderCardState(card, mark);
  }
  function judgeCard(card, chosen) {
    var ans = (card.getAttribute("data-answer") || "").split("").sort().join("");
    var my = chosen.slice().sort().join("");
    var ok = ans === my;
    $all(".q-opt", card).forEach(function (o) {
      var k = o.getAttribute("data-opt");
      o.disabled = true;
      o.classList.remove("sel", "picked");
      if (ans.indexOf(k) !== -1) o.classList.add("correct");
      if (my.indexOf(k) !== -1 && ans.indexOf(k) === -1) o.classList.add("wrong");
    });
    var fb = $(".q-fb", card);
    if (fb) { fb.className = "q-fb " + (ok ? "ok" : "no"); fb.textContent = ok ? "✓ 回答正确" : "✗ 回答错误，正确答案：" + ans; }
    var det = $(".q-ans", card); if (det) det.open = true;
    var st = ensure(load()), id = card.getAttribute("data-qid");
    st.ans[id] = ok ? "right" : "wrong";
    recordWrong(card, !ok);
    save(st);
    $all(".q-btn[data-mark]", card).forEach(function (b) {
      var on = b.getAttribute("data-mark") === (ok ? "right" : "wrong");
      b.classList.toggle("active", on); b.setAttribute("aria-pressed", String(on));
    });
    card.classList.toggle("is-wrong", !ok); card.classList.toggle("is-done", ok);
    card.setAttribute("data-answered", "1");
  }
  function initQuestions() {
    $all(".q-card").forEach(function (card) {
      var type = card.getAttribute("data-type");
      var multi = type === "多选题";
      var st = ensure(load()), id = card.getAttribute("data-qid");
      renderCardState(card, st.ans[id] || "");
      $all(".q-opt", card).forEach(function (o) {
        o.addEventListener("click", function () {
          if (card.getAttribute("data-answered") === "1") return;
          if (!multi) { judgeCard(card, [o.getAttribute("data-opt")]); return; }
          o.classList.toggle("picked");
          var picked = $all(".q-opt.picked", card);
          var sub = $(".q-submit", card); if (sub) sub.disabled = picked.length === 0;
        });
      });
      var submit = $(".q-submit", card);
      if (submit) submit.addEventListener("click", function () {
        if (card.getAttribute("data-answered") === "1") return;
        var picked = $all(".q-opt.picked", card).map(function (o) { return o.getAttribute("data-opt"); });
        if (!picked.length) return;
        judgeCard(card, picked);
        submit.disabled = true; submit.hidden = true;
      });
      $all(".q-btn[data-mark]", card).forEach(function (b) {
        b.addEventListener("click", function () { setMark(card, b.getAttribute("data-mark")); });
      });
    });
    $all("[data-qaction]").forEach(function (b) {
      b.addEventListener("click", function () {
        var open = b.getAttribute("data-qaction") === "expand";
        $all(".q-card .q-ans").forEach(function (d) { if (!d.closest(".t-q")) d.open = open; });
      });
    });
    var sel = $("#q-type-filter");
    if (sel) sel.addEventListener("change", function () {
      var v = sel.value, n = 0;
      $all(".q-card").forEach(function (c) {
        var show = !v || c.getAttribute("data-type") === v;
        c.hidden = !show; if (show) n++;
      });
      var cnt = $("#q-count"); if (cnt) cnt.textContent = n + " 题";
    });
  }

  /* ---------- 首页 / 专栏页统计 ---------- */
  function initStats() {
    var st = ensure(load());
    var totalAns = Object.keys(st.ans).length;
    var right = Object.keys(st.ans).filter(function (k) { return st.ans[k] === "right"; }).length;
    $all("[data-stat]").forEach(function (el) {
      var k = el.getAttribute("data-stat");
      if (k === "answered") el.textContent = totalAns;
      if (k === "accuracy") el.textContent = totalAns ? Math.round(right / totalAns * 100) + "%" : "—";
      if (k === "wrong") el.textContent = Object.keys(st.wrong).length;
      if (k === "score") {
        var t = st.tests[el.getAttribute("data-key")];
        el.textContent = t ? "最近成绩：" + t.score + " / " + t.total + " 分 · 答对 " + t.right + "/" + t.count + " 题" : "尚未作答";
      }
    });
    $all("[data-course-status]").forEach(function (el) {
      var id = el.getAttribute("data-course-status");
      el.textContent = st.kp[id] === true ? "✓ 已完成" : "";
      el.className = st.kp[id] === true ? "ok" : "";
    });
    $all("[data-kp-stat]").forEach(function (el) {
      var col = el.getAttribute("data-col");
      var ids = (window.ZK_KPS || {})[col] || [];
      var done = ids.filter(function (i) { return st.kp[i] === true; }).length;
      el.innerHTML = done ? '<span class="ok">' + done + "/" + ids.length + " 已完成</span>" : (ids.length + " 个知识点");
    });
    $all("[data-col-progress]").forEach(function (el) {
      var col = el.getAttribute("data-col");
      var ids = (window.ZK_KPS || {})[col] || [];
      var done = ids.filter(function (i) { return st.kp[i] === true; }).length;
      var pct = ids.length ? Math.round(done / ids.length * 100) : 0;
      var bar = $("progress", el), lab = $("[data-pct]", el);
      if (bar) { bar.max = ids.length; bar.value = done; }
      if (lab) lab.textContent = pct + "%（" + done + "/" + ids.length + "）";
      el.setAttribute("data-col-progress", col);
    });
    $all("[data-home-progress]").forEach(function (el) {
      var total = 0, done = 0;
      Object.keys(window.ZK_KPS || {}).forEach(function (col) {
        (window.ZK_KPS[col] || []).forEach(function (i) { total++; if (st.kp[i] === true) done++; });
      });
      var pct = total ? Math.round(done / total * 100) : 0;
      var bar = $("progress", el), lab = el.querySelector("label span");
      if (bar) { bar.max = total; bar.value = done; }
      if (lab) lab.textContent = pct + "%（" + done + "/" + total + "）";
    });
    $all("[data-resume]").forEach(function (el) {
      var col = el.getAttribute("data-resume");
      var ids = (window.ZK_KPS || {})[col] || [];
      var first = ids.find(function (i) { return st.kp[i] !== true; }) || ids[0];
      if (first) {
        el.setAttribute("href", ROOT + (col === "basic" ? "basic" : "advanced") + "/kp/" + first + ".html");
        var arr = window.ZK_KP_POS || {};
        var pos = arr[first];
        if (pos) el.textContent = "开始学习 · " + pos.no + " " + pos.title;
      }
    });
  }

  function exportState() {
    var st = ensure(load());
    var blob = new Blob([JSON.stringify({ app: "zk-tiku", v: 1, exportedAt: new Date().toISOString(), data: st }, null, 1)], { type: "application/json" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = "自控题库学习进度备份.json";
    document.body.appendChild(a); a.click(); setTimeout(function () { URL.revokeObjectURL(a.href); a.remove(); }, 500);
    var msg = $("#backup-msg"); if (msg) msg.textContent = "已导出备份文件（在浏览器下载目录）。";
  }
  function importState(file) {
    var msg = $("#backup-msg");
    var reader = new FileReader();
    reader.onload = function () {
      try {
        var obj = JSON.parse(reader.result);
        if (!obj || obj.app !== "zk-tiku" || !obj.data) throw new Error("bad");
        var cur = ensure(load());
        ["kp", "ans", "wrong", "tests"].forEach(function (k) {
          Object.keys(obj.data[k] || {}).forEach(function (kk) { cur[k][kk] = obj.data[k][kk]; });
        });
        save(cur);
        if (msg) msg.textContent = "导入成功，正在刷新…";
        setTimeout(function () { location.reload(); }, 500);
      } catch (e) { if (msg) msg.textContent = "导入失败：文件格式不正确。"; }
    };
    reader.readAsText(file, "utf-8");
  }
  function initDataBox() {
    var ex = $("#export-progress"); if (ex) ex.addEventListener("click", exportState);
    var inp = $("#import-progress"); if (inp) inp.addEventListener("change", function () { if (inp.files && inp.files[0]) importState(inp.files[0]); });
  }

  /* ---------- 错题复习 ---------- */
  function initReview() {
    var root = $("#review-root"); if (!root) return;
    var col = root.getAttribute("data-col");
    var list = $("#review-list"), empty = $("#review-empty"), cnt = $("#review-count");
    function render() {
      var st = ensure(load());
      var items = Object.keys(st.wrong).map(function (k) { return st.wrong[k]; })
        .filter(function (x) { return x.col === col; })
        .sort(function (a, b) { return (b.ts || 0) - (a.ts || 0); });
      if (cnt) cnt.textContent = items.length ? "当前有 " + items.length + " 道错题" : "";
      if (!items.length) { if (empty) empty.hidden = false; if (list) list.innerHTML = ""; return; }
      if (empty) empty.hidden = true;
      list.innerHTML = items.map(function (it, i) {
        var opts = (it.opts || []).map(function (o) {
          var cl = "q-opt"; if (it.ans.indexOf(o.k) !== -1) cl += " correct";
          return '<div class="' + cl + '"><span class="ol">' + esc(o.k) + '.</span><span class="ot">' + esc(o.t) + "</span></div>";
        }).join("");
        return '<article class="q-card" data-qid="' + esc(it.id) + '"><div class="q-head"><span class="q-no">' + (i + 1) + "</span>" +
          '<span class="q-type ' + (it.type === "多选题" ? "multi" : (it.type === "判断题" ? "judge" : "")) + '">' + esc(it.type) + "</span>" +
          '<span class="q-src">' + esc(it.kp || "") + (it.src ? " · " + esc(it.src) : "") + "</span></div>" +
          '<div class="q-stem">' + it.stem + '</div><div class="q-opts">' + opts + "</div>" +
          '<details class="q-ans" open><summary>标准答案与解析</summary><div class="q-ans-body">' + it.exp + "</div></details>" +
          '<div class="q-foot"><button type="button" class="q-btn ok" data-remove="' + esc(it.id) + '">已掌握，移出错题本</button>' +
          (it.href ? '<a class="q-btn" href="' + esc(ROOT + it.href) + '">回原知识点重做</a>' : "") + "</div></article>";
      }).join("");
      $all("[data-remove]", list).forEach(function (b) {
        b.addEventListener("click", function () {
          var st2 = ensure(load()), id = b.getAttribute("data-remove");
          delete st2.wrong[id];
          if (st2.ans[id] === "wrong") delete st2.ans[id];
          save(st2); render();
        });
      });
    }
    render();
  }

  /* ---------- 在线测试 ---------- */
  function fmtTime(sec) {
    sec = Math.max(0, Math.round(sec));
    var m = Math.floor(sec / 60), s = sec % 60;
    return (m < 10 ? "0" : "") + m + ":" + (s < 10 ? "0" : "") + s;
  }
  function initTest() {
    var root = $("#test-root"); if (!root) return;
    var col = root.getAttribute("data-col"), test = root.getAttribute("data-test");
    var limitMin = parseInt(root.getAttribute("data-time") || "90", 10);
    var KEY = "zk-test-" + col + "-" + test;
    var st0 = ensure(load());
    var saved = null;
    try { saved = JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) {}
    var state = (saved && saved.answers) ? saved : { answers: {}, remaining: limitMin * 60, submitted: false, at: Date.now() };
    var cards = $all(".t-q", root);
    var totalScore = cards.reduce(function (a, c) { return a + parseInt(c.getAttribute("data-score") || "0", 10); }, 0);
    var clock = $("#t-clock"), statDone = $("#t-done"), bar = $("#t-bar"), sheet = $("#t-sheet");
    var submitBtn = $("#btn-submit"), resetBtn = $("#btn-reset"), resultBox = $("#result-panel");
    var timer = null, finished = state.submitted === true;

    function persist() { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} }
    function answeredCount() { return cards.filter(function (c) { return (state.answers[c.getAttribute("data-qid")] || []).length > 0; }).length; }
    function refreshBar() {
      var n = answeredCount();
      if (statDone) statDone.innerHTML = "已答 <b>" + n + "</b> / " + cards.length;
      if (bar) bar.style.width = (cards.length ? n / cards.length * 100 : 0) + "%";
      cards.forEach(function (c, i) {
        var a = state.answers[c.getAttribute("data-qid")] || [];
        var link = sheet ? sheet.querySelector('a[href="#' + c.id + '"]') : null;
        if (link) { link.classList.toggle("answered", a.length > 0); if (!finished) link.classList.remove("right", "wrong", "miss"); }
      });
    }
    function paintSelection(card) {
      var qid = card.getAttribute("data-qid"), sel = state.answers[qid] || [];
      $all(".q-opt", card).forEach(function (o) {
        var k = o.getAttribute("data-opt");
        o.classList.toggle("sel", sel.indexOf(k) !== -1);
      });
    }
    function buildSheet() {
      if (!sheet) return;
      sheet.innerHTML = cards.map(function (c, i) { return '<a href="#' + c.id + '" title="第 ' + (i + 1) + ' 题">' + (i + 1) + "</a>"; }).join("");
    }
    function tick() {
      if (finished) return;
      var now = Date.now();
      if (!state.at) state.at = now;
      var elapsed = (now - state.at) / 1000;
      var remain = state.remaining - elapsed;
      if (clock) { clock.textContent = fmtTime(remain); clock.classList.toggle("timer-warn", remain < 300); }
      if (remain <= 0) { submit(true); }
    }
    function startTimer() { state.at = Date.now(); persist(); if (timer) clearInterval(timer); timer = setInterval(tick, 500); tick(); }
    function stopTimer() { if (timer) clearInterval(timer); timer = null; }

    function submit(auto) {
      if (finished) return;
      var un = cards.length - answeredCount();
      if (!auto && un > 0 && !window.confirm("还有 " + un + " 题未作答，确定交卷吗？")) return;
      stopTimer();
      var score = 0, rightN = 0, wrongIds = [], missN = 0;
      cards.forEach(function (card) {
        var qid = card.getAttribute("data-qid"), type = card.getAttribute("data-type");
        var ans = (card.getAttribute("data-answer") || "").split("").sort().join("");
        var sel = state.answers[qid] || [];
        var my = sel.slice().sort().join("");
        var sc = parseInt(card.getAttribute("data-score") || "0", 10);
        var fb = $(".q-fb", card), flag = $(".t-flag", card);
        card.classList.remove("right", "wrong", "miss");
        $all(".q-opt", card).forEach(function (o) {
          var k = o.getAttribute("data-opt");
          o.disabled = true; o.classList.remove("sel");
          if (ans.indexOf(k) !== -1) o.classList.add("correct");
          if (my.indexOf(k) !== -1 && ans.indexOf(k) === -1) o.classList.add("wrong");
        });
        var det = $(".q-ans", card);
        if (!sel.length) {
          missN++; card.classList.add("miss");
          if (flag) { flag.className = "t-flag miss"; flag.textContent = "未作答 · 正确答案 " + ans; flag.hidden = false; }
          if (fb) { fb.className = "q-fb no"; fb.textContent = "未作答，正确答案：" + ans; }
          if (det) det.open = true;
          recordWrong(card, true);
        } else if (my === ans) {
          rightN++; score += sc; card.classList.add("right");
          if (flag) { flag.className = "t-flag right"; flag.textContent = "✓ 答对 +" + sc + " 分"; flag.hidden = false; }
          if (fb) { fb.className = "q-fb ok"; fb.textContent = "✓ 回答正确"; }
        } else {
          wrongIds.push(qid); card.classList.add("wrong");
          if (flag) { flag.className = "t-flag wrong"; flag.textContent = "✗ 答错 · 正确答案 " + ans; flag.hidden = false; }
          if (fb) { fb.className = "q-fb no"; fb.textContent = "✗ 回答错误，正确答案：" + ans; }
          if (det) det.open = true;
          recordWrong(card, true);
        }
        var link = sheet ? sheet.querySelector('a[href="#' + card.id + '"]') : null;
        if (link) { link.classList.remove("answered"); link.classList.add(!sel.length ? "miss" : (my === ans ? "right" : "wrong")); }
      });
      var elapsed = Math.round(limitMin * 60 - Math.max(0, state.remaining - (Date.now() - state.at) / 1000));
      finished = true; state.submitted = true;
      var st = ensure(load());
      st.tests[col + "-" + test] = { score: score, total: totalScore, right: rightN, count: cards.length, wrong: wrongIds.length, miss: missN, at: Date.now() };
      save(st); persist();
      if (submitBtn) submitBtn.hidden = true;
      if (resetBtn) resetBtn.hidden = false;
      if (resultBox) {
        resultBox.hidden = false;
        var grade = score >= 90 ? "优秀" : (score >= 80 ? "良好" : (score >= 60 ? "及格" : "需要加强"));
        $("#r-score").innerHTML = score + " <small>/ " + totalScore + "</small>";
        $("#r-right").textContent = rightN; $("#r-wrong").textContent = wrongIds.length; $("#r-miss").textContent = missN;
        $("#r-time").textContent = fmtTime(elapsed);
        $("#r-grade").textContent = grade;
        $("#r-tip").textContent = score >= 90 ? "掌握得很扎实，可以回顾错题后挑战另一套。" : (score >= 60 ? "基础不错，建议把错题和未作答的题目回到学习题库对应知识点再巩固一遍。" : "建议先回到学习题库按知识点过一遍知识点精讲与逐题解析，再来重做本卷。");
        resultBox.scrollIntoView({ behavior: "smooth", block: "start" });
      }
      refreshBar();
    }
    function reset() {
      try { localStorage.removeItem(KEY); } catch (e) {}
      location.reload();
    }

    buildSheet();
    cards.forEach(function (card) {
      var qid = card.getAttribute("data-qid"), type = card.getAttribute("data-type");
      if (!state.answers[qid]) state.answers[qid] = saved && saved.answers ? (saved.answers[qid] || []) : [];
      paintSelection(card);
      $all(".q-opt", card).forEach(function (o) {
        o.addEventListener("click", function () {
          if (finished) return;
          var k = o.getAttribute("data-opt"), cur = state.answers[qid] || [];
          if (type === "多选题") {
            var i = cur.indexOf(k);
            if (i === -1) cur.push(k); else cur.splice(i, 1);
          } else { cur = cur.length === 1 && cur[0] === k ? [] : [k]; }
          state.answers[qid] = cur;
          paintSelection(card); refreshBar(); persist();
        });
      });
    });
    if (submitBtn) submitBtn.addEventListener("click", function () { submit(false); });
    if (resetBtn) resetBtn.addEventListener("click", function () { if (window.confirm("重做本卷会清空本次作答与成绩，确定吗？")) reset(); });
    refreshBar();
    if (finished) {
      /* 已交卷：还原结果与逐题状态 */
      state.at = state.at || Date.now();
      var score = 0, rightN = 0, wrongN = 0, missN = 0;
      cards.forEach(function (card) {
        var ans = (card.getAttribute("data-answer") || "").split("").sort().join("");
        var sel = state.answers[card.getAttribute("data-qid")] || [];
        var my = sel.slice().sort().join("");
        var sc = parseInt(card.getAttribute("data-score") || "0", 10);
        $all(".q-opt", card).forEach(function (o) { o.disabled = true; var k = o.getAttribute("data-opt"); if (ans.indexOf(k) !== -1) o.classList.add("correct"); if (my.indexOf(k) !== -1 && ans.indexOf(k) === -1) o.classList.add("wrong"); });
        var fb = $(".q-fb", card), flag = $(".t-flag", card);
        if (!sel.length) { missN++; card.classList.add("miss"); if (flag) { flag.className = "t-flag miss"; flag.textContent = "未作答 · 正确答案 " + ans; flag.hidden = false; } }
        else if (my === ans) { rightN++; score += sc; card.classList.add("right"); if (flag) { flag.className = "t-flag right"; flag.textContent = "✓ 答对 +" + sc + " 分"; flag.hidden = false; } if (fb) { fb.className = "q-fb ok"; fb.textContent = "✓ 回答正确"; } }
        else { wrongN++; card.classList.add("wrong"); if (flag) { flag.className = "t-flag wrong"; flag.textContent = "✗ 答错 · 正确答案 " + ans; flag.hidden = false; } if (fb) { fb.className = "q-fb no"; fb.textContent = "✗ 回答错误，正确答案：" + ans; } var det = $(".q-ans", card); if (det) det.open = true; }
        var link = sheet ? sheet.querySelector('a[href="#' + card.id + '"]') : null;
        if (link) { link.classList.remove("answered"); link.classList.add(!sel.length ? "miss" : (my === ans ? "right" : "wrong")); }
      });
      if (clock) clock.textContent = fmtTime(state.remaining);
      if (submitBtn) submitBtn.hidden = true;
      if (resetBtn) resetBtn.hidden = false;
      if (resultBox) {
        resultBox.hidden = false;
        $("#r-score").innerHTML = score + " <small>/ " + totalScore + "</small>";
        $("#r-right").textContent = rightN; $("#r-wrong").textContent = wrongN; $("#r-miss").textContent = missN;
        $("#r-grade").textContent = score >= 90 ? "优秀" : (score >= 80 ? "良好" : (score >= 60 ? "及格" : "需要加强"));
      }
      refreshBar();
    } else {
      startTimer();
    }
  }

  function init() {
    initTheme(); initSidebar(); loadSearchIndex(); initSearch();
    updateSideProgress(); updateMarkDone(); initMarkDone();
    initQuestions(); initStats(); initDataBox(); initReview(); initTest();
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();