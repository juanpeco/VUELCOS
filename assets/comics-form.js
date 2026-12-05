/* Formulario de encargo de VUELCOS COMICS. Sin dependencias. Las fotos no se guardan en el navegador: solo se envían al pulsar el botón final. */
(function () {
  "use strict";
  var CFG = window.COMICS_CFG;
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var form = $("#encargo"); if (!form) return;
  var T0 = Date.now();
  var steps = $$(".paso", form), cur = 0, dirty = false, sending = false;
  var protas = [];   // {el, files:[File]}
  var refs = [];     // File[]
  var product = null;

  var uid = 0;
  function labelize(root) { // enlaza cada etiqueta con su campo (accesibilidad) en las plantillas repetidas
    $$(".field", root).forEach(function (f) {
      var l = $("label", f), i = $("input:not([type=file]), textarea, select", f) || $("button", f);
      if (l && i && !i.id) { i.id = "f" + (++uid); l.setAttribute("for", i.id); }
    });
    $$(".check", root).forEach(function (f) { var l = $("label", f), i = $("input", f); if (l && i) { i.id = "f" + (++uid); l.setAttribute("for", i.id); } });
    $$(".tipo label", root).forEach(function (l) { /* radios dentro de su etiqueta: ya accesibles */ });
  }
  function cl(el, c, on) { el.classList.toggle(c, on); }
  function txt(tag, cls, t) { var e = document.createElement(tag); if (cls) e.className = cls; if (t !== undefined) e.textContent = t; return e; }
  function prod() { return CFG.productos.filter(function (p) { return p.id === product; })[0]; }
  function val(root, name) { var e = $('[name="' + name + '"]', root); return e ? e.value.trim() : ""; }

  // ---------- navegación ----------
  function show(n, focus) {
    cur = n;
    steps.forEach(function (s, i) { s.hidden = i !== n; });
    $$(".progress i").forEach(function (b, i) { cl(b, "on", i <= n); });
    $("#stepno").textContent = "Paso " + (n + 1) + " de " + steps.length + " · " + steps[n].getAttribute("data-titulo");
    $("#prev").hidden = n === 0; $("#next").hidden = n === steps.length - 1; $("#send").hidden = n !== steps.length - 1;
    $("#skipbar").hidden = !(steps[n].hasAttribute("data-opcional"));
    if (n === steps.length - 1) renderSummary();
    if (focus !== false) { var h = $("legend", steps[n]); if (h) { h.setAttribute("tabindex", "-1"); h.focus({ preventScroll: true }); } window.scrollTo({ top: form.getBoundingClientRect().top + window.pageYOffset - 80, behavior: "smooth" }); }
  }
  function err(msg, el) { var b = $("#err"); b.textContent = msg || ""; if (msg && el && el.focus) el.focus(); }
  function mark() { dirty = true; }
  form.addEventListener("input", mark);

  // ---------- validación por paso ----------
  function validate(n) {
    err("");
    var s = steps[n];
    if (n === 0) {
      var nm = $("#c_nombre"), em = $("#c_email"), pa = $("#c_pais");
      if (nm.value.trim().length < 2) { err("Escribe tu nombre.", nm); return false; }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(em.value.trim())) { err("Revisa el correo electrónico: parece incompleto.", em); return false; }
      if (!pa.value.trim()) { err("Indica tu país.", pa); return false; }
    }
    if (n === 1 && !product) { err("Elige una modalidad para continuar."); return false; }
    if (n === 2) {
      if (!protas.length) { err("Añade al menos un protagonista."); return false; }
      for (var i = 0; i < protas.length; i++) {
        var p = protas[i];
        if (!val(p.el, "nombre")) { err("Falta el nombre del protagonista " + (i + 1) + ".", $('[name="nombre"]', p.el)); return false; }
        if (!p.files.length) { err("Añade al menos una foto de " + val(p.el, "nombre") + ".", $(".addfoto", p.el)); return false; }
      }
    }
    if (n === 3) {
      if (!(val(s, "descripcion") || val(s, "libre") || val(s, "inicio"))) { err("Cuéntanos algo de tu historia en cualquiera de los campos.", $('[name="libre"]', s)); return false; }
    }
    if (n === 5 && !$('input[name="estilo"]:checked', s)) { err("Elige un estilo visual."); return false; }
    return true;
  }
  $("#next").addEventListener("click", function () { if (validate(cur)) show(cur + 1); });
  $("#prev").addEventListener("click", function () { err(""); show(cur - 1); });
  $("#skip").addEventListener("click", function () { show(cur + 1); });

  // ---------- paso 2: producto ----------
  $$('input[name="producto"]').forEach(function (r) {
    r.addEventListener("change", function () {
      product = r.value; var p = prod();
      $$(".prodcard").forEach(function (c) { cl(c, "sel", $("input", c).checked); });
      $("#maxprot").textContent = p.protagonistas_max;
      while (protas.length > p.protagonistas_max) removeProta(protas.length - 1);
      updateAddProta();
    });
  });

  // ---------- paso 3: protagonistas ----------
  function updateAddProta() {
    var p = prod(), full = p && protas.length >= p.protagonistas_max;
    $("#addprota").disabled = !p || full;
    $("#protahelp").textContent = !p ? "Primero elige una modalidad en el paso anterior." : (full ? "Has llegado al máximo de esta modalidad (" + p.protagonistas_max + ")." : "Puedes añadir hasta " + p.protagonistas_max + " protagonistas.");
  }
  function addProta() {
    var p = prod(); if (!p || protas.length >= p.protagonistas_max) return;
    var el = $("#tpl-prota").content.firstElementChild.cloneNode(true);
    var obj = { el: el, files: [] };
    protas.push(obj); labelize(el);
    $("#protas").appendChild(el);
    renumber();
    var inp = $('input[type="file"]', el);
    $(".addfoto", el).addEventListener("click", function () { inp.click(); });
    inp.addEventListener("change", function () { addFiles(obj.files, inp.files, CFG.limites.fotos_por_protagonista, $(".thumbs", el), el); inp.value = ""; });
    $(".quitar", el).addEventListener("click", function () { removeProta(protas.indexOf(obj)); });
    $$('input[name^="tipo"]', el).forEach(function (r) { r.addEventListener("change", function () { $(".solo-persona", el).hidden = r.value === "mascota" && r.checked; }); });
    updateAddProta(); mark();
    $('[name="nombre"]', el).focus();
  }
  function removeProta(i) { var o = protas.splice(i, 1)[0]; o.el.remove(); renumber(); updateAddProta(); }
  function renumber() { protas.forEach(function (o, i) { $(".num", o.el).textContent = "Protagonista " + (i + 1); $$('input[type="radio"]', o.el).forEach(function (r) { r.name = "tipo" + i; }); }); }
  $("#addprota").addEventListener("click", addProta);

  // ---------- fotos: lista, vista previa, reducción de tamaño ----------
  function addFiles(list, fileList, max, thumbsEl, scope) {
    var msg = $(".fmsg", scope || form); msg.textContent = "";
    Array.prototype.forEach.call(fileList, function (f) {
      if (list.length >= max) { msg.textContent = "Máximo " + max + " fotos aquí."; return; }
      if (!/^image\/(jpeg|png|webp|heic|heif)$/i.test(f.type) && !/\.(jpe?g|png|webp|heic|heif)$/i.test(f.name)) { msg.textContent = "«" + f.name + "» no es una imagen compatible (JPG, PNG, WebP o HEIC)."; return; }
      list.push(f);
    });
    drawThumbs(list, thumbsEl);
  }
  function drawThumbs(list, box) {
    box.replaceChildren();
    list.forEach(function (f, i) {
      var li = txt("li", "thumb"), img = document.createElement("img"), b = txt("button", "x", "×");
      b.type = "button"; b.setAttribute("aria-label", "Quitar " + f.name);
      img.alt = "Vista previa de " + f.name; img.width = 72; img.height = 72;
      if (/heic|heif/i.test(f.type + f.name)) { li.appendChild(txt("span", "heic", "HEIC")); } else { img.src = URL.createObjectURL(f); img.onload = function () { URL.revokeObjectURL(img.src); }; li.appendChild(img); }
      b.addEventListener("click", function () { list.splice(i, 1); drawThumbs(list, box); });
      li.appendChild(b); box.appendChild(li);
    });
  }
  function reduce(f) { // fotos de móvil de varios MB: se reducen en el navegador para enviar menos
    return new Promise(function (ok) {
      if (!/^image\/(jpeg|png|webp)$/i.test(f.type) || f.size < 1500000) return ok(f);
      var url = URL.createObjectURL(f), im = new Image();
      im.onload = function () {
        var m = 2400, k = Math.min(1, m / Math.max(im.width, im.height)), c = document.createElement("canvas");
        c.width = Math.round(im.width * k); c.height = Math.round(im.height * k);
        c.getContext("2d").drawImage(im, 0, 0, c.width, c.height); URL.revokeObjectURL(url);
        c.toBlob(function (b) { ok(b && b.size < f.size ? new File([b], f.name.replace(/\.\w+$/, "") + ".jpg", { type: "image/jpeg" }) : f); }, "image/jpeg", 0.9);
      };
      im.onerror = function () { URL.revokeObjectURL(url); ok(f); };
      im.src = url;
    });
  }
  $("#addref").addEventListener("click", function () { $("#reffile").click(); });
  $("#reffile").addEventListener("change", function (e) { addFiles(refs, e.target.files, CFG.limites.fotos_referencia_estilo, $("#refthumbs"), $("#refbox")); e.target.value = ""; });

  // ---------- paso 5: escenas ----------
  function addScene() {
    if ($$(".escena").length >= CFG.limites.max_escenas) return;
    var el = $("#tpl-escena").content.firstElementChild.cloneNode(true);
    $("#escenas").appendChild(el); labelize(el); renumberScenes();
    $(".quitar", el).addEventListener("click", function () { el.remove(); renumberScenes(); mark(); });
    mark();
  }
  function renumberScenes() {
    $$(".escena").forEach(function (e, i) { $(".num", e).textContent = "Escena " + (i + 1); $(".quitar", e).hidden = false; });
    $("#addescena").disabled = $$(".escena").length >= CFG.limites.max_escenas;
  }
  $("#addescena").addEventListener("click", addScene);

  // ---------- modelo y resumen ----------
  function model() {
    var c = { nombre: $("#c_nombre").value.trim(), email: $("#c_email").value.trim(), telefono: $("#c_tel").value.trim(), pais: $("#c_pais").value.trim() };
    var h = steps[3];
    var st = $('input[name="estilo"]:checked', steps[5]);
    return {
      producto: product, cliente: c,
      protagonistas: protas.map(function (o) { var r = $('input[type="radio"]:checked', o.el);
        return { nombre: val(o.el, "nombre"), tipo: r ? r.value : "persona", menor: !!$('[name="menor"]', o.el).checked && r && r.value !== "mascota", fisico: val(o.el, "fisico"), personalidad: val(o.el, "personalidad"), vestuario: val(o.el, "vestuario"), papel: val(o.el, "papel") }; }),
      historia: { titulo: val(h, "titulo"), tematica: val(h, "tematica"), lugar: val(h, "lugar"), descripcion: val(h, "descripcion"), inicio: val(h, "inicio"), desarrollo: val(h, "desarrollo"), final: val(h, "final"), libre: val(h, "libre") },
      escenas: $$(".escena").map(function (e) { return { personajes: val(e, "personajes"), que: val(e, "que"), acciones: val(e, "acciones"), dialogo: val(e, "dialogo"), lugar: val(e, "lugar"), detalles: val(e, "detalles") }; })
        .filter(function (s) { return s.que || s.acciones || s.dialogo || s.detalles; }),
      estilo: { elegido: st ? st.value : "", otro: val(steps[5], "estilo_otro") },
      consentimientos: { condiciones: $("#k_cond").checked, privacidad: $("#k_priv").checked, imagenes: $("#k_img").checked, tutor: $("#k_tutor").checked, hay_menores: hayMenores() }
    };
  }
  function hayMenores() { return protas.some(function (o) { var r = $('input[type="radio"]:checked', o.el); return $('[name="menor"]', o.el).checked && r && r.value !== "mascota"; }); }
  function renderSummary() {
    var m = model(), p = prod(), box = $("#resumen"); box.replaceChildren();
    function row(k, v) { if (!v) return; var d = txt("div", "rrow"); d.appendChild(txt("dt", null, k)); d.appendChild(txt("dd", null, v)); box.appendChild(d); }
    row("Modalidad", p ? p.nombre + " · precio de referencia " + p.precio + " " + CFG.moneda : "");
    row("Cliente", m.cliente.nombre + " · " + m.cliente.email + (m.cliente.telefono ? " · " + m.cliente.telefono : "") + " · " + m.cliente.pais);
    row("Protagonistas", m.protagonistas.map(function (q, i) { return q.nombre + " (" + (q.tipo === "mascota" ? "mascota" : "persona" + (q.menor ? ", menor" : "")) + ", " + protas[i].files.length + " foto/s)"; }).join("; "));
    row("Título provisional", m.historia.titulo); row("Temática", m.historia.tematica); row("Lugar", m.historia.lugar);
    row("Historia", [m.historia.descripcion, m.historia.libre].filter(Boolean).join("\n\n"));
    row("Número de escenas", String(m.escenas.length));
    row("Estilo", m.estilo.elegido + (m.estilo.otro ? " — " + m.estilo.otro : ""));
    row("Fotos adjuntas", (protas.reduce(function (a, o) { return a + o.files.length; }, 0)) + " de protagonistas" + (refs.length ? " + " + refs.length + " de referencia de estilo" : ""));
    $("#bloque-tutor").hidden = !hayMenores();
  }

  // ---------- envío ----------
  function fail(msg) { sending = false; $("#send").disabled = false; $("#prog").hidden = true; err(msg); }
  $("#send").addEventListener("click", async function () {
    if (sending) return;
    err("");
    for (var n = 0; n < 6; n++) if (!validate(n)) { show(n); return; }
    if (!$("#k_cond").checked || !$("#k_priv").checked || !$("#k_img").checked) { err("Marca las tres casillas de aceptación para poder enviar.", $("#k_cond")); return; }
    if (hayMenores() && !$("#k_tutor").checked) { err("Como aparecen menores, necesitamos que confirmes la autorización del padre, la madre o el tutor legal.", $("#k_tutor")); return; }
    sending = true; $("#send").disabled = true; $("#prog").hidden = false; $("#progtxt").textContent = "Preparando las fotos…";
    var fd = new FormData();
    try {
      for (var i = 0; i < protas.length; i++) for (var j = 0; j < protas[i].files.length; j++) fd.append("foto_" + i, await reduce(protas[i].files[j]), protas[i].files[j].name);
      for (var k = 0; k < refs.length; k++) fd.append("ref", await reduce(refs[k]), refs[k].name);
    } catch (e) { return fail("No se han podido preparar las fotos. Prueba con menos o más pequeñas."); }
    fd.append("datos", JSON.stringify(model()));
    fd.append("web", $("#web").value); fd.append("t0", String(T0));
    var ts = $('[name="cf-turnstile-response"]', form); if (ts) fd.append("cf-turnstile-response", ts.value);
    var x = new XMLHttpRequest();
    x.open("POST", "/api/pedidos");
    x.upload.onprogress = function (e) { if (e.lengthComputable) { var pc = Math.round(e.loaded / e.total * 100); $("#bar").style.width = pc + "%"; $("#progtxt").textContent = "Enviando… " + pc + " %"; } };
    x.onerror = function () { fail("No hay conexión con el servidor. Tu historia no se ha perdido: no cierres esta página e inténtalo de nuevo."); };
    x.onload = function () {
      var j = {}; try { j = JSON.parse(x.responseText); } catch (e) {}
      if (x.status === 200 && j.ok) { dirty = false; done(j.id, j.correo); }
      else fail(j.error || "No se ha podido enviar el encargo (código " + x.status + "). Inténtalo de nuevo o escríbenos por correo.");
    };
    x.send(fd);
  });
  function done(id, correo) {
    form.hidden = true; var d = $("#gracias"); d.hidden = false; $("#pedido-id").textContent = id;
    $("#gracias-correo").textContent = correo === "enviado" ? "Te hemos enviado un correo de confirmación." : "Guarda este número de pedido. Te escribiremos al correo que has indicado.";
    d.setAttribute("tabindex", "-1"); d.focus(); window.scrollTo({ top: d.getBoundingClientRect().top + window.pageYOffset - 90, behavior: "smooth" });
  }
  window.addEventListener("beforeunload", function (e) { if (dirty && !sending) { e.preventDefault(); e.returnValue = ""; } });

  // ---------- Turnstile (solo si el Worker lo tiene activado) ----------
  fetch("/api/config").then(function (r) { return r.json(); }).then(function (c) {
    if (!c.turnstile) return;
    var s = document.createElement("script"); s.src = "https://challenges.cloudflare.com/turnstile/v0/api.js"; s.async = true; document.head.appendChild(s);
    var w = $("#turnstile"); w.className = "cf-turnstile"; w.setAttribute("data-sitekey", c.sitekey); w.hidden = false;
  }).catch(function () {});

  // ---------- arranque ----------
  addScene(); show(0, false);
  var qs = new URLSearchParams(location.search), tema = qs.get("tema"); if (tema) $("#h_tema").value = tema.slice(0, 200);
  var pre = qs.get("modalidad");
  if (pre) { var r = $('input[name="producto"][value="' + pre.replace(/[^a-z]/g, "") + '"]'); if (r) { r.checked = true; r.dispatchEvent(new Event("change")); } }
})();
