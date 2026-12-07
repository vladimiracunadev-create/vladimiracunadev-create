#!/usr/bin/env python3
"""Auditoría del perfil CONTRA GitHub. check_coherence.py compara el repositorio
consigo mismo; esto compara lo que el perfil afirma con lo que hay en los repos.

    python -X utf8 scripts/audit_perfil.py [--desde AAAA-MM-DD]

ERROR  = contradicción comprobada; no se publica con errores.
REVISAR = hay que LEER la fila contra el repo; el script no puede decidirlo.
Requiere `gh` autenticado.
"""
import base64
import concurrent.futures as cf
import glob
import io
import json
import re
import subprocess
import sys

U = "vladimiracunadev-create"
PROPIOS_FUERA = {U, U + ".github.io"}
errores, revisar = [], []


def run(args):
    r = subprocess.run(args, capture_output=True, text=True, encoding="utf-8")
    return r.stdout if r.returncode == 0 else None


def gh(path, *extra):
    return run(["gh", "api", path, *extra])


def contenido(repo, path):
    c = gh(f"repos/{U}/{repo}/contents/{path}", "--jq", ".content")
    return base64.b64decode(c).decode("utf-8", "replace") if c else ""


def read(p):
    return io.open(p, encoding="utf-8").read()


out = run(["gh", "repo", "list", U, "--limit", "400", "--visibility", "public",
           "--json", "name,isFork,pushedAt,description"])
if not out:
    sys.exit("No se pudo consultar GitHub: auditoría NO ejecutada.")
repos = json.loads(out)
propios = {r["name"]: r for r in repos if not r["isFork"]}
forks = {r["name"] for r in repos if r["isFork"]}

eco = read("docs/ECOSYSTEM.md")
filas = {}
for linea in eco.split("\n"):
    m = re.match(r"\| \[.*?\]\(https://github\.com/%s/([A-Za-z0-9._-]+)\)" % U, linea)
    if m:
        filas[m.group(1)] = linea

# 1. Cobertura
enlazados = set(re.findall(r"github\.com/%s/([A-Za-z0-9._-]+)" % U, eco))
for n in sorted((set(propios) | forks) - enlazados - PROPIOS_FUERA):
    errores.append(f"repo sin informar en ECOSYSTEM.md: {n}")
for n in sorted(enlazados - set(propios) - forks):
    errores.append(f"ECOSYSTEM.md enlaza un repo que no existe o cambió de nombre: {n}")

# 2. Forks dibujados en el SVG
svg = glob.glob("docs/img/ecosystem.es.*.svg")[0]
dibujo = read(svg).split("</desc>")[-1]
nombres = {p.strip().lower() for t in re.findall(r"<text[^>]*>([^<]*)</text>", dibujo)
           for p in t.split("·")}
for n in sorted(forks):
    if n.lower() not in nombres:
        errores.append(f"fork que no aparece en el SVG del ecosistema: {n}")

# 3. Versiones: la primera entrada del CHANGELOG manda


def version(item):
    repo, linea = item
    v = re.search(r"\*\*v(\d+\.\d+\.\d+)\*\*", linea)
    top = re.search(r"^##(?!#)[^\n]*?\b(\d+\.\d+\.\d+)\b", contenido(repo, "CHANGELOG.md"), re.M)
    if v and top and v.group(1) != top.group(1):
        return f"{repo}: el perfil dice v{v.group(1)} y su CHANGELOG v{top.group(1)}"


with cf.ThreadPoolExecutor(6) as ex:
    errores += [e for e in ex.map(version, filas.items()) if e]

# 4. Skills reales (la carpeta _template NO es un skill)
for repo, etiqueta in (("claude-skills-toolkit", "Claude Skills"),
                       ("codex-skills-toolkit", "Codex Skills")):
    arbol = gh(f"repos/{U}/{repo}/git/trees/HEAD?recursive=1", "--jq", ".tree[].path") or ""
    n = len([p for p in arbol.split("\n")
             if p.endswith("/SKILL.md") and "/_" not in p])
    fila = re.search(r"\*\*(\d+) skills", filas.get(repo, ""))
    if fila and int(fila.group(1)) != n:
        errores.append(f"{repo}: el perfil dice {fila.group(1)} skills y hay {n}")
    dib = re.search(etiqueta + r" ×(\d+)", dibujo)
    if dib and int(dib.group(1)) != n:
        errores.append(f"SVG: {etiqueta} ×{dib.group(1)} y hay {n}")

# 5. Totales de la portada
readme = read("README.md")


def publicadas(repo):
    r = gh(f"repos/{U}/{repo}/releases", "--paginate", "--jq", ".[]|select(.draft==false)|.id")
    return len((r or "").split())


with cf.ThreadPoolExecutor(6) as ex:
    total_rel = sum(ex.map(publicadas, propios))
m = re.search(r"\*\*(\d+) releases\*\*", readme)
if m and int(m.group(1)) != total_rel:
    errores.append(f"README dice {m.group(1)} releases y hay {total_rel} publicadas")
m = re.search(r"\*\*(\d+) repositorios públicos propios\*\*", readme)
if m and int(m.group(1)) != len(propios):
    errores.append(f"README dice {m.group(1)} repos propios y hay {len(propios)}")

# 6. Cifras que el repo anuncia y la fila no recoge
for repo, linea in sorted(filas.items()):
    desc = (propios.get(repo) or {}).get("description") or ""
    en_fila = {re.sub(r"\D", "", x) for x in re.findall(r"\d[\d.,]*", linea)}
    faltan = [x for x in re.findall(r"(?<![\w.])\d{2,}(?:[.,]\d{3})*(?![\w%])", desc)
              if re.sub(r"\D", "", x) not in en_fila and not x.startswith("20")]
    if faltan:
        revisar.append(f"{repo}: su descripción menciona {faltan} y la fila no")

# 7. Repos con cambios desde la última edición del ecosistema: hay que leerlos
desde = sys.argv[sys.argv.index("--desde") + 1] if "--desde" in sys.argv else (
    run(["git", "log", "-1", "--format=%cI", "--", "docs/ECOSYSTEM.md"]) or "").strip()[:10]
for n, r in sorted(propios.items()):
    if n in filas and desde and r["pushedAt"][:10] >= desde:
        revisar.append(f"{n}: recibió cambios el {r['pushedAt'][:10]}; releer su fila")

# 8. Coherencia interna
interno = subprocess.run([sys.executable, "-X", "utf8", "scripts/check_coherence.py"],
                         capture_output=True, text=True, encoding="utf-8")
if interno.returncode:
    errores.append("check_coherence.py falla:\n" + interno.stdout.strip())

print(f"Repos propios {len(propios)} · forks {len(forks)} · filas {len(filas)} · desde {desde}")
print(f"\nERRORES ({len(errores)})")
for e in errores:
    print(" -", e)
print(f"\nREVISAR leyendo el repo ({len(revisar)})")
for e in revisar:
    print(" -", e)
print("\nNO CUBIERTO: calidad de las traducciones, diseño visual de los SVG y "
      "si la prosa de cada fila sigue siendo cierta.")
sys.exit(1 if errores else 0)
