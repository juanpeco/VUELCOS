// Panel de administración de pedidos (una sola página, sin dependencias externas).
// Todo el contenido de clientes se pinta con textContent: nunca se interpreta como HTML.
export const ADMIN_HTML = (estados, productos) => `<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><title>Pedidos · VUELCOS COMICS</title>
<style>
:root{--ink:#0F172A;--line:#E2E8F0;--red:#DC2626;--slate:#475569;--bg:#F8FAFC}
*{box-sizing:border-box}body{margin:0;font:15px/1.5 system-ui,-apple-system,Segoe UI,Roboto,Arial,sans-serif;color:var(--ink);background:var(--bg)}
header{background:var(--ink);color:#fff;padding:14px 20px;display:flex;gap:16px;align-items:center;flex-wrap:wrap}
header h1{font-size:17px;margin:0;font-weight:700}header select{padding:7px;border-radius:4px}
main{display:grid;grid-template-columns:minmax(300px,420px) 1fr;gap:0;min-height:calc(100vh - 56px)}
#lista{border-right:1px solid var(--line);background:#fff;overflow:auto;max-height:calc(100vh - 56px)}
.fila{display:block;width:100%;text-align:left;border:0;border-bottom:1px solid var(--line);background:#fff;padding:12px 16px;cursor:pointer;font:inherit}
.fila:hover,.fila.on{background:#FEF2F2}.fila b{display:block}.fila small{color:var(--slate)}
.tag{display:inline-block;font-size:12px;padding:2px 8px;border-radius:99px;background:var(--ink);color:#fff;margin-left:6px}.tag.m{background:var(--red)}
#det{padding:20px 26px;overflow:auto;max-height:calc(100vh - 56px)}
h2{font-size:20px;margin:0 0 4px}h3{font-size:15px;margin:22px 0 6px;text-transform:uppercase;letter-spacing:.06em;color:var(--slate)}
.card{background:#fff;border:1px solid var(--line);border-radius:6px;padding:12px 14px;margin:8px 0;white-space:pre-wrap;word-break:break-word}
.card dt{font-weight:700}.card dd{margin:0 0 6px}
button,select,textarea{font:inherit}.btn{padding:8px 14px;border-radius:4px;border:1px solid var(--ink);background:#fff;cursor:pointer}.btn.p{background:var(--red);border-color:var(--red);color:#fff}
.fotos{display:flex;flex-wrap:wrap;gap:10px}.fotos figure{margin:0;width:150px;font-size:12px}.fotos img{width:150px;height:150px;object-fit:cover;border-radius:4px;border:1px solid var(--line);display:block;background:#E2E8F0}
textarea{width:100%;min-height:90px;padding:8px;border:1px solid var(--line);border-radius:4px}
.warn{background:#FEF3C7;border:1px solid #F59E0B;border-radius:6px;padding:10px 14px;margin:10px 0}
@media(max-width:800px){main{grid-template-columns:1fr}#lista{max-height:40vh;border-right:0}}
</style></head><body>
<header><h1>Pedidos · VUELCOS COMICS</h1><label>Estado <select id="f"><option value="">Todos</option>${estados.map((e) => `<option>${e}</option>`).join("")}</select></label><button class="btn" id="rec">Actualizar</button></header>
<main><div id="lista" aria-label="Lista de pedidos"></div><div id="det"><p>Elige un pedido de la lista.</p></div></main>
<script>
const H={"X-Vuelcos-Admin":"1"};const ESTADOS=${JSON.stringify(estados)};const PROD=${JSON.stringify(productos)};
const $=(s)=>document.querySelector(s);
const el=(t,c,x)=>{const e=document.createElement(t);if(c)e.className=c;if(x!==undefined)e.textContent=x;return e};
async function api(u,o={}){const r=await fetch(u,{...o,headers:{...H,...(o.body?{"Content-Type":"application/json"}:{})}});return r.json()}
const fecha=(s)=>new Date(s).toLocaleString("es-ES");
async function lista(){const f=$("#f").value;const j=await api("/admin/api/pedidos"+(f?"?estado="+encodeURIComponent(f):""));const L=$("#lista");L.replaceChildren();
 if(!j.pedidos.length){L.append(el("p","card","No hay pedidos."));return}
 for(const p of j.pedidos){const b=el("button","fila");b.dataset.id=p.id;const t=el("b",null,p.id);const g=el("span","tag",p.estado);t.append(g);if(p.menores)t.append(el("span","tag m","menores"));
  b.append(t,el("small",null,p.nombre+" · "+(PROD[p.producto]||p.producto)+" · "+fecha(p.creado)));b.onclick=()=>abrir(p.id);L.append(b)}}
function dl(par){const d=el("dl","card");for(const [k,v] of par){if(v===null||v===undefined||v==="")continue;d.append(el("dt",null,k),el("dd",null,String(v)))}return d}
async function abrir(id){document.querySelectorAll(".fila").forEach(x=>x.classList.toggle("on",x.dataset.id===id));
 const j=await api("/admin/api/pedidos/"+id);const D=$("#det");D.replaceChildren();if(!j.ok){D.append(el("p",null,"No encontrado"));return}
 const p=j.pedido;D.append(el("h2",null,p.id+" · "+p.producto_nombre));D.append(el("div",null,"Recibido "+fecha(p.creado)+" · correo de confirmación: "+(p.email_estado||"-")));
 if(p.menores)D.append(el("div","warn","Incluye menores. Autorización del padre/madre/tutor legal marcada en el formulario: "+(p.consentimientos&&p.consentimientos.tutor?"SÍ":"NO")));
 const s=el("select");for(const e of ESTADOS){const o=el("option",null,e);if(e===p.estado)o.selected=true;s.append(o)}
 const bs=el("button","btn p","Guardar estado");bs.onclick=async()=>{const r=await api("/admin/api/pedidos/"+id,{method:"PATCH",body:JSON.stringify({estado:s.value})});alert(r.ok?"Estado guardado":"Error");lista();abrir(id)};
 D.append(el("h3",null,"Estado"));const w=el("div");w.append(s,document.createTextNode(" "),bs);D.append(w);
 D.append(el("h3",null,"Cliente"),dl([["Nombre",p.nombre],["Correo",p.email],["Teléfono",p.telefono],["País",p.pais]]));
 D.append(el("h3",null,"Historia"),dl([["Título",p.titulo],["Temática",p.tematica],["Lugar",p.lugar],["Descripción",p.descripcion],["Inicio",p.inicio],["Desarrollo",p.desarrollo],["Final",p.final],["Historia libre",p.historia_libre],["Estilo",p.estilo+(p.estilo_otro?" ("+p.estilo_otro+")":"")]]));
 D.append(el("h3",null,"Protagonistas ("+p.protagonistas.length+")"));
 p.protagonistas.forEach((q,i)=>{const c=dl([["Nombre",q.nombre+" ("+q.tipo+(q.menor?", menor":"")+")"],["Descripción física",q.fisico],["Personalidad",q.personalidad],["Vestuario",q.vestuario],["Papel",q.papel]]);
  const f=el("div","fotos");for(const a of j.archivos.filter(x=>x.rol==="protagonista"&&x.prota_idx===i))f.append(foto(a));c.append(f);D.append(c)});
 D.append(el("h3",null,"Escenas ("+p.escenas.length+")"));p.escenas.forEach((q,i)=>D.append(dl([["Escena "+(i+1),q.que],["Personajes",q.personajes],["Acciones",q.acciones],["Diálogo",q.dialogo],["Lugar",q.lugar],["Detalles",q.detalles]])));
 const refs=j.archivos.filter(x=>x.rol==="referencia");if(refs.length){D.append(el("h3",null,"Referencias de estilo"));const f=el("div","fotos");refs.forEach(a=>f.append(foto(a)));D.append(f)}
 D.append(el("h3",null,"Notas internas"));const ta=el("textarea");ta.value=p.notas_internas||"";const bn=el("button","btn","Guardar notas");bn.onclick=async()=>{await api("/admin/api/pedidos/"+id,{method:"PATCH",body:JSON.stringify({notas_internas:ta.value})});alert("Notas guardadas")};D.append(ta,bn);
 D.append(el("h3",null,"Consentimientos"),dl([["Registro",JSON.stringify(p.consentimientos)]]));
 D.append(el("h3",null,"Historial"),dl(j.eventos.map(e=>[fecha(e.ts),e.quien+" · "+e.evento+(e.detalle?" · "+e.detalle:"")])));
 D.append(el("h3",null,"Privacidad"));const bb=el("button","btn","Borrar fotos de este pedido");bb.onclick=async()=>{if(confirm("¿Borrar definitivamente las fotos de "+id+"?")){const r=await api("/admin/api/pedidos/"+id+"/archivos",{method:"DELETE"});alert("Borradas: "+r.borrados);abrir(id)}};
 const bd=el("button","btn","Eliminar pedido completo");bd.onclick=async()=>{if(confirm("¿Eliminar definitivamente el pedido "+id+" y todos sus datos?")){await api("/admin/api/pedidos/"+id,{method:"DELETE"});$("#det").replaceChildren(el("p",null,"Pedido eliminado."));lista()}};
 D.append(bb,document.createTextNode(" "),bd)}
function foto(a){const f=el("figure");if(a.borrado){f.append(el("div",null,"(borrada)"));return f}
 const i=el("img");i.alt=a.nombre_original||"foto";i.loading="lazy";
 if(a.tipo==="image/heic"){f.append(el("div","card","HEIC: se descarga para verla."));const l=el("a",null,"Descargar");l.href="/admin/foto/"+a.id;l.download="";f.append(l)}
 else{i.src="/admin/foto/"+a.id;f.append(i)}
 f.append(el("figcaption",null,(a.nombre_original||"")+" · "+Math.round(a.bytes/1024)+" KB"));return f}
$("#f").onchange=lista;$("#rec").onclick=lista;lista();
</script></body></html>`;
