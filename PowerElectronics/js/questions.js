/* 题目交互：选项作答、自评对错、展开答案、题型筛选 */
(function () {
  "use strict";

  var QUIZ_KEY = "pebook-quiz-v1";
  var store = window.StudyState;
  var QID_ALIAS = {
    q403: "q012", q337: "q025", q398: "q046",
    q032: "q014", q450: "q015", q447: "q053",
    q339: "q333", q426: "q425", q418: "q267",
    q087: "q203", q212: "q203", q209: "q106", q210: "q106",
    q200: "q127", q223: "q029", q225: "q219", q231: "q219"
  };

  function $all(sel, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(sel));
  }
  function migrateAttempts(attempts) {
    var changed = false;
    Object.keys(QID_ALIAS).forEach(function (oldId) {
      var newId = QID_ALIAS[oldId];
      if (Object.prototype.hasOwnProperty.call(attempts, oldId)) {
        if (!Object.prototype.hasOwnProperty.call(attempts, newId)) {
          attempts[newId] = attempts[oldId];
        }
        delete attempts[oldId];
        changed = true;
      }
    });
    if (changed) store.write(QUIZ_KEY, attempts);
    return attempts;
  }
  function readAttempts() {
    return migrateAttempts(store.read(QUIZ_KEY, {}));
  }
  function writeAttempt(qid, rec) {
    var attempts = readAttempts();
    if (rec) attempts[qid] = rec;
    else delete attempts[qid];
    var ok = store.write(QUIZ_KEY, attempts);
    if (!ok) {
      var card = document.querySelector('.q-card[data-qid="' + qid + '"]');
      var fb = card && card.querySelector(".q-fb");
      if (fb) {
        fb.className = "q-fb no";
        fb.textContent = "浏览器未允许保存，本次记录未写入。";
      }
    }
    return ok;
  }

  function setMarkUI(card, wrong) {
    card.classList.toggle("is-wrong", wrong === true);
    $all(".q-mark", card).forEach(function (btn) {
      var isWrongBtn = btn.getAttribute("data-mark") === "wrong";
      var active = wrong !== null && wrong !== undefined && (isWrongBtn === wrong);
      btn.classList.toggle("active", active);
      btn.setAttribute("aria-pressed", String(active));
    });
  }

  function setFb(card, ok, msg) {
    var el = card.querySelector(".q-fb");
    if (!el) return;
    el.className = "q-fb " + (ok ? "ok" : "no");
    el.textContent = msg;
  }

  function reveal(card) {
    var d = card.querySelector(".q-ans");
    if (d) d.open = true;
  }

  function answerLetters(card) {
    return (card.getAttribute("data-answer") || "").split("").filter(Boolean);
  }

  function solveSingle(card, idx) {
    var opts = $all(".q-opt", card);
    var letters = answerLetters(card);
    var correctIdx = -1;
    opts.forEach(function (b, i) {
      if (letters.indexOf(b.getAttribute("data-opt")) !== -1) correctIdx = i;
    });
    opts.forEach(function (b, i) {
      b.disabled = true;
      b.classList.remove("sel");
      if (i === correctIdx) b.classList.add("correct");
    });
    var ok = idx === correctIdx;
    if (!ok && opts[idx]) opts[idx].classList.add("wrong");
    var correctLabel = correctIdx >= 0 ? opts[correctIdx].getAttribute("data-opt") : letters.join("");
    return { ok: ok, correctLabel: correctLabel };
  }

  function solveMulti(card) {
    var opts = $all(".q-opt", card);
    var letters = answerLetters(card);
    var correct = letters.slice().sort().join("");
    var chosen = opts
      .filter(function (b) { return b.classList.contains("sel"); })
      .map(function (b) { return b.getAttribute("data-opt"); })
      .sort()
      .join("");
    opts.forEach(function (b) {
      var lab = b.getAttribute("data-opt");
      b.disabled = true;
      b.classList.remove("sel");
      if (letters.indexOf(lab) !== -1) b.classList.add("correct");
      else if (chosen.indexOf(lab) !== -1) b.classList.add("wrong");
    });
    return { ok: chosen === correct, correctLabel: letters.slice().sort().join("") };
  }

  function applyRecord(card, rec) {
    var opts = $all(".q-opt", card);
    if (!rec) {
      setMarkUI(card, null);
      if (!card.getAttribute("data-done-init")) return;
      return;
    }
    setMarkUI(card, rec.wrong);
    var multi = card.getAttribute("data-multi") === "1";
    if (opts.length && !multi && typeof rec.selected === "number" && rec.selected >= 0 && opts[rec.selected]) {
      var res = solveSingle(card, rec.selected);
      card.dataset.done = "1";
      setFb(card, res.ok, res.ok ? "回答正确。" : "不对，正确答案是 " + res.correctLabel + "。");
      reveal(card);
      var sub = card.querySelector(".q-submit");
      if (sub) sub.disabled = true;
    }
  }

  /* 点击事件委托：静态页面与错题复习动态渲染的卡片共用 */
  document.addEventListener("click", function (e) {
    var target = e.target;
    if (!target || !target.closest) return;

    var btn = target.closest(".q-opt");
    if (btn && btn.tagName === "BUTTON") {
      var card = btn.closest(".q-card");
      if (!card || btn.disabled || card.dataset.done === "1") return;
      var multi = card.getAttribute("data-multi") === "1";
      if (multi) {
        btn.classList.toggle("sel");
        var sub = card.querySelector(".q-submit");
        if (sub) sub.disabled = $all(".q-opt.sel", card).length === 0;
        return;
      }
      var opts = $all(".q-opt", card);
      var idx = opts.indexOf(btn);
      var res = solveSingle(card, idx);
      card.dataset.done = "1";
      setMarkUI(card, !res.ok);
      setFb(card, res.ok, res.ok ? "回答正确。" : "不对，正确答案是 " + res.correctLabel + "。");
      reveal(card);
      writeAttempt(card.getAttribute("data-qid"), { wrong: !res.ok, selected: idx, at: Date.now() });
      return;
    }

    var submit = target.closest(".q-submit");
    if (submit) {
      var mcard = submit.closest(".q-card");
      if (!mcard || mcard.dataset.done === "1") return;
      var hasSel = $all(".q-opt.sel", mcard).length > 0;
      if (!hasSel) return;
      var mres = solveMulti(mcard);
      mcard.dataset.done = "1";
      submit.disabled = true;
      setMarkUI(mcard, !mres.ok);
      setFb(mcard, mres.ok, mres.ok ? "回答正确。" : "不对，正确答案是 " + mres.correctLabel + "。");
      reveal(mcard);
      writeAttempt(mcard.getAttribute("data-qid"), { wrong: !mres.ok, selected: -1, at: Date.now() });
      return;
    }

    var mark = target.closest(".q-mark");
    if (mark) {
      var kcard = mark.closest(".q-card");
      if (!kcard) return;
      var qid = kcard.getAttribute("data-qid");
      var isWrong = mark.getAttribute("data-mark") === "wrong";
      var attempts = readAttempts();
      var cur = attempts[qid];
      if (cur && cur.wrong === isWrong) {
        writeAttempt(qid, null);
        setMarkUI(kcard, null);
      } else {
        var selected = cur && typeof cur.selected === "number" ? cur.selected : -1;
        writeAttempt(qid, { wrong: isWrong, selected: selected, at: Date.now() });
        setMarkUI(kcard, isWrong);
      }
      return;
    }

    var act = target.closest("[data-qaction]");
    if (act) {
      var page = act.closest(".chapter") || document;
      var mode = act.getAttribute("data-qaction");
      $all(".q-card", page).forEach(function (c) {
        var d = c.querySelector(".q-ans");
        if (d) d.open = mode === "expand";
      });
    }
  });

  /* 题型筛选（知识点页面） */
  function initTypeFilter() {
    var sel = document.getElementById("q-type-filter");
    if (!sel) return;
    var cards = $all(".q-card");
    var total = cards.length;
    function apply() {
      var v = sel.value;
      var shown = 0;
      cards.forEach(function (c) {
        var ok = !v || c.getAttribute("data-type") === v;
        c.hidden = !ok;
        if (ok) shown += 1;
      });
      var cnt = document.getElementById("q-count");
      if (cnt) cnt.textContent = shown === total ? total + " 题" : "显示 " + shown + " / " + total + " 题";
    }
    sel.addEventListener("change", apply);
    var form = sel.form;
    if (form) form.addEventListener("reset", function () { setTimeout(apply, 0); });
    apply();
  }

  function sync() {
    $all(".q-card").forEach(function (card) {
      card.classList.remove("is-wrong");
      var rec = readAttempts()[card.getAttribute("data-qid")];
      applyRecord(card, rec || null);
    });
  }

  function init() {
    sync();
    initTypeFilter();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }

  window.Questions = { sync: sync };
})();