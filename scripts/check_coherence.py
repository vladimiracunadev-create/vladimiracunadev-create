#!/usr/bin/env python3
"""Chequeo de coherencia del perfil: enlaces, idiomas, matriz de cargos y cifras.
Uso: python scripts/check_coherence.py   (sale con código 1 si hay problemas)
"""
import glob
import os
import re
import sys
from pathlib import Path

LANGS = ["en", "pt", "it", "fr", "zh", "zh-TW", "ja", "ko", "tr", "ru", "vi", "th", "de",
         "uk", "pl", "ar", "fa", "id", "nl", "hi", "el"]
FAMILIES = ["README", "PROFESIONAL_ROLES", "CONTRIBUTING", "SECURITY", "CODE_OF_CONDUCT",
            "docs/ECOSYSTEM", "docs/STACK_SOURCES", "docs/HACKATHON", "docs/MANAGEMENT", "docs/START_HERE",
            *[f"docs/guides/{g}" for g in ("RECRUITER", "FREELANCE", "TECH_LEAD", "BUSINESS", "COLLABORATOR", "LEARNER")]]
errors = []


def read(p):
    return Path(p).read_text(encoding="utf-8")


def err(msg):
    errors.append(msg)


mds = [f for f in glob.glob("**/*.md", recursive=True) if "node_modules" not in f]

# 1) marcadores de conflicto y 2) enlaces relativos
for f in mds:
    t = read(f)
    if re.search(r"^(<<<<<<<|=======$|>>>>>>>)", t, re.M):
        err(f"{f}: marcador de conflicto de git")
    for m in re.finditer(r"\]\(([^)#\s]+?)(?:#[^)]*)?\)", t):
        u = m.group(1)
        if re.match(r"^(https?:|mailto:|data:)", u):
            continue
        if not os.path.exists(os.path.normpath(os.path.join(os.path.dirname(f), u))):
            err(f"{f}: enlace roto -> {u}")
    # 2b) anclas explícitas (<a id="...">): el destino debe declararla
    for m in re.finditer(r"\]\(([^)#\s]+\.md)#([a-z][a-z0-9_]*)\)", t):
        dest = os.path.normpath(os.path.join(os.path.dirname(f), m.group(1)))
        if os.path.exists(dest) and f'<a id="{m.group(2)}"></a>' not in read(dest):
            err(f"{f}: ancla inexistente -> {m.group(1)}#{m.group(2)}")

# 3) cada familia de documentos existe en los 22 idiomas
for fam in FAMILIES:
    for lg in LANGS:
        p = f"{fam}.{lg}.md"
        if not os.path.exists(p):
            err(f"falta la versión {lg}: {p}")

# 4) la matriz de cargos traducida conserva estructura y URL del español
base = read("PROFESIONAL_ROLES.md")
rows = [l.count("|") for l in base.split("\n") if l.startswith("|")]
urls = sorted(re.findall(r"\]\((https?://[^)]+)\)", base))
for lg in LANGS:
    p = f"PROFESIONAL_ROLES.{lg}.md"
    if not os.path.exists(p):
        continue
    t = read(p)
    r = [l.count("|") for l in t.split("\n") if l.startswith("|")]
    if r != rows:
        err(f"{p}: las tablas no coinciden con el español (filas/columnas)")
    if sorted(re.findall(r"\]\((https?://[^)]+)\)", t)) != urls:
        err(f"{p}: las URL no coinciden con el español")

# 5) cifras: los contadores deben ser iguales en los 22 README y las clases no pueden quedar viejas
def badges(t):
    b = re.search(r"<!-- STATS:START -->(.*?)<!-- STATS:END -->", t, re.S)
    return re.findall(r"img\.shields\.io/badge/[^)]*?-(\d+)-[0-9a-f]{6}", b.group(1)) if b else None

ref = badges(read("README.md"))
if not ref:
    err("README.md: no se pudo leer el bloque STATS")
