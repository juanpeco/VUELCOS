/* VUELCOS: menú móvil. Sin JavaScript el menú queda visible y funciona igual. */
(function () {
  var t = document.querySelector(".nav-toggle"), n = document.getElementById("nav");
  if (!t || !n) return;
  function set(open) {
    n.classList.toggle("open", open);
    t.setAttribute("aria-expanded", open ? "true" : "false");
    t.querySelector(".lbl").textContent = open ? "Cerrar" : "Menú";
  }
  t.addEventListener("click", function () { set(!n.classList.contains("open")); });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && n.classList.contains("open")) { set(false); t.focus(); }
  });
  n.addEventListener("click", function (e) { if (e.target.closest("a")) set(false); });
})();
