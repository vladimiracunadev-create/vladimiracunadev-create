#!/usr/bin/env python3
"""Mide los SVG dibujados: textos que se salen de su caja o se enciman.

    python -X utf8 scripts/visual_svg.py [familia]     (ecosystem, stack, scope, hackathon)

Usa Edge o Chrome sin ventana. Las medidas dependen de las fuentes de este equipo.
No juzga si el contenido es correcto ni si el diseño se entiende: para eso, el
agente revisor-graficos mira la imagen.
"""
import glob
import html
import io
import json
import os
import re
import subprocess
import sys
import tempfile

NAVEGADORES = [r"C:\Program Files\Google\Chrome\Application\chrome.exe",
               r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
               "/usr/bin/google-chrome", "/usr/bin/chromium"]

JS = """
const D=__DATOS__, out=[], NL=String.fromCharCode(10);
const h=document.getElementById('h');
let n_textos=0;
for(const [n,s] of Object.entries(D)){
  h.innerHTML=s; const svg=h.querySelector('svg');
  const R=[...svg.querySelectorAll('rect')].map(r=>r.getBBox());
  const T=[...svg.querySelectorAll('text')].map(t=>[t.textContent,t.getBBox()]).filter(t=>t[1].width>0);
  n_textos+=T.length;
  for(const [x,b] of T){
    const cy=b.y+b.height/2, ini=b.x+2, fin=b.x+b.width-2;
    const c=R.filter(r=>cy>r.y&&cy<r.y+r.height&&((ini>=r.x&&ini<r.x+r.width)||(fin<=r.x+r.width&&fin>r.x)))
             .sort((a,z)=>a.width*a.height-z.width*z.height)[0];
    if(c){const sale=Math.max(b.x+b.width-(c.x+c.width),c.x-b.x);
      if(sale>1) out.push(n+' | sale '+Math.round(sale)+'px | '+x.slice(0,60));}
  }
  for(let i=0;i<T.length;i++) for(let j=i+1;j<T.length;j++){
    const a=T[i][1], b=T[j][1];
    const w=Math.min(a.x+a.width,b.x+b.width)-Math.max(a.x,b.x);
    const v=Math.min(a.y+a.height,b.y+b.height)-Math.max(a.y,b.y);
    if(w>3&&v>5) out.push(n+' | encimado | '+T[i][0].slice(0,30)+' / '+T[j][0].slice(0,30));
  }
}
h.innerHTML='';
document.getElementById('o').textContent=['TEXTOS '+n_textos,...out].join(NL);
"""

nav = next((n for n in NAVEGADORES if os.path.exists(n)), None)
if not nav:
    sys.exit("Sin Chrome ni Edge: medición NO ejecutada.")
familia = sys.argv[1] if len(sys.argv) > 1 else "*"
datos = {os.path.basename(f): io.open(f, encoding="utf-8").read()
         for f in sorted(glob.glob(f"docs/img/{familia}.*.svg"))}
if not datos:
    sys.exit("No hay SVG que medir.")

with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    pagina = os.path.join(tmp, "m.html")
    js = JS.replace("__DATOS__", json.dumps(datos).replace("</", "<\\/"))
    io.open(pagina, "w", encoding="utf-8").write(
        '<!doctype html><meta charset="utf-8"><body><div id="h"></div><pre id="o"></pre>'
        f"<script>{js}</script>")
    r = subprocess.run([nav, "--headless=new", "--disable-gpu", f"--user-data-dir={tmp}/p",
                        "--virtual-time-budget=60000", "--dump-dom",
                        "file:///" + pagina.replace("\\", "/")],
                       capture_output=True, text=True, encoding="utf-8", timeout=600)

m = re.search(r'<pre id="o">(.*?)</pre>', r.stdout or "", re.S)
lineas = html.unescape(m.group(1)).split("\n") if m else []
if not lineas or not lineas[0].startswith("TEXTOS"):
    sys.exit("El navegador no devolvió resultado: medición NO ejecutada.")
fallas = lineas[1:]
print(f"{len(datos)} SVG · {lineas[0].split()[1]} textos medidos · {len(fallas)} fallas")
for f in fallas[:80]:
    print(" -", f)
sys.exit(1 if fallas else 0)
