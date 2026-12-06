// VUELCOS COMICS: recepción de encargos y panel de administración (Cloudflare Worker + D1 + R2).
// Solo atiende /api/* y /admin*; el resto de la web se sirve como estático desde ASSETS.
import CFG from "../../_comics/config.json";
import { ADMIN_HTML } from "./admin.js";

const ESTADOS = CFG.estados;
const PRODUCTOS = Object.fromEntries(CFG.productos.map((p) => [p.id, p]));
const L = CFG.limites;
const ESTILOS = new Set(CFG.estilos);
const enc = new TextEncoder();

// ---------- utilidades ----------
const json = (obj, status = 200, extra = {}) =>
  new Response(JSON.stringify(obj), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store", "x-content-type-options": "nosniff", ...extra } });
const ahora = () => new Date().toISOString();
const clip = (v, n) => (typeof v === "string" ? v.replace(/\u0000/g, "").trim().slice(0, n) : "");
const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

async function sha256(txt) {
  const buf = await crypto.subtle.digest("SHA-256", enc.encode(txt));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, "0")).join("");
}
function igual(a, b) { // comparación en tiempo constante (sobre hashes de igual longitud)
  if (a.length !== b.length) return false;
  let d = 0;
  for (let i = 0; i < a.length; i++) d |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return d === 0;
}
function idPedido() {
  const abc = "ABCDEFGHJKMNPQRSTUVWXYZ23456789"; // sin caracteres ambiguos
  const r = crypto.getRandomValues(new Uint8Array(6));
  const d = new Date();
  const f = `${d.getUTCFullYear()}${String(d.getUTCMonth() + 1).padStart(2, "0")}${String(d.getUTCDate()).padStart(2, "0")}`;
  return `VC-${f}-${[...r].map((x) => abc[x % abc.length]).join("")}`;
}
function mismoOrigen(req) {
  const o = req.headers.get("origin");
  if (!o) return false;
  try { return new URL(o).host === new URL(req.url).host; } catch { return false; }
}
function tipoImagen(b) { // por contenido, no por la extensión ni el tipo declarado
  if (b.length > 12 && b[0] === 0xff && b[1] === 0xd8 && b[2] === 0xff) return { mime: "image/jpeg", ext: "jpg" };
  if (b.length > 8 && b[0] === 0x89 && b[1] === 0x50 && b[2] === 0x4e && b[3] === 0x47) return { mime: "image/png", ext: "png" };
  if (b.length > 12 && String.fromCharCode(...b.slice(0, 4)) === "RIFF" && String.fromCharCode(...b.slice(8, 12)) === "WEBP") return { mime: "image/webp", ext: "webp" };
  if (b.length > 12 && String.fromCharCode(...b.slice(4, 8)) === "ftyp" && /^(heic|heix|hevc|mif1|msf1)$/.test(String.fromCharCode(...b.slice(8, 12)))) return { mime: "image/heic", ext: "heic" };
  return null;
}
async function limite(env, clave, max, ventanaS) {
  const t = Math.floor(Date.now() / 1000);
  const fila = await env.DB.prepare("SELECT n, ts FROM limites WHERE clave = ?").bind(clave).first();
  if (!fila || t - fila.ts > ventanaS) {
    await env.DB.prepare("INSERT OR REPLACE INTO limites (clave, n, ts) VALUES (?, 1, ?)").bind(clave, t).run();
    return true;
  }
  if (fila.n >= max) return false;
  await env.DB.prepare("UPDATE limites SET n = n + 1 WHERE clave = ?").bind(clave).run();
  return true;
}
async function contar(env, clave, ventanaS) {
  const fila = await env.DB.prepare("SELECT n, ts FROM limites WHERE clave = ?").bind(clave).first();
  return fila && Math.floor(Date.now() / 1000) - fila.ts <= ventanaS ? fila.n : 0;
}
async function evento(env, pedido, quien, ev, detalle = "") {
  await env.DB.prepare("INSERT INTO eventos (pedido_id, ts, quien, evento, detalle) VALUES (?, ?, ?, ?, ?)").bind(pedido, ahora(), quien, ev, String(detalle).slice(0, 500)).run();
}

