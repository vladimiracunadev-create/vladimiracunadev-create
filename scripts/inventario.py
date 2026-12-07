#!/usr/bin/env python3
"""Memoria del perfil: qué había en cada repositorio público la última vez.

    python -X utf8 scripts/inventario.py            muestra qué cambió (no escribe)
    python -X utf8 scripts/inventario.py --guardar  fija el estado actual como base

Escribe docs/data/inventario.md (para leer), inventario.json (para comparar) y
anota las diferencias fechadas en docs/data/HISTORIAL.md (no se sobrescribe).
El repo se identifica por su id de GitHub, así un cambio de nombre se ve como
cambio de nombre y no como un repo que desaparece y otro que aparece.
Solo repositorios públicos. «--guardar» se usa DESPUÉS de reflejar los cambios
en el perfil: si se guarda antes, la diferencia se pierde.
"""
import base64
import concurrent.futures as cf
import datetime
import io
import json
import os
import re
import subprocess
import sys

U = "vladimiracunadev-create"
JS, MD = "docs/data/inventario.json", "docs/data/inventario.md"
HIST = "docs/data/HISTORIAL.md"
UNIDAD = (r"clases|lecciones|partes|bloques|módulos|rutas|casos|pruebas|tests|fuentes|"
          r"obras|términos|diagramas|notebooks|horas|PDF|labs|laboratorios|prácticas|"
          r"skills|agentes|plugins|microapps|programas|releases|motores|ítems|escalas|"
          r"instrumentos|simuladores|backends|medidas|recorridos|papers|construidas")
CIFRA = re.compile(r"(?<![\w.,/-])(\d{1,3}(?:[.,]\d{3})+|\d+)\+?\s+\**(%s)\b" % UNIDAD, re.I)


def gh(*a):
    r = subprocess.run(["gh", "api", *a], capture_output=True, text=True, encoding="utf-8")
    return r.stdout if r.returncode == 0 else None


def fichero(repo, path):
    c = gh(f"repos/{U}/{repo}/contents/{path}", "--jq", ".content")
    return base64.b64decode(c).decode("utf-8", "replace") if c else ""


def cifras(*textos):
    """unidad -> valores que el repo declara (máximo 6 distintos por unidad)."""
    d = {}
    for t in textos:
        for n, u in CIFRA.findall(t or ""):
            v = d.setdefault(u.lower(), [])
            n = re.sub(r"[.,]", "", n)
            if n not in v and len(v) < 6:
                v.append(n)
    return {k: d[k] for k in sorted(d)}


def ficha(r):
    n = r["name"]
    base = {"nombre": n, "fork": r["fork"], "descripcion": r["description"] or ""}
    if r["fork"]:
        return str(r["id"]), base
    log = fichero(n, "CHANGELOG.md")
    v = re.search(r"^##(?!#)[^\n]*?\b(\d+\.\d+\.\d+)\b", log, re.M)
    rel = gh(f"repos/{U}/{n}/releases", "--paginate", "--jq",
             ".[]|select(.draft==false)|.tag_name") or ""
    arbol = (gh(f"repos/{U}/{n}/git/trees/HEAD?recursive=1", "--jq", ".tree[].path") or "").split("\n")
    readme = fichero(n, "README.md")
    titulo = re.search(r"^#\s+(.+)$", readme, re.M)
    base.update({
        "titulo": titulo.group(1).strip() if titulo else "",
        "web": r["homepage"] or "",
        "ultimo_push": r["pushed_at"][:10],
        "version": v.group(1) if v else "",
        "releases": len(rel.split()),
        "ultima_release": rel.split()[0] if rel.split() else "",
        "skills": len([p for p in arbol if p.endswith("/SKILL.md") and "/_" not in p]),
        "cifras": cifras(r["description"], readme, fichero(n, "STATUS.md")),
    })
    return str(r["id"]), base


salida = gh(f"users/{U}/repos?per_page=100&type=owner", "--paginate", "--jq",
            ".[]|select(.private==false)|{id,name,fork,description,homepage,pushed_at}")
if not salida:
    sys.exit("No se pudo consultar GitHub: inventario NO ejecutado.")
