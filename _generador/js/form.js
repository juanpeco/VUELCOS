/* Formulario de contacto VUELCOS (Web3Forms). Configuración en atributos data- del <form>. */
(function () {
  var form = document.getElementById("form");
  if (!form) return;
  var WF_KEY = form.getAttribute("data-wf-key") || "";
  var CONTACT_EMAIL = form.getAttribute("data-email") || "";
  var steps = Array.prototype.slice.call(form.querySelectorAll("fieldset[data-step]"));
  var bars = form.querySelectorAll(".progress i");
  var stepno = document.getElementById("stepno");
  var next = document.getElementById("next"), back = document.getElementById("back");
  var result = document.getElementById("result"), summary = document.getElementById("summary");
  var note = document.getElementById("result-note"), copied = document.getElementById("copied");
  var cur = 0;

  var mailLine = document.getElementById("mail-line");
  if (mailLine && CONTACT_EMAIL) { mailLine.hidden = false; mailLine.textContent = "También puedes escribir a " + CONTACT_EMAIL; }

  function show(i) {
    cur = i;
    steps.forEach(function (s, k) { s.hidden = k !== i; });
    bars.forEach(function (b, k) { b.className = k <= i ? "on" : ""; });
    stepno.textContent = "Paso " + (i + 1) + " de 3";
    back.hidden = i === 0;
    next.textContent = i === 2 ? "Enviar solicitud" : "Siguiente";
  }
  // Contacto válido: correo con forma usuario@dominio.tld, o teléfono de 9 a 15 cifras (admite +, espacios, puntos, guiones y paréntesis).
  function esCorreo(v) { return /^[^@\s]+@[^@\s.]+(\.[^@\s.]+)*\.[^@\s.]{2,}$/.test(v); }
  function esTelefono(v) { if (!/^\+?[\d\s().-]+$/.test(v)) return false; var n = v.replace(/\D/g, "").length; return n >= 9 && n <= 15; }
  function val(id) { return (document.getElementById(id).value || "").trim(); }
  function setErr(n, t, field) {
    document.getElementById("err" + n).textContent = t;
    if (field) { field.setAttribute("aria-invalid", t ? "true" : "false"); if (t) field.focus(); }
    return !t;
  }
  function clearInvalid() { Array.prototype.forEach.call(form.querySelectorAll("[aria-invalid]"), function (e) { e.removeAttribute("aria-invalid"); }); }

  function validate(i) {
    clearInvalid();
    if (i === 0) {
      var first = form.querySelector('input[name="tipo"]');
      return setErr(1, form.querySelector('input[name="tipo"]:checked') ? "" : "Elige el tipo de proyecto que más se parezca.", form.querySelector('input[name="tipo"]:checked') ? null : first);
    }
    if (i === 1) {
      var okd = val("detalle").length >= 10;
      return setErr(2, okd ? "" : "Escribe al menos una frase sobre tu negocio y lo que necesitas.", okd ? null : document.getElementById("detalle"));
    }
    if (!val("nombre")) return setErr(3, "Escribe tu nombre.", document.getElementById("nombre"));
    if (!val("dato")) return setErr(3, "Indica un correo o un teléfono para responderte.", document.getElementById("dato"));
    var c = val("dato"), okc = esCorreo(c) || esTelefono(c);
    return setErr(3, okc ? "" : "Escribe un correo válido (nombre@dominio.es) o un teléfono de 9 a 15 cifras.", okc ? null : document.getElementById("dato"));
  }

  var DTO_FIN = new Date("2027-04-01T00:00:00+02:00");
  var dtoCaducado = new Date() >= DTO_FIN;
  var dtoBloque = document.getElementById("dto-bloque");
  function tipoActual() { var c = form.querySelector('input[name="tipo"]:checked'); return c ? c.value : ""; }
  function esPresupuestos() { return tipoActual() === "Solicitudes de presupuesto"; }
  function refreshDto() { if (dtoBloque) dtoBloque.style.display = (dtoCaducado || esPresupuestos()) ? "none" : ""; }
  refreshDto();
  Array.prototype.forEach.call(form.querySelectorAll('input[name="tipo"]'), function (r) { r.addEventListener("change", refreshDto); });
  function dtoTxt() {
    if (dtoCaducado || esPresupuestos()) return "ninguno";
    var p = document.getElementById("dto-pago").checked, c = document.getElementById("dto-caso").checked;
    if (p && c) return "20 % (pago del 100 % al aceptar y autorización como caso real)";
    if (c) return "15 % (autorizo enseñar mi web como caso real)";
    if (p) return "10 % (pago del 100 % al aceptar la propuesta)";
    return "ninguno";
  }

  next.addEventListener("click", function () {
    if (!validate(cur)) return;
    if (cur < 2) { show(cur + 1); var f = steps[cur].querySelector("input,textarea,select"); if (f && cur === 1) f.focus(); return; }
    var tipo = tipoActual();
    var txt = "Hola, quiero pedir presupuesto.\n\n" +
      "Tipo de proyecto: " + tipo + "\n" +
      "Empresa o actividad: " + (val("empresa") || "no indicada") + "\n" +
      "Para cuándo: " + val("plazo") + "\n" +
      "Mi negocio y lo que necesito: " + val("detalle") + "\n" +
      "Descuento que solicito: " + dtoTxt() + "\n\n" +
      "Nombre: " + val("nombre") + "\n" +
      "Contacto: " + val("dato");
    if (!document.getElementById("consent").checked) { setErr(3, "Marca la casilla de la política de privacidad para poder enviar el mensaje.", document.getElementById("consent")); return; }
    if (document.getElementById("botcheck").checked) return;
    var payload = { access_key: WF_KEY, subject: "Nuevo contacto desde la web VUELCOS", from_name: "Web VUELCOS", name: val("nombre"), message: txt, botcheck: "" };
    if (esCorreo(val("dato"))) payload.email = val("dato");
    next.disabled = true; next.textContent = "Enviando…";
    var done = function (ok) {
      next.disabled = false;
      summary.textContent = txt;
      document.getElementById("copy").hidden = ok;
      document.querySelector("#result h3").textContent = ok ? "Mensaje enviado" : "No se ha podido enviar";
      note.textContent = ok
        ? "Mensaje enviado. Te responderemos lo antes posible. Esta es la copia de lo que has enviado."
        : "No se ha podido enviar el mensaje. Copia el texto y escríbenos a " + CONTACT_EMAIL + ".";
      steps.forEach(function (s) { s.hidden = true; });
      form.querySelector(".form-nav").hidden = true;
      form.querySelector(".progress").hidden = true;
      stepno.hidden = true;
      result.hidden = false;
      result.setAttribute("tabindex", "-1"); result.focus();
    };
    fetch("https://api.web3forms.com/submit", { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(payload) })
      .then(function (r) { return r.json(); })
      .then(function (d) { done(!!(d && d.success)); })
      .catch(function () { done(false); });
  });
  back.addEventListener("click", function () { if (cur > 0) show(cur - 1); });

  document.getElementById("copy").addEventListener("click", function () {
    copied.textContent = "";
    try {
      navigator.clipboard.writeText(summary.textContent).then(
        function () { copied.textContent = "Mensaje copiado."; },
        function () { copied.textContent = "No se pudo copiar. Selecciona el texto y cópialo a mano."; }
      );
    } catch (e) { copied.textContent = "No se pudo copiar. Selecciona el texto y cópialo a mano."; }
  });
  document.getElementById("restart").addEventListener("click", function () {
    form.reset(); clearInvalid();
    result.hidden = true; copied.textContent = "";
    form.querySelector(".form-nav").hidden = false;
    form.querySelector(".progress").hidden = false;
    stepno.hidden = false;
    [1, 2, 3].forEach(function (n) { setErr(n, ""); });
    refreshDto(); show(0);
  });
  form.addEventListener("submit", function (e) { e.preventDefault(); });
  show(0);
})();