// ---------- validación del encargo ----------
function validar(d) {
  const e = [];
  const prod = PRODUCTOS[d?.producto];
  if (!prod) e.push("Elige un producto.");
  const c = d?.cliente || {};
  const nombre = clip(c.nombre, 120), email = clip(c.email, 200), pais = clip(c.pais, 80), tel = clip(c.telefono, 40);
  if (nombre.length < 2) e.push("Falta el nombre.");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) e.push("El correo no es válido.");
  if (!pais) e.push("Falta el país.");
  const prot = Array.isArray(d?.protagonistas) ? d.protagonistas.slice(0, L.max_protagonistas) : [];
  if (prot.length < 1) e.push("Añade al menos un protagonista.");
  if (prod && prot.length > prod.protagonistas_max) e.push(`Esta modalidad admite hasta ${prod.protagonistas_max} protagonistas.`);
  const protagonistas = prot.map((p, i) => ({
    nombre: clip(p?.nombre, L.max_texto_corto), tipo: p?.tipo === "mascota" ? "mascota" : "persona",
    fisico: clip(p?.fisico, 1000), personalidad: clip(p?.personalidad, 1000), vestuario: clip(p?.vestuario, 600), papel: clip(p?.papel, 1000), menor: !!p?.menor,
  }));
  protagonistas.forEach((p, i) => { if (!p.nombre) e.push(`Falta el nombre del protagonista ${i + 1}.`); });
  const h = d?.historia || {};
  const historia = { titulo: clip(h.titulo, L.max_texto_corto), tematica: clip(h.tematica, L.max_texto_corto), lugar: clip(h.lugar, L.max_texto_corto),
    descripcion: clip(h.descripcion, L.max_texto_largo), inicio: clip(h.inicio, 2000), desarrollo: clip(h.desarrollo, 3000), final: clip(h.final, 2000), libre: clip(h.libre, L.max_texto_largo) };
  if (!(historia.descripcion || historia.libre || historia.inicio)) e.push("Cuéntanos algo de la historia.");
  const escenas = (Array.isArray(d?.escenas) ? d.escenas : []).slice(0, L.max_escenas).map((s) => ({
    personajes: clip(s?.personajes, 300), que: clip(s?.que, 1500), acciones: clip(s?.acciones, 1500), dialogo: clip(s?.dialogo, 1500), lugar: clip(s?.lugar, 300), detalles: clip(s?.detalles, 1000) }));
  const estilo = clip(d?.estilo?.elegido, 60);
  if (!ESTILOS.has(estilo)) e.push("Elige un estilo visual.");
  const cons = d?.consentimientos || {};
  if (cons.condiciones !== true) e.push("Debes aceptar las condiciones del servicio.");
  if (cons.privacidad !== true) e.push("Debes aceptar la política de privacidad.");
  if (cons.imagenes !== true) e.push("Debes autorizar el uso de las imágenes para producir el encargo.");
  const hayMenores = protagonistas.some((p) => p.menor) || cons.hay_menores === true;
  if (hayMenores && cons.tutor !== true) e.push("Si aparecen menores, debe confirmar la autorización el padre, la madre o el tutor legal.");
  return { e, v: { prod, cliente: { nombre, email, pais, tel }, protagonistas, historia, escenas, estilo, estiloOtro: clip(d?.estilo?.otro, 300), hayMenores, cons } };
}

async function verificarTurnstile(env, token, ip) {
  if (!env.TURNSTILE_SECRET) return true; // opcional: sin secreto no se exige
  if (!token) return false;
  const fd = new FormData();
  fd.append("secret", env.TURNSTILE_SECRET); fd.append("response", token); if (ip) fd.append("remoteip", ip);
  const r = await fetch("https://challenges.cloudflare.com/turnstile/v0/siteverify", { method: "POST", body: fd });
  const j = await r.json().catch(() => ({}));
  return j.success === true;
}