else:
    for lg in LANGS:
        b = badges(read(f"README.{lg}.md")) if os.path.exists(f"README.{lg}.md") else None
        if b != ref:
            err(f"README.{lg}.md: contadores distintos al README principal ({b} vs {ref})")
    clases = ref[3] if len(ref) > 3 else None
    if clases:
        for f in mds:
            for m in re.finditer(r"(?<![\d.,])(\d{2})[.,\s  ]?(\d{3})(?![\d])", read(f)):
                n = m.group(1) + m.group(2)
                if re.search(r"(ISO|IEC|NIST|RFC|PCI)\s*$", read(f)[max(0, m.start() - 8):m.start()]):
                    continue  # número de norma (p. ej. ISO 22301), no una cifra de clases
                if n.startswith(clases[:2]) and len(clases) == 5 and n != clases and abs(int(n) - int(clases)) < 3000:
                    # cifra cercana a las clases pero distinta: probablemente desactualizada
                    ctx = read(f)[max(0, m.start() - 40):m.end() + 40].replace("\n", " ")
                    if re.search(r"clas|class|aula|lesson|lez|leç|课|課|クラス|수업|ders|урок|занят|bài|คาบ|Unterricht|урок|zajęć|حص|kelas|les|कक्ष|μαθ", ctx, re.I):
                        err(f"{f}: cifra de clases {n} distinta de {clases}")

# 6) la tabla de currículos de cada ECOSYSTEM debe sumar las clases del contador y tener tantas filas como programas declara la insignia
if ref and len(ref) > 3:
    PERS = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")
    badge_prog = re.search(r"img\.shields\.io/badge/[^)?]*?-(\d+)%20(?:programs|programas|programmes|programmi)-3fb950", read("README.md"))
    for lg in [""] + LANGS:
        p = f"docs/ECOSYSTEM{'.' + lg if lg else ''}.md"
        if not os.path.exists(p):
            continue
        sec = re.search(r"\n## 📚(.*?)\n## ", read(p), re.S)
        if not sec:
            err(f"{p}: no se encontró la sección de currículos")
            continue
        total, filas = 0, 0
        for l in sec.group(1).split("\n"):
            if not l.startswith("| ["):
                continue
            cells = [c.strip() for c in l.split("|")]
            num = re.sub(r"[^\d]", "", cells[2].translate(PERS)) if len(cells) > 2 else ""
            if not num:
                err(f"{p}: fila de currículo sin número de clases: {cells[1][:50]}")
                continue
            total += int(num)
            filas += 1
        if total != int(ref[3]):
            err(f"{p}: la tabla de currículos suma {total} clases y el contador dice {ref[3]}")
        if badge_prog and filas != int(badge_prog.group(1)):
            err(f"{p}: {filas} programas en la tabla y la insignia dice {badge_prog.group(1)}")

# 6b) el gráfico de cada idioma debe mostrar el total de clases y el número de programas del contador
if ref and len(ref) > 3 and badge_prog:
    PERS8 = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")
    for sv in sorted(glob.glob("docs/img/ecosystem*.svg")):
        tit = next((l for l in read(sv).splitlines() if "📚" in l and 'font-weight="bold"' in l), "")
        digitos = re.sub(r"\D", "", re.sub(r"<[^>]*>", "", tit).translate(PERS8))
        if f"{badge_prog.group(1)}{ref[3]}" not in digitos:
            err(f"{sv}: el título de currículos no muestra {badge_prog.group(1)} programas y {ref[3]} clases")

# 6c) alcance profesional: cada idioma tiene su gráfico y los cargos de la matriz coinciden con él (si falla: python3 scripts/scope.py)
for lg in [""] + LANGS:
    p = f"PROFESIONAL_ROLES{'.' + lg if lg else ''}.md"
    if not os.path.exists(p):
        continue
    cargos = sum(len(re.findall(r"^\| \*\*", b, re.M)) for b in re.split(r"\n## ", read(p)) if re.match(r"\d+\.", b))
    sv = glob.glob(f"docs/img/scope.{lg or 'es'}.*.svg")
    desc = re.search(r"<desc[^>]*>(.*?)</desc>", read(sv[0]), re.S) if len(sv) == 1 else None
    if "<!-- TECH:START -->" not in read(p) or not desc or not re.search(rf"(?<!\d){cargos}(?!\d)", desc.group(1).split(" · ")[-1]):
        err(f"{p}: el gráfico de alcance profesional falta o no muestra {cargos} cargos (ejecuta python3 scripts/scope.py)")