repos = [json.loads(l) for l in salida.split("\n") if l.strip()]
# el propio perfil cambia en cada commit: no se inventaría
repos = [r for r in repos if r["name"] != U]
with cf.ThreadPoolExecutor(6) as ex:
    ahora = dict(ex.map(ficha, repos))

cambios = []
antes = json.load(io.open(JS, encoding="utf-8")) if os.path.exists(JS) else None
if antes is None:
    print("No hay base anterior: nada que comparar.")
else:
    for i in ahora.keys() - antes.keys():
        cambios.append(f"NUEVO      {ahora[i]['nombre']}")
    for i in antes.keys() - ahora.keys():
        cambios.append(f"DESAPARECE {antes[i]['nombre']}")
    for i in ahora.keys() & antes.keys():
        a, b = antes[i], ahora[i]
        for k in b:
            if k == "cifras":
                for u in sorted(set(a.get(k, {})) | set(b[k])):
                    if a.get(k, {}).get(u) != b[k].get(u):
                        cambios.append(f"CIFRA      {b['nombre']} · {u}: {a.get(k, {}).get(u)} -> {b[k].get(u)}")
            elif a.get(k) != b[k]:
                cambios.append(f"{k.upper():10} {b['nombre']}: {a.get(k)!r} -> {b[k]!r}")
    print(f"CAMBIOS desde la base: {len(cambios)}")
    for c in sorted(cambios):
        print(" -", c)

if "--guardar" in sys.argv:
    os.makedirs("docs/data", exist_ok=True)
    with io.open(JS, "w", encoding="utf-8", newline="\n") as f:
        json.dump(dict(sorted(ahora.items())), f, ensure_ascii=False, indent=1, sort_keys=True)
    propios = sorted((x for x in ahora.values() if not x["fork"]), key=lambda x: x["nombre"])
    forks = sorted((x for x in ahora.values() if x["fork"]), key=lambda x: x["nombre"].lower())
    cel = lambda s: str(s).replace("|", "/").replace("\n", " ")
    L = ["# Inventario de repositorios públicos", "",
         "Generado por `python -X utf8 scripts/inventario.py --guardar`. No editar a mano.", "",
         f"**{len(propios)} propios · {len(forks)} forks · "
         f"{sum(x['releases'] for x in propios)} releases publicadas**", "",
         "## Resumen", "",
         "| Repositorio | Versión | Releases | Skills | Último push |", "|---|---|---:|---:|---|"]
    L += [f"| {x['nombre']} | {x['version']} | {x['releases']} | {x['skills']} | {x['ultimo_push']} |"
          for x in propios]
    L += ["", "## Detalle", ""]
    for x in propios:
        L += [f"### {x['nombre']}", "", f"- Título: {cel(x['titulo'])}",
              f"- Descripción: {cel(x['descripcion'])}", f"- Web: {x['web']}",
              f"- Última release: {x['ultima_release']}",
              "- Contadores declarados: " + ("; ".join(
                  f"{u} {', '.join(v)}" for u, v in x["cifras"].items()) or "ninguno"), ""]
    L += ["## Forks de terceros", ""] + [f"- {x['nombre']}" for x in forks]
    io.open(MD, "w", encoding="utf-8", newline="\n").write("\n".join(L) + "\n")
    print(f"Base guardada: {len(ahora)} repositorios.")
    if cambios and os.path.exists(HIST):
        NL = chr(10)
        h = io.open(HIST, encoding="utf-8").read()
        hoy = datetime.date.today().isoformat()
        lineas = ["## %s · %d cambios detectados" % (hoy, len(cambios)), ""]
        lineas += ["- `%s`" % " ".join(c.split()) for c in sorted(cambios)]
        bloque = NL.join(lineas) + NL + NL
        i = h.find(NL + "## ")
        h = h[:i + 1] + bloque + h[i + 1:] if i >= 0 else h + NL + bloque
        io.open(HIST, "w", encoding="utf-8", newline=NL).write(h)
        print("Historial: %d cambios anotados en %s" % (len(cambios), HIST))
