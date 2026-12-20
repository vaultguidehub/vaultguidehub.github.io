/* Vault Guide Hub: menu and contact page helper. No tracking, no cookies. */
(function () {
  "use strict";
  document.documentElement.classList.remove("no-js");
  var btn = document.querySelector(".menu"), nav = document.querySelector(".nav");
  if (btn && nav) {
    var set = function (open) {
      nav.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", String(open));
    };
    btn.addEventListener("click", function () { set(!nav.classList.contains("open")); });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("open")) { set(false); btn.focus(); }
    });
    document.addEventListener("click", function (e) {
      if (!nav.contains(e.target) && !btn.contains(e.target)) set(false);
    });
  }

  /* Contact page: builds text locally. Nothing is sent from this page. */
  var form = document.getElementById("builder");
  if (!form) return;
  var page = document.getElementById("fb-page"), text = document.getElementById("fb-text"),
      type = document.getElementById("fb-type"), status = document.getElementById("fb-status"),
      warn = document.getElementById("fb-warn");
  try {
    var ref = document.referrer && new URL(document.referrer);
    if (ref && ref.host === location.host && !/contact\.html$/.test(ref.pathname)) page.value = ref.origin + ref.pathname;
  } catch (err) { /* no referrer available */ }
  text.addEventListener("input", function () {
    var risky = /(pass(word|code)?|pin|code)\s*(is|:|=)\s*\S+/i.test(text.value) || /\b\d{13,19}\b/.test(text.value);
    warn.hidden = !risky;
  });
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (!text.value.trim()) { status.textContent = "Please describe the issue first."; text.focus(); return; }
    var msg = "Type: " + type.value + "\nPage: " + (page.value || "not given") + "\n\n" + text.value.trim();
    var done = function () { status.textContent = "Copied. Now open the feedback board and paste it."; };
    var manual = function () {
      text.value = msg; text.focus(); text.select();
      status.textContent = "Press Ctrl+C or Command+C to copy the selected text.";
    };
    if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(msg).then(done, manual);
    else manual();
  });
})();