// ---------- correo (Resend; opcional) ----------
async function enviarCorreo(env, { to, subject, html, replyTo }) {
  if (!env.RESEND_API_KEY || !env.MAIL_FROM) return "no-configurado";
  try {
    const r = await fetch("https://api.resend.com/emails", {
      method: "POST", headers: { authorization: `Bearer ${env.RESEND_API_KEY}`, "content-type": "application/json" },
      body: JSON.stringify({ from: env.MAIL_FROM, to: [to], subject, html, ...(replyTo ? { reply_to: replyTo } : {}) }) });
    return r.ok ? "enviado" : `error-${r.status}`;
  } catch { return "error-red"; }
}

// ---------- POST /api/pedidos ----------
async function crearPedido(req, env) {
  if (!mismoOrigen(req)) return json({ ok: false, error: "Origen no permitido." }, 403);
  const cl = Number(req.headers.get("content-length") || 0);
  if (cl > L.max_bytes_total + 2_000_000) return json({ ok: false, error: "El envío es demasiado grande. Reduce el número o el tamaño de las fotos." }, 413);
  let fd;
  try { fd = await req.formData(); } catch { return json({ ok: false, error: "No se ha podido leer el formulario." }, 400); }
  // Antispam: señuelo, tiempo mínimo, límite por persona y Turnstile (si está activado)
  if (clip(fd.get("web"), 50) !== "") return json({ ok: true, id: "VC-OK" }); // finge éxito a los bots
  const seg = (Date.now() - Number(fd.get("t0") || 0)) / 1000;
  if (!(seg >= L.segundos_minimos_formulario)) return json({ ok: false, error: "Has enviado el formulario demasiado rápido. Inténtalo de nuevo." }, 429);
  const ip = req.headers.get("cf-connecting-ip") || "local";
  const iph = (await sha256(`${env.SALT || "sin-sal"}|${ip}`)).slice(0, 32);
  if (!(await limite(env, `int:${iph}`, L.intentos_por_hora_y_persona, 3600))) return json({ ok: false, error: "Demasiados intentos seguidos. Prueba de nuevo más tarde o escríbenos por correo." }, 429);
  if (await contar(env, `ped:${iph}`, 3600) >= L.pedidos_por_hora_y_persona) return json({ ok: false, error: "Has enviado varios encargos seguidos. Prueba de nuevo más tarde o escríbenos por correo." }, 429);
  if (!(await verificarTurnstile(env, fd.get("cf-turnstile-response"), ip))) return json({ ok: false, error: "No hemos podido verificar que eres una persona. Recarga la página e inténtalo de nuevo." }, 400);

  let datos;
  try { datos = JSON.parse(String(fd.get("datos") || "")); } catch { return json({ ok: false, error: "Datos del encargo no válidos." }, 400); }
  const { e, v } = validar(datos);

  // Archivos: protagonista N -> foto_N ; referencias de estilo -> ref
  const archivos = [];
  let total = 0;
  for (const [k, val] of fd.entries()) {
    if (typeof val === "string") continue;
    const m = /^(foto_(\d)|ref)$/.exec(k);
    if (!m) continue;
    const rol = m[2] !== undefined ? "protagonista" : "referencia";
    const idx = m[2] !== undefined ? Number(m[2]) : null;
    if (idx !== null && idx >= v.protagonistas.length) { e.push("Hay fotos asignadas a un protagonista que no existe."); continue; }
    if (val.size === 0) continue;
    if (val.size > L.max_bytes_por_foto) { e.push(`La imagen «${clip(val.name, 60)}» supera el tamaño máximo (${Math.round(L.max_bytes_por_foto / 1e6)} MB).`); continue; }
    total += val.size;
    archivos.push({ rol, idx, file: val });
  }
  if (total > L.max_bytes_total) e.push("El total de imágenes es demasiado grande.");
  for (let i = 0; i < v.protagonistas.length; i++) {
    const n = archivos.filter((a) => a.rol === "protagonista" && a.idx === i).length;
    if (n < 1) e.push(`Añade al menos una foto de referencia de ${v.protagonistas[i].nombre || "protagonista " + (i + 1)}.`);
    if (n > L.fotos_por_protagonista) e.push(`Máximo ${L.fotos_por_protagonista} fotos por protagonista.`);
  }
  if (archivos.filter((a) => a.rol === "referencia").length > L.fotos_referencia_estilo) e.push(`Máximo ${L.fotos_referencia_estilo} imágenes de referencia de estilo.`);
  if (e.length) return json({ ok: false, error: e[0], errores: e }, 400);

  // Lectura y comprobación del contenido real de cada imagen
  const listos = [];
  for (const a of archivos) {
    const bytes = new Uint8Array(await a.file.slice(0, 16).arrayBuffer());
    const t = tipoImagen(bytes);
    if (!t) return json({ ok: false, error: `«${clip(a.file.name, 60)}» no es una imagen JPG, PNG, WebP o HEIC válida.` }, 400);
    listos.push({ ...a, bytes, t });
  }

  const id = idPedido();
  const subidas = [];
  try {
    for (const a of listos) {
      const fid = crypto.randomUUID();
      const clave = `pedidos/${id}/${fid}.${a.t.ext}`;
      await env.FOTOS.put(clave, a.file, { httpMetadata: { contentType: a.t.mime }, customMetadata: { pedido: id } });
      subidas.push({ fid, clave, a });
    }
    const t = ahora();
    const consentimientos = JSON.stringify({ ...v.cons, version_textos: CFG.version_textos_legales, fecha: t });
    await env.DB.prepare(`INSERT INTO pedidos (id, creado, actualizado, estado, producto, nombre, email, telefono, pais, titulo, tematica, lugar, descripcion, inicio, desarrollo, final, historia_libre, estilo, estilo_otro, menores, consentimientos, protagonistas, escenas, ip_hash)
      VALUES (?, ?, ?, 'Recibido', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)`)
      .bind(id, t, t, v.prod.id, v.cliente.nombre, v.cliente.email, v.cliente.tel, v.cliente.pais, v.historia.titulo, v.historia.tematica, v.historia.lugar, v.historia.descripcion, v.historia.inicio, v.historia.desarrollo, v.historia.final, v.historia.libre,
        v.estilo, v.estiloOtro, v.hayMenores ? 1 : 0, consentimientos, JSON.stringify(v.protagonistas), JSON.stringify(v.escenas), iph).run();
    for (const s of subidas) {
      await env.DB.prepare("INSERT INTO archivos (id, pedido_id, rol, prota_idx, clave_r2, nombre_original, tipo, bytes, creado) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)")
        .bind(s.fid, id, s.a.rol, s.a.idx, s.clave, clip(s.a.file.name, 120), s.a.t.mime, s.a.file.size, t).run();
    }
    await evento(env, id, "cliente", "pedido_recibido", `${listos.length} imágenes`);
  } catch (err) {
    // deshacer: sin pedidos a medias ni ficheros huérfanos
    await Promise.allSettled(subidas.map((s) => env.FOTOS.delete(s.clave)));
    await env.DB.prepare("DELETE FROM pedidos WHERE id = ?").bind(id).run().catch(() => {});
    await env.DB.prepare("DELETE FROM archivos WHERE pedido_id = ?").bind(id).run().catch(() => {});
    console.error("crearPedido", err && err.message);
    return json({ ok: false, error: "No hemos podido guardar el encargo. Inténtalo de nuevo o escríbenos por correo." }, 500);
  }

  await limite(env, `ped:${iph}`, 1e9, 3600); // cuenta solo los pedidos guardados
  // Correos (si hay proveedor configurado). El pedido ya está guardado pase lo que pase.
  const prodN = v.prod.nombre;
  const okCli = await enviarCorreo(env, { to: v.cliente.email, replyTo: env.OWNER_EMAIL, subject: `Hemos recibido tu encargo ${id}`,
    html: `<p>Hola ${esc(v.cliente.nombre)},</p><p>Hemos recibido tu encargo de cómic personalizado (<b>${esc(prodN)}</b>). Tu número de pedido es <b>${id}</b>.</p><p>Revisaremos tu historia y tus fotografías y te enviaremos el presupuesto definitivo y el plazo. <b>No se ha hecho ningún cobro.</b></p><p>Si hay algún cambio o quieres retirar el encargo, responde a este correo indicando el número de pedido.</p><p>VUELCOS</p>` });
  if (env.OWNER_EMAIL) await enviarCorreo(env, { to: env.OWNER_EMAIL, subject: `Nuevo encargo ${id} · ${prodN}`, html: `<p>Nuevo encargo <b>${id}</b> de ${esc(v.cliente.nombre)} (${esc(v.cliente.email)}). Producto: ${esc(prodN)}. ${v.hayMenores ? "<b>Incluye menores (autorización confirmada).</b>" : ""}</p><p>Ábrelo en /admin.</p>` });
  await env.DB.prepare("UPDATE pedidos SET email_estado = ? WHERE id = ?").bind(okCli, id).run();
  return json({ ok: true, id, correo: okCli });
}

