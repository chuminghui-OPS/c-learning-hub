(function () {
  "use strict";
  var store = window.StudyState;
  var lessons = window.SEARCH_INDEX || [];
  var progress = store.read("edbook-progress-v1", {});
  var attempts = store.read("edbook-quiz-v1", {});
  var last = store.read("edbook-last-v1", {});
  var current = document.querySelector(".mark-done[data-lesson]");
  if (current) store.write("edbook-last-v1", { id: current.dataset.lesson });

  function text(id, value) {
    var el = document.getElementById(id);
    if (el) el.textContent = value;
  }
  function node(tag, value, className) {
    var el = document.createElement(tag);
    if (value) el.textContent = value;
    if (className) el.className = className;
    return el;
  }
  function wrongCount(map) {
    return Object.keys(map).filter(function (k) { return map[k] && map[k].wrong === true; }).length;
  }

  function renderHome() {
    if (!document.getElementById("home-completed")) return;
    progress = store.read("edbook-progress-v1", {});
    attempts = store.read("edbook-quiz-v1", {});
    last = store.read("edbook-last-v1", {});
    var done = lessons.filter(function (l) { return progress[l.id] === true; }).length;
    text("home-completed", done + " / " + lessons.length);
    var meter = document.getElementById("home-progress");
    if (meter) { meter.max = lessons.length; meter.value = done; }
    text("home-percent", Math.round((done / Math.max(lessons.length, 1)) * 100) + "%");
    text("home-review", wrongCount(attempts));
    var resume = document.getElementById("resume-link");
    if (resume) {
      var next = store.nextLesson(lessons, progress, last.id);
      if (next) {
        resume.href = next.href;
        resume.textContent = (done === lessons.length ? "回顾第 " : (last.id || done ? "继续学习 · " : "开始学习 · ")) + next.num;
        text("resume-caption", "下一个知识点：" + next.id + " · " + next.title + "，共 " + next.count + " 题");
      }
      document.querySelectorAll("[data-course-status]").forEach(function (el) {
        el.textContent = progress[el.dataset.courseStatus] === true ? "已完成" : "";
      });
      var hide = document.getElementById("hide-completed");
      function applyHide() {
        var checked = hide.checked;
        document.querySelectorAll("[data-course-row]").forEach(function (el) {
          el.hidden = checked && progress[el.dataset.courseRow] === true;
        });
        var allDone = document.getElementById("all-done");
        if (allDone) allDone.hidden = !(checked && done === lessons.length);
      }
      hide.onchange = applyHide;
      applyHide();
    }
  }

  /* 错题复习页 */
  var review = document.getElementById("review-list");
  var scope = document.getElementById("review-scope");
  var chapSel = document.getElementById("review-chapter");
  var typeSel = document.getElementById("review-type");

  function currentWrong() {
    var map = store.read("edbook-quiz-v1", {});
    return Object.keys(map).filter(function (k) { return map[k] && map[k].wrong === true; });
  }

  function renderReview() {
    if (!review) return;
    var bank = window.QUESTION_BANK || { questions: {}, order: [], total: 0 };
    var wrongSet = {};
    if (scope.value === "wrong") {
      currentWrong().forEach(function (id) { wrongSet[id] = true; });
    }
    var items = (bank.order || []).filter(function (id) {
      var q = bank.questions[id];
      if (!q) return false;
      if (scope.value === "wrong" && !wrongSet[id]) return false;
      if (chapSel.value && q.chapter !== chapSel.value) return false;
      if (typeSel.value && q.type !== typeSel.value) return false;
      return true;
    });

    review.innerHTML = "";
    if (!items.length) {
      var noneWrong = scope.value === "wrong" && currentWrong().length === 0;
      review.appendChild(node("h2", scope.value === "wrong" ? (noneWrong ? "暂时没有待复习的题目" : "没有符合筛选条件的待复习题目") : "没有符合筛选条件的题目"));
      if (scope.value === "wrong") {
        review.appendChild(node("p", "在知识点页面里点「我做错了」，或在选择题里选错，题目会自动进入这里；之后点「我做对了」就会移出。"));
        var allBtn = node("button", "显示全部 " + (bank.total || 0) + " 题", "btn");
        allBtn.type = "button";
        allBtn.addEventListener("click", function () {
          scope.value = "all";
          chapSel.value = "";
          typeSel.value = "";
          renderReview();
        });
        review.appendChild(allBtn);
      } else {
        review.appendChild(node("p", "换一个章节或题型筛选再试试。"));
      }
    } else {
      var wrap = node("div", "", "review-cards");
      wrap.innerHTML = items.map(function (id) {
        return bank.questions[id].card.replace(/\{\{P\}\}/g, "");
      }).join("");
      review.appendChild(wrap);
      if (window.Questions && window.Questions.sync) window.Questions.sync();
    }
    text("review-count", scope.value === "wrong" ? "待复习 " + items.length + " 题" : "共 " + items.length + " 题");
  }

  function updateReviewCount() {
    if (!review) return;
    if (scope.value === "wrong") {
      var n = currentWrong().length;
      text("review-count", "待复习 " + n + " 题");
    }
  }

  if (review) {
    scope.addEventListener("change", renderReview);
    chapSel.addEventListener("change", renderReview);
    typeSel.addEventListener("change", renderReview);
    renderReview();
  }

  renderHome();
  window.addEventListener("edbook-state-change", function () {
    renderHome();
    updateReviewCount();
  });
})();