# 7) forks: el total del encabezado, la suma de sus categorías y las filas deben coincidir con el contador de forks de terceros
if ref and len(ref) > 5:
    PERS7 = str.maketrans("۰۱۲۳۴۵۶۷۸۹", "0123456789")
    for lg in [""] + LANGS:
        p = f"docs/ECOSYSTEM{'.' + lg if lg else ''}.md"
        if not os.path.exists(p):
            continue
        tail = read(p).split("\n## 🍴")
        if len(tail) < 2:
            err(f"{p}: no se encontró la sección de forks")
            continue
        sec7 = tail[1]
        titulo = re.search(r"\((\d+)\)", sec7.split("\n")[0].translate(PERS7))
        cats = [int(m) for m in re.findall(r"^### [^\n]*?\((\d+)\)", sec7.translate(PERS7), re.M)]
        filas = len(re.findall(r"^\| \[\*\*", sec7, re.M))
        total = int(titulo.group(1)) if titulo else -1
        if not (total == sum(cats) == filas == int(ref[5])):
            err(f"{p}: forks inconsistentes (encabezado {total}, categorías {sum(cats)}, filas {filas}, contador {ref[5]})")

# 8) la leyenda accesible <desc> de cada SVG de ecosistema debe llevar los mismos
#    contadores de sección que declara el README. Se desincronizó en silencio:
#    el 07-12-2026 los 22 SVG decían 25 productos y 22 currículos cuando las
#    cajas del propio gráfico ya mostraban 27 y 23. Ningún chequeo lo miraba,
#    porque <desc> no se ve en pantalla — solo lo lee un lector de pantalla.
SECS = ["products", "labs", "ai", "curricula", "science", "forks"]
_rd = read("README.md")
_esperado = []
for _sec in SECS:
    _m = re.search(r"ECOSYSTEM\.md#" + _sec + r"\)\*{0,2} \((\d+)\)", _rd)
    if _m:
        _esperado.append(_m.group(1))
if len(_esperado) != len(SECS):
    err("README.md: no se pudieron leer los contadores de sección del ecosistema")
else:
    for _lg in [""] + LANGS:
        _cand = glob.glob(f"docs/img/ecosystem.{_lg or 'es'}.*.svg")
        if not _cand:
            err(f"docs/img: falta el SVG de ecosistema para '{_lg or 'es'}'")
            continue
        _svg = read(_cand[0])
        _m = re.search(r"<desc[^>]*>(.*?)</desc>", _svg, re.S)
        if not _m:
            err(f"{_cand[0]}: el SVG no tiene <desc> (leyenda accesible)")
            continue
        # El contador es el último número de cada segmento separado por «·».
        # No vale buscar cualquier dígito: en coreano «제3자» (terceros) lleva un
        # 3 dentro de la palabra y lo contaría como si fuera un contador.
        _nums = []
        for _seg in _m.group(1).split("·"):
            _d = re.findall(r"\d+", _seg)
            if _d:
                _nums.append(_d[-1])
        if _nums[:len(SECS)] != _esperado:
            err(f"{_cand[0]}: la leyenda <desc> dice {_nums[:len(SECS)]} y el README "
                f"declara {_esperado} (edita el SVG y ejecuta python scripts/graphic_names.py)")