// ---------- administración ----------
function pedirAuth() {
  return new Response("Acceso restringido", { status: 401, headers: { "www-authenticate": 'Basic realm="VUELCOS admin", charset="UTF-8"', "cache-control": "no-store" } });
}
async function autenticar(req, env) {
  if (!env.ADMIN_PASSWORD || env.ADMIN_PASSWORD.length < 12) return { r: new Response("Administración desactivada: falta el secreto ADMIN_PASSWORD (mínimo 12 caracteres).", { status: 503, headers: { "cache-control": "no-store" } }) };
  const ip = req.headers.get("cf-connecting-ip") || "local";
  const iph = (await sha256(`${env.SALT || "sin-sal"}|${ip}`)).slice(0, 32);
  const h = req.headers.get("authorization") || "";
  if (!h.startsWith("Basic ")) return { r: pedirAuth() };
  let usr = "", pw = "";
  try { const dec = atob(h.slice(6)); const i = dec.indexOf(":"); usr = dec.slice(0, i); pw = dec.slice(i + 1); } catch { return { r: pedirAuth() }; }
  const ok = igual(await sha256(pw), await sha256(env.ADMIN_PASSWORD)) && usr === "admin";
  if (!ok) {
    if (!(await limite(env, `adm:${iph}`, 8, 900))) return { r: new Response("Demasiados intentos. Espera 15 minutos.", { status: 429, headers: { "cache-control": "no-store" } }) };
    return { r: pedirAuth() };
  }
  return { quien: "admin" };
}
const cabAdmin = { "cache-control": "no-store", "x-robots-tag": "noindex, nofollow", "x-content-type-options": "nosniff", "referrer-policy": "no-referrer" };

