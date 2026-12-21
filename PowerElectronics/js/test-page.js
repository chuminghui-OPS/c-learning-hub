/* 电力电子学 · 综合练习在线测试 */
(function () {
  "use strict";

  var testId = window.PE_CURRENT_TEST;
  var tests = window.PE_TESTS || {};
  var test = tests[testId];
  var root = document.getElementById("test-root");
  if (!test || !root) return;

  var DRAFT_KEY = "pebook-test-draft-v1:" + testId;
  var RESULT_KEY = "pebook-test-results-v1";
  var answers = {};
  var submitted = false;
  var startedAt = Date.now();
  var timerHandle = null;
  var elapsed = 0;
  var byUid = {};
  test.questions.forEach(function (q) { byUid[q.uid] = q; });

  function fmtScore(n) {
    n = Math.round(Number(n) * 10) / 10;
    return Number.isInteger(n) ? String(n) : String(n);
  }
  function pad2(n) { return n < 10 ? "0" + n : String(n); }
  function fmtTime(sec) {
    sec = Math.max(0, Math.floor(sec));
    var m = Math.floor(sec / 60), s = sec % 60;
    return pad2(m) + ":" + pad2(s);
  }
  function normAns(s) {
    return String(s == null ? "" : s)
      .replace(/\s+/g, "")
      .replace(/[，。；;、,\.．:：()（）"'“”‘’]/g, "")
      .replace(/[°度]/g, "")
      .toLowerCase();
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }
  function readStore(key, fallback) {
    try {
      var raw = localStorage.getItem(key);
      if (!raw) return fallback;
      var v = JSON.parse(raw);
      return v && typeof v === "object" ? v : fallback;
    } catch (_) { return fallback; }
  }
  function writeStore(key, value) {
    try { localStorage.setItem(key, JSON.stringify(value)); return true; } catch (_) { return false; }
  }

  var typeLabel = { "单选题": "单选题", "多选题": "多选题", "判断题": "判断题", "填空题": "填空题" };

  function render() {
    root.innerHTML = test.questions.map(function (q) {
      var options = "";
      if (q.opts && q.opts.length) {
        var inputType = q.multi ? "checkbox" : "radio";
        options = '<div class="t-opts" role="group" aria-label="选项">' + q.opts.map(function (o) {
          return '<label class="t-opt" data-opt="' + esc(o.letter) + '">' +
            '<input type="' + inputType + '" name="' + q.uid + '" value="' + esc(o.letter) + '" />' +
            '<span class="t-ol">' + esc(o.letter) + '.</span>' +
            '<span class="t-ot">' + o.html + '</span></label>';
        }).join("") + '</div>';
      } else {
        var n = Math.max(1, (q.blanks || []).length);
        var inputs = "";
        for (var i = 0; i < n; i++) {
          inputs += '<label><span>第 ' + (i + 1) + ' 空</span>' +
            '<input type="text" name="' + q.uid + '" data-blank="' + i + '" autocomplete="off" spellcheck="false" placeholder="请输入答案" /></label>';
        }
        options = '<div class="t-fill">' + inputs + '</div>';
      }
      return '<article class="t-card" id="card-' + q.uid + '" data-uid="' + q.uid + '">' +
        '<div class="t-head"><span class="t-no">' + String(q.no).padStart(3, "0") + '</span>' +
        '<span class="t-type">' + esc(typeLabel[q.type] || q.type) + '</span>' +
        '<span class="t-score">' + fmtScore(q.score) + ' 分</span>' +
        '<span class="t-status" role="status"></span></div>' +
        '<div class="t-stem">' + q.stem + '</div>' + options +
        '<div class="t-solution" hidden>' +
        '<div><span class="lbl">【标准答案】</span><span class="ts-ans">' + q.answer_html + '</span></div>' +
        '<div class="ts-exp"><span class="lbl">【解析】</span>' + q.explain_html + '</div>' +
        '</div></article>';
    }).join("");
  }

  function cardOf(uid) { return document.getElementById("card-" + uid); }

  function collect(uid) {
    var q = byUid[uid];
    var card = cardOf(uid);
    if (!card) return q && q.type === "填空题" ? [] : "";
    if (q.type === "填空题") {
      var arr = [];
      Array.prototype.forEach.call(card.querySelectorAll('.t-fill input'), function (inp) { arr.push(inp.value.trim()); });
      return arr;
    }
    if (q.multi) {
      return Array.prototype.slice.call(card.querySelectorAll('.t-opts input:checked'))
        .map(function (inp) { return inp.value; }).sort().join("");
    }
    var one = card.querySelector('.t-opts input:checked');
    return one ? one.value : "";
  }

  function isComplete(q, val) {
    if (q.type === "填空题") return Array.isArray(val) && val.length > 0 && val.every(function (x) { return x !== ""; });
    return !!val;
  }

  function updateProgress() {
    var done = 0;
    test.questions.forEach(function (q) { if (isComplete(q, collect(q.uid))) done += 1; });
    var el = document.getElementById("tt-progress");
    var bar = document.getElementById("tt-bar");
    if (el) el.textContent = submitted ? ("已交卷 · " + test.count + " 题") : ("已答 " + done + " / " + test.count);
    if (bar) bar.value = done;
    return done;
  }

  function saveDraft() {
    if (submitted) return;
    var data = {};
    test.questions.forEach(function (q) {
      var v = collect(q.uid);
      if (q.type === "填空题") { if (v.some(function (x) { return x !== ""; })) data[q.uid] = v; }
      else if (v) data[q.uid] = v;
    });
    writeStore(DRAFT_KEY, { answers: data, at: Date.now() });
  }

  function restoreDraft() {
    var draft = readStore(DRAFT_KEY, null);
    if (!draft || !draft.answers) return;
    Object.keys(draft.answers).forEach(function (uid) {
      var q = byUid[uid];
      var card = cardOf(uid);
      if (!q || !card) return;
      var val = draft.answers[uid];
      if (q.type === "填空题") {
        if (Array.isArray(val)) {
          Array.prototype.forEach.call(card.querySelectorAll('.t-fill input'), function (inp, i) {
            inp.value = val[i] == null ? "" : val[i];
          });
        }
      } else {
        Array.prototype.forEach.call(card.querySelectorAll('.t-opts input'), function (inp) {
          inp.checked = String(val).indexOf(inp.value) !== -1;
        });
      }
    });
  }

  function syncWrong(results) {
    if (!window.StudyState) return;
    try {
      var att = window.StudyState.read("pebook-quiz-v1", {});
      var now = Date.now();
      results.forEach(function (r) {
        if (!r.correct) att[r.q.cid] = { wrong: true, selected: -1, at: now };
        else if (att[r.q.cid] && att[r.q.cid].wrong) delete att[r.q.cid];
      });
      window.StudyState.write("pebook-quiz-v1", att);
    } catch (_) {}
  }

  function gradeAll() {
    var total = 0, correctCount = 0, unanswered = 0;
    var results = test.questions.map(function (q) {
      var val = collect(q.uid);
      var attempted = isComplete(q, val);
      if (!attempted) unanswered += 1;
      var correct = false;
      if (q.type === "填空题") {
        correct = q.blanks.length > 0 && Array.isArray(val) &&
          q.blanks.every(function (a, i) { return normAns(a) === normAns(val[i]); });
      } else if (q.multi) {
        var a = String(val || "").split("").sort().join("");
        var b = String(q.answer || "").split("").sort().join("");
        correct = !!a && a === b;
      } else {
        correct = !!val && val === q.answer;
      }
      if (correct) { total += q.score; correctCount += 1; }
      return { q: q, val: val, attempted: attempted, correct: correct };
    });
    total = Math.round(total * 10) / 10;
    return { results: results, score: total, correctCount: correctCount, unanswered: unanswered };
  }

  function showResult(grade) {
    var pct = test.total_score ? (grade.score / test.total_score * 100) : 0;
    var banner = document.getElementById("test-result");
    if (!banner) return;
    var hist = readStore(RESULT_KEY, {});
    var prevBest = hist[testId] && typeof hist[testId].best === "number" ? hist[testId].best : null;
    var best = prevBest === null ? grade.score : Math.max(prevBest, grade.score);
    hist[testId] = { best: best, last: grade.score, correct: grade.correctCount, count: test.count, elapsed: elapsed, at: Date.now() };
    writeStore(RESULT_KEY, hist);
    banner.className = "test-result " + (pct >= 60 ? "pass" : "fail");
    banner.innerHTML =
      '<h2>' + (pct >= 60 ? "测试完成 · 通过" : "测试完成 · 未及格") + '</h2>' +
      '<div class="tr-score">' + fmtScore(grade.score) + '<span>/ ' + fmtScore(test.total_score) + ' 分</span></div>' +
      '<div class="tr-sub">答对 ' + grade.correctCount + ' / ' + test.count + ' 题' +
      (grade.unanswered ? ' · 未作答 ' + grade.unanswered + ' 题' : '') +
      ' · 用时 ' + fmtTime(elapsed) + ' · 正确率 ' + pct.toFixed(1) + '%' +
      (prevBest !== null ? ' · 历史最佳 ' + fmtScore(best) + ' 分' : '') + '</div>' +
      '<div class="tr-actions">' +
      '<button type="button" class="btn primary" id="tr-retry">重新测试</button>' +
      '<a class="btn" href="review.html">去错题复习</a>' +
      '<a class="btn" href="' + (testId === "test-1" ? "test-2.html" : "test-1.html") + '">' +
      (testId === "test-1" ? "换做综合练习2" : "换做综合练习1") + '</a>' +
      '<a class="btn" href="index.html">返回学习首页</a></div>';
    banner.hidden = false;
    var retry = document.getElementById("tr-retry");
    if (retry) retry.addEventListener("click", resetTest);
  }

  function applyGradeUI(grade) {
    grade.results.forEach(function (r) {
      var q = r.q;
      var card = cardOf(q.uid);
      if (!card) return;
      card.classList.add("done", r.correct ? "correct" : "wrong");
      var st = card.querySelector(".t-status");
      if (st) st.textContent = r.correct ? "✓ 正确" : (r.attempted ? "✗ 错误" : "✗ 未作答");
      Array.prototype.forEach.call(card.querySelectorAll("input"), function (inp) { inp.disabled = true; });
      if (q.type === "填空题") {
        Array.prototype.forEach.call(card.querySelectorAll(".t-fill input"), function (inp, i) {
          var ok = normAns(inp.value) === normAns(q.blanks[i]);
          inp.classList.add(ok ? "is-correct" : "is-wrong");
        });
      } else {
        var correctSet = String(q.answer || "").split("");
        var picked = r.q.multi ? String(r.val || "").split("") : (r.val ? [r.val] : []);
        Array.prototype.forEach.call(card.querySelectorAll(".t-opt"), function (lab, i) {
          var letter = lab.getAttribute("data-opt");
          var inp = lab.querySelector("input");
          if (correctSet.indexOf(letter) !== -1) lab.classList.add("is-correct");
          else if (inp && inp.checked) lab.classList.add("is-wrong");
        });
      }
      var sol = card.querySelector(".t-solution");
      if (sol) sol.hidden = false;
    });
  }

  function submit() {
    if (submitted) return;
    submitted = true;
    elapsed = Math.floor((Date.now() - startedAt) / 1000);
    if (timerHandle) clearInterval(timerHandle);
    var grade = gradeAll();
    applyGradeUI(grade);
    showResult(grade);
    syncWrong(grade.results);
    try { localStorage.removeItem(DRAFT_KEY); } catch (_) {}
    var btn = document.getElementById("tt-submit");
    if (btn) { btn.disabled = true; btn.textContent = "已交卷"; }
    var reset = document.getElementById("tt-reset");
    if (reset) reset.hidden = false;
    updateProgress();
    var timer = document.getElementById("tt-timer");
    if (timer) timer.textContent = fmtTime(elapsed);
    try { document.getElementById("test-result").scrollIntoView({ behavior: "smooth", block: "start" }); } catch (_) {}
  }

  function resetTest() {
    try { localStorage.removeItem(DRAFT_KEY); } catch (_) {}
    location.reload();
  }

  function tick() {
    if (submitted) return;
    elapsed = Math.floor((Date.now() - startedAt) / 1000);
    var el = document.getElementById("tt-timer");
    if (el) el.textContent = fmtTime(elapsed);
  }

  render();
  restoreDraft();
  updateProgress();

  root.addEventListener("change", function (e) {
    if (submitted) return;
    if (e.target && e.target.name) {
      saveDraft();
      updateProgress();
    }
  });
  root.addEventListener("input", function (e) {
    if (submitted) return;
    if (e.target && e.target.type === "text") {
      saveDraft();
      updateProgress();
    }
  });

  var submitBtn = document.getElementById("tt-submit");
  if (submitBtn) submitBtn.addEventListener("click", function () {
    var unanswered = test.questions.filter(function (q) { return !isComplete(q, collect(q.uid)); }).length;
    if (unanswered > 0 && !window.confirm("还有 " + unanswered + " 题未作答，确定交卷吗？")) return;
    submit();
  });
  var resetBtn = document.getElementById("tt-reset");
  if (resetBtn) resetBtn.addEventListener("click", resetTest);

  timerHandle = setInterval(tick, 1000);
  tick();
})();