# 9. Lo que cada caja del ecosistema LISTA debe cuadrar con lo que DICE.
# El total del título puede estar bien y faltar nombres debajo: pasó con un
# programa de 391 clases y con dos forks de seguridad, en los 22 idiomas.
for _svg in sorted(glob.glob("docs/img/ecosystem.*.svg")):
    _s = read(_svg).split("</desc>")[-1]
    _t = re.findall(r"<text[^>]*>([^<]*)</text>", _s)
    _tot = re.search(r"34\D?203", _s)
    _clases = sum(int(re.sub(r"\D", "", x)) for t in _t for x in re.findall(r"\((\d[\d.,  ٬ ]*)\*?\)", t))
    _dice = [int(a + b) for a, b in re.findall(r"(\d+)[.,   ]?(\d{3}) [^<]*</text>", _s[_tot.start() - 5:_tot.end() + 40])] if _tot else []
    if _dice and _clases != _dice[0]:
        err(f"{_svg}: los programas listados suman {_clases} clases y el título dice {_dice[0]}")
    _filas = []
    for _px, _x in re.findall(r'<text x="(\d+)"[^>]*>([^<]*)</text>', _s):
        if _px == "54":
            _m = re.search(r"(\d{1,3})\s*$", _x.strip())
            if _m:
                _filas.append([int(_m.group(1)), 0])
        elif _px == "290" and _filas:
            _filas[-1][1] += len([p for p in _x.split("·") if p.strip()])
    for _n, _hay in _filas:
        if _n != _hay:
            err(f"{_svg}: una fila de forks dice {_n} y lista {_hay}")

# 10. Productos, laboratorios, IA y ciencia: tantos nombres como dice el título.
# Solo «RootCause ×10» vale por diez; los demás «×N» son cifras internas.
for _svg in sorted(glob.glob("docs/img/ecosystem.*.svg")):
    for _caja in read(_svg).split("</desc>")[-1].split("<rect")[1:]:
        _t = re.findall(r"<text[^>]*>([^<]*)</text>", _caja)
        if not _t or not _t[0].startswith(("\U0001F4E6", "\U0001F9EA", "\U0001F916", "\U0001F52C")):
            continue
        _m = re.search(r"\d+\s*$", _t[0])
        if not _m:
            continue
        _hay = 0
        for _p in (p for x in _t[1:] for p in x.split("·") if p.strip()):
            _r = re.search(r"RootCause \D?×\D?(\d+)", _p)
            _hay += int(_r.group(1)) if _r else 1
        if _hay != int(_m.group()):
            err(f"{_svg}: «{_t[0]}» lista {_hay}")

# 11. La guía de aprendizaje nombra TODOS los programas, y ningún documento
# conserva un total de programas o de clases distinto al de la tabla.
_eco = read("docs/ECOSYSTEM.md")
_tabla = _eco[_eco.index('<a id="curricula">'):_eco.index('<a id="science">')]
_filas = re.findall(r"^\| \[.*?github\.com/vladimiracunadev-create/([a-z0-9.-]+)\)[^|]*\| *([\d.]+)(?:\\)?\*? *\|", _tabla, re.M)
_total = sum(int(n.replace(".", "")) for _, n in _filas)
for _g in glob.glob("docs/guides/LEARNER*.md"):
    _txt = read(_g)
    for _r, _ in _filas:
        if f"/{_r})" not in _txt:
            err(f"{_g}: falta el programa {_r}")
for _d in ["PROFESIONAL_ROLES.md", "docs/MANAGEMENT.md", "docs/START_HERE.md",
           "docs/guides/FREELANCE.md", "docs/guides/LEARNER.md"]:
    _txt = read(_d)
    for _n in re.findall(r"(\d+) programas", _txt):
        if int(_n) > 10 and int(_n) != len(_filas):
            err(f"{_d}: dice {_n} programas y la tabla tiene {len(_filas)}")
    for _n in re.findall(r"(\d{2}\.\d{3}) clases", _txt):
        if int(_n.replace(".", "")) > 20000 and int(_n.replace(".", "")) != _total:
            err(f"{_d}: dice {_n} clases y la tabla suma {_total}")

if errors:
    print(f"{len(errors)} problema(s):")
    for e in errors[:80]:
        print(" -", e)
    sys.exit(1)
print("coherencia OK:", len(mds), "archivos .md revisados")