async function admin(req, env, url) {
  const a = await autenticar(req, env);
  if (a.r) return a.r;
  const p = url.pathname.replace(/\/+$/, "");
  if (req.method === "GET" && (p === "/admin")) {
    return new Response(ADMIN_HTML(ESTADOS, Object.fromEntries(CFG.productos.map((q) => [q.id, q.nombre]))), { headers: { ...cabAdmin, "content-type": "text/html; charset=utf-8",
      "content-security-policy": "default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; img-src 'self' blob:; connect-src 'self'; base-uri 'none'; form-action 'none'; frame-ancestors 'none'" } });
  }
  // Foto: solo con sesión de admin, nunca enlaces públicos
  let m = /^\/admin\/foto\/([0-9a-f-]{36})$/.exec(p);
  if (req.method === "GET" && m) {
    const f = await env.DB.prepare("SELECT * FROM archivos WHERE id = ? AND borrado IS NULL").bind(m[1]).first();
    if (!f) return new Response("No existe", { status: 404 });
    const o = await env.FOTOS.get(f.clave_r2);
    if (!o) return new Response("No existe", { status: 404 });
    await evento(env, f.pedido_id, a.quien, "foto_vista", f.id);
    return new Response(o.body, { headers: { ...cabAdmin, "content-type": f.tipo === "image/heic" ? "application/octet-stream" : f.tipo, "content-disposition": `inline; filename="${f.id}.${f.clave_r2.split(".").pop()}"`, "content-security-policy": "default-src 'none'; sandbox" } });
  }
  // API JSON: exige cabecera propia para impedir peticiones desde otros sitios (CSRF)
  if (p.startsWith("/admin/api/")) {
    if (req.method !== "GET" && (req.headers.get("x-vuelcos-admin") !== "1" || !mismoOrigen(req))) return json({ ok: false, error: "Petición no válida." }, 403, cabAdmin);
    if (req.method === "GET" && p === "/admin/api/pedidos") {
      const est = url.searchParams.get("estado");
      const q = est && ESTADOS.includes(est) ? env.DB.prepare("SELECT id, creado, estado, producto, nombre, email, menores FROM pedidos WHERE estado = ? ORDER BY creado DESC LIMIT 300").bind(est)
        : env.DB.prepare("SELECT id, creado, estado, producto, nombre, email, menores FROM pedidos ORDER BY creado DESC LIMIT 300");
      const { results } = await q.all();
      return json({ ok: true, pedidos: results }, 200, cabAdmin);
    }
    m = /^\/admin\/api\/pedidos\/(VC-\d{8}-[A-Z0-9]{6})$/.exec(p);
    if (m && req.method === "GET") {
      const ped = await env.DB.prepare("SELECT * FROM pedidos WHERE id = ?").bind(m[1]).first();
      if (!ped) return json({ ok: false, error: "No existe" }, 404, cabAdmin);
      const { results: arch } = await env.DB.prepare("SELECT id, rol, prota_idx, nombre_original, tipo, bytes, borrado FROM archivos WHERE pedido_id = ? ORDER BY creado").bind(m[1]).all();
      const { results: ev } = await env.DB.prepare("SELECT ts, quien, evento, detalle FROM eventos WHERE pedido_id = ? ORDER BY id DESC LIMIT 100").bind(m[1]).all();
      for (const k of ["protagonistas", "escenas", "consentimientos"]) ped[k] = JSON.parse(ped[k] || "null");
      delete ped.ip_hash;
      ped.producto_nombre = PRODUCTOS[ped.producto]?.nombre || ped.producto;
      return json({ ok: true, pedido: ped, archivos: arch, eventos: ev }, 200, cabAdmin);
    }
    if (m && req.method === "PATCH") {
      const b = await req.json().catch(() => ({}));
      const t = ahora();
      if (b.estado !== undefined) {
        if (!ESTADOS.includes(b.estado)) return json({ ok: false, error: "Estado no válido" }, 400, cabAdmin);
        await env.DB.prepare("UPDATE pedidos SET estado = ?, actualizado = ?, entregado = CASE WHEN ? = 'Entregado' THEN ? ELSE entregado END WHERE id = ?").bind(b.estado, t, b.estado, t, m[1]).run();
        await evento(env, m[1], a.quien, "estado", b.estado);
      }
      if (b.notas_internas !== undefined) {
        await env.DB.prepare("UPDATE pedidos SET notas_internas = ?, actualizado = ? WHERE id = ?").bind(clip(b.notas_internas, 5000), t, m[1]).run();
        await evento(env, m[1], a.quien, "notas", "editadas");
      }
      return json({ ok: true }, 200, cabAdmin);
    }
    m = /^\/admin\/api\/pedidos\/(VC-\d{8}-[A-Z0-9]{6})\/archivos$/.exec(p);
    if (m && req.method === "DELETE") { const n = await borrarArchivos(env, m[1]); await evento(env, m[1], a.quien, "archivos_borrados", String(n)); return json({ ok: true, borrados: n }, 200, cabAdmin); }
    m = /^\/admin\/api\/pedidos\/(VC-\d{8}-[A-Z0-9]{6})$/.exec(p);
    if (m && req.method === "DELETE") { await borrarPedido(env, m[1]); await evento(env, null, a.quien, "pedido_eliminado", m[1]); return json({ ok: true }, 200, cabAdmin); }
  }
  return new Response("No encontrado", { status: 404, headers: cabAdmin });
}

