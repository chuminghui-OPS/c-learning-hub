/* Multi-page book behavior: theme, sidebar, search, progress, mark-done */
(function () {
  "use strict";

  var PROGRESS_KEY = "edbook-progress-v1";
  var THEME_KEY = "edbook-theme";

  function $(sel, root) {
    return (root || document).querySelector(sel);
  }
  function $all(sel, root) {
    return Array.prototype.slice.call((root || document).querySelectorAll(sel));
  }

  function loadProgress() {
    return StudyState.read(PROGRESS_KEY, {});
  }
  function saveProgress(p) {
    if (!StudyState.write(PROGRESS_KEY, p)) {
      var el = $("#side-progress");
      if (el) el.textContent = "浏览器未允许保存，进度未写入";
      return false;
    }
    return true;
  }

  function isChapterPath() {
    return /\/chapters\//.test(location.pathname) || /chapters\//.test(location.pathname);
  }
  function prefix() {
    return isChapterPath() ? "../" : "";
  }

  /* theme */
  function initTheme() {
    var saved;
    try { saved = localStorage.getItem(THEME_KEY); } catch (_) {}
    if (saved === "dark" || saved === "light") {
      document.documentElement.setAttribute("data-theme", saved);
    }
    var btn = $("#btn-theme");
    if (btn) {
      btn.addEventListener("click", function () {
        var cur =
          document.documentElement.getAttribute("data-theme") === "dark"
            ? "light"
            : "dark";
        document.documentElement.setAttribute("data-theme", cur);
        try { localStorage.setItem(THEME_KEY, cur); } catch (_) {}
      });
    }
  }

  /* sidebar mobile */
  function closeSidebar() {
    var sb = $("#sidebar");
    var bd = $("#backdrop");
    if (sb) sb.classList.remove("open");
    if (bd) bd.hidden = true;
    var menu = $("#btn-menu");
    if (menu) menu.setAttribute("aria-expanded", "false");
    if (sb && window.matchMedia("(max-width: 900px)").matches) sb.inert = true;
  }
  function openSidebar() {
    var sb = $("#sidebar");
    var bd = $("#backdrop");
    if (sb) sb.classList.add("open");
    if (bd) bd.hidden = false;
    if (sb) sb.inert = false;
    var menu = $("#btn-menu");
    if (menu) menu.setAttribute("aria-expanded", "true");
    var first = sb && sb.querySelector("a");
    if (first) first.focus();
  }
  function initSidebar() {
    var menu = $("#btn-menu");
    var bd = $("#backdrop");
    if (menu) {
      menu.addEventListener("click", function () {
        var sb = $("#sidebar");
        if (sb && sb.classList.contains("open")) closeSidebar();
        else openSidebar();
      });
    }
    if (bd) bd.addEventListener("click", closeSidebar);
    function syncSidebar() {
      var sb = $("#sidebar");
      if (!sb) return;
      if (!window.matchMedia("(max-width: 900px)").matches) { closeSidebar(); sb.inert = false; }
      else sb.inert = !sb.classList.contains("open");
    }
    syncSidebar();
    window.addEventListener("resize", syncSidebar);
    document.addEventListener("keydown", function (event) {
      var sb = $("#sidebar");
      if (!sb || !sb.classList.contains("open")) return;
      if (event.key === "Escape") { closeSidebar(); menu.focus(); }
      if (event.key === "Tab" && window.matchMedia("(max-width: 900px)").matches) {
        var links = $all("a", sb), first = links[0], last = links[links.length - 1];
        if (event.shiftKey && document.activeElement === first) { event.preventDefault(); last.focus(); }
        else if (!event.shiftKey && document.activeElement === last) { event.preventDefault(); first.focus(); }
      }
    });
    $all(".book-sidebar a").forEach(function (a) {
      a.addEventListener("click", function () {
        if (window.matchMedia("(max-width: 900px)").matches) closeSidebar();
      });
    });
  }

  /* progress UI */
  function updateProgressUI() {
    var p = loadProgress();
    var index = window.SEARCH_INDEX || [];
    var ids = index.filter(function (l) { return p[l.id] === true; });
    var total = index.length || 37;
    var pct = Math.round((ids.length / total) * 100);
    var el = $("#side-progress");
    if (el) el.textContent = pct + "% · " + ids.length + "/" + total + " 知识点完成";
    $all(".ch-link[data-lesson]").forEach(function (a) {
      var id = a.getAttribute("data-lesson");
      a.classList.toggle("done", p[id] === true);
    });
    $all(".mark-done[data-lesson]").forEach(function (btn) {
      var id = btn.getAttribute("data-lesson");
      btn.classList.toggle("done", p[id] === true);
      btn.setAttribute("aria-pressed", String(p[id] === true));
      btn.textContent = p[id] === true ? "已完成本知识点 ✓" : "标记为已完成";
    });
  }

  function initMarkDone() {
    $all(".mark-done[data-lesson]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var id = btn.getAttribute("data-lesson");
        var p = loadProgress();
        if (p[id] === true) {
          delete p[id];
        } else {
          p[id] = true;
        }
        if (saveProgress(p)) updateProgressUI();
        else {
          updateProgressUI();
          btn.textContent = "保存失败，重试";
        }
      });
    });
  }

  /* search — resolve paths relative to current page */
  function searchHref(href) {
    return prefix() + href;
  }

  function initSearch() {
    var input = $("#search-input");
    var box = $("#search-results");
    if (!input || !box) return;

    function hide() {
      box.hidden = true;
      box.innerHTML = "";
    }

    function escapeHtml(s) {
      return String(s).replace(/[&<>"']/g, function (c) {
        return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
      });
    }

    input.addEventListener("input", function () {
      var q = input.value.trim().toLowerCase();
      if (!q) {
        hide();
        return;
      }
      var index = (window.SEARCH_INDEX || []).concat(window.QUESTION_INDEX || []);
      var hits = index.filter(function (item) {
        var blob =
          (item.title + " " + item.num + " " + item.module + " " + (item.goals || []).join(" ") + " " + (item.text || ""))
            .toLowerCase();
        return blob.indexOf(q) !== -1;
      }).slice(0, 10);
      box.hidden = false;
      if (!hits.length) {
        box.innerHTML = '<div class="search-item">没有匹配</div>';
        return;
      }
      box.innerHTML = hits
        .map(function (item) {
          return (
            '<a class="search-item" href="' +
            escapeHtml(searchHref(item.href)) +
            '"><span class="sm">' +
            escapeHtml(item.module) +
            "</span>" +
            escapeHtml(item.num) +
            " · " +
            escapeHtml(item.title) +
            "</a>"
          );
        })
        .join("");
    });

    document.addEventListener("pointerdown", function (e) {
      var wrap = e.target.closest ? e.target.closest(".search-wrap") : null;
      if (!wrap) hide();
    });
    input.addEventListener("keydown", function (e) {
      if (e.key === "Escape") hide();
      if (e.key === "ArrowDown" && !box.hidden) {
        var link = box.querySelector("a");
        if (link) { e.preventDefault(); link.focus(); }
      }
    });
    box.addEventListener("keydown", function (e) {
      if (e.key === "Escape") { hide(); input.focus(); }
    });
  }

  function loadSearchIndex() {
    if (window.SEARCH_INDEX) return;
    var s = document.createElement("script");
    s.src = prefix() + "js/search-index.js";
    document.head.appendChild(s);
  }

  window.addEventListener("edbook-state-change", updateProgressUI);

  function init() {
    initTheme();
    initSidebar();
    loadSearchIndex();
    initSearch();
    initMarkDone();
    updateProgressUI();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();