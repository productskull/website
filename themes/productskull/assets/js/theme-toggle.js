/* Product Skull theme toggle
   Reads / writes data-theme on <html> and persists to localStorage.
   The no-flash init happens in partials/theme-init.html (inline, before paint). */

(function () {
  var btn = document.getElementById("theme-toggle");
  if (!btn) return;

  function getTheme() {
    return document.documentElement.dataset.theme || "auto";
  }

  function setTheme(theme) {
    if (theme === "dark") {
      document.documentElement.dataset.theme = "dark";
      localStorage.setItem("theme", "dark");
    } else if (theme === "light") {
      document.documentElement.dataset.theme = "light";
      localStorage.setItem("theme", "light");
    } else {
      delete document.documentElement.dataset.theme;
      localStorage.removeItem("theme");
    }
    updateBtn();
  }

  function systemPrefersDark() {
    return window.matchMedia("(prefers-color-scheme: dark)").matches;
  }

  function effectiveTheme() {
    var t = getTheme();
    if (t === "auto") return systemPrefersDark() ? "dark" : "light";
    return t;
  }

  function updateBtn() {
    var effective = effectiveTheme();
    if (effective === "dark") {
      btn.textContent = "Light";
      btn.setAttribute("aria-label", "Switch to light mode");
      btn.setAttribute("title", "Switch to light mode");
    } else {
      btn.textContent = "Dark";
      btn.setAttribute("aria-label", "Switch to dark mode");
      btn.setAttribute("title", "Switch to dark mode");
    }
  }

  btn.addEventListener("click", function () {
    var effective = effectiveTheme();
    setTheme(effective === "dark" ? "light" : "dark");
  });

  /* Keep in sync if OS setting changes while page is open */
  window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", function () {
    if (!localStorage.getItem("theme")) updateBtn();
  });

  updateBtn();
})();