async function borrarArchivos(env, pid) {
  const { results } = await env.DB.prepare("SELECT id, clave_r2 FROM archivos WHERE pedido_id = ? AND borrado IS NULL").bind(pid).all();
  for (const f of results) { await env.FOTOS.delete(f.clave_r2); await env.DB.prepare("UPDATE archivos SET borrado = ? WHERE id = ?").bind(ahora(), f.id).run(); }
  return results.length;
}
async function borrarPedido(env, pid) {
  await borrarArchivos(env, pid);
  await env.DB.prepare("DELETE FROM archivos WHERE pedido_id = ?").bind(pid).run();
  await env.DB.prepare("DELETE FROM pedidos WHERE id = ?").bind(pid).run();
  await env.DB.prepare("DELETE FROM eventos WHERE pedido_id = ?").bind(pid).run();
}

// ---------- conservación (cron diario) ----------
async function limpieza(env) {
  const C = CFG.conservacion;
  const antes = (d) => new Date(Date.now() - d * 86400000).toISOString();
  const a = await env.DB.prepare("SELECT id FROM pedidos WHERE estado = 'Entregado' AND entregado IS NOT NULL AND entregado < ?").bind(antes(C.dias_borrar_fotos_tras_entrega)).all();
  for (const r of a.results) { const n = await borrarArchivos(env, r.id); if (n) await evento(env, r.id, "sistema", "archivos_borrados_por_plazo", String(n)); }
  const b = await env.DB.prepare("SELECT id FROM pedidos WHERE estado IN ('Recibido','En revisión') AND actualizado < ?").bind(antes(C.dias_borrar_pedido_abandonado)).all();
  for (const r of b.results) await borrarPedido(env, r.id);
  const c = await env.DB.prepare("SELECT id FROM pedidos WHERE estado = 'Entregado' AND entregado < ?").bind(antes(C.dias_borrar_pedido_entregado)).all();
  for (const r of c.results) await borrarPedido(env, r.id);
  await env.DB.prepare("DELETE FROM limites WHERE ts < ?").bind(Math.floor(Date.now() / 1000) - 86400).run();
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    try {
      if (url.pathname === "/api/pedidos") {
        if (req.method === "POST") return await crearPedido(req, env);
        return json({ ok: false, error: "Método no permitido" }, 405, { allow: "POST" });
      }
      if (url.pathname === "/api/config") return json({ ok: true, turnstile: !!env.TURNSTILE_SITEKEY, sitekey: env.TURNSTILE_SITEKEY || null }, 200, { "cache-control": "public, max-age=300" });
      if (url.pathname === "/admin" || url.pathname.startsWith("/admin/")) return await admin(req, env, url);
    } catch (err) {
      console.error("fetch", err && err.stack || err);
      return json({ ok: false, error: "Error interno." }, 500);
    }
    return env.ASSETS.fetch(req);
  },
  async scheduled(_ev, env, ctx) { ctx.waitUntil(limpieza(env)); },
};
