// Genera /og-comics.png (1200x630) con viñetas de ejemplo. Uso: node _comics/og.js  (requiere playwright)
const {chromium}=require('playwright');const {execSync}=require('child_process');const path=require('path');
const root=path.resolve(__dirname,'..');
const sprite=execSync(`python3 -c "import sys;sys.path.insert(0,'${__dirname}');import art;print(art.sprite({'p-dinosaurios-1','p-superheroes-2','p-mascotas-1'}))"`).toString();
const css=`@font-face{font-family:BS;font-weight:900;src:url(file://${root}/assets/fonts/big-shoulders-display-latin-900-normal.woff2)}@font-face{font-family:BS;font-weight:800;src:url(file://${root}/assets/fonts/big-shoulders-display-latin-800-normal.woff2)}
body{margin:0;width:1200px;height:630px;background:#0F172A;color:#fff;font-family:BS,Impact,sans-serif;position:relative;overflow:hidden}
.dots{position:absolute;inset:0;background:radial-gradient(circle,rgba(255,255,255,.08) 2px,transparent 2.2px) 0 0/20px 20px}
h1{position:absolute;left:60px;top:70px;margin:0;font-weight:900;font-size:96px;line-height:.92;text-transform:uppercase;width:560px}
h1 em{font-style:normal;color:#FBBF24}.sub{position:absolute;left:60px;bottom:64px;font-weight:800;font-size:34px;letter-spacing:.04em;text-transform:uppercase;color:#FBBF24}
svg.pn{position:absolute;border:5px solid #1B1530;background:#fff;box-shadow:8px 8px 0 rgba(0,0,0,.4)}
.a{left:650px;top:50px;width:480px;transform:rotate(-2deg)}.b{left:790px;top:330px;width:340px;transform:rotate(2deg)}.c{left:610px;top:350px;width:260px;transform:rotate(-1.5deg)}`;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
const fs=require('fs'),os=require('os');const f=path.join(os.tmpdir(),'og-comics.html');fs.writeFileSync(f,`<meta charset=utf-8><style>${css}</style>${sprite}<div class="dots"></div><h1>Tu vida merece su propio <em>cómic</em></h1><div class="sub">VUELCOS COMICS</div>
<svg class="pn a" viewBox="0 0 400 300"><use href="#p-dinosaurios-1"/></svg><svg class="pn b" viewBox="0 0 400 300"><use href="#p-superheroes-2"/></svg><svg class="pn c" viewBox="0 0 400 300"><use href="#p-mascotas-1"/></svg>`);await p.goto('file://'+f);await p.evaluate(()=>document.fonts.ready);
await p.waitForTimeout(500);await p.screenshot({path:path.join(root,'og-comics.png')});await b.close()})();
