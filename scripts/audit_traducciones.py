#!/usr/bin/env python3
"""Señales objetivas de traducción rota, comparando cada idioma con el español.

    python -X utf8 scripts/audit_traducciones.py [idioma] [--detalle]

CIFRAS    un número de la fila en español no está en la fila traducida
CODIGO    falta un identificador entre comillas invertidas
MARCADO   una negrita quedó pegada a la palabra vecina
MOJIBAKE  texto con la codificación rota
No juzga el sentido: eso lo hace el agente revisor-traducciones leyendo.
"""
import collections
import glob
import io
import re
import sys
import unicodedata

LANGS = "en pt it fr zh zh-TW ja ko tr ru vi th de uk pl ar fa id nl hi el".split()
SIN_ESPACIOS = {"zh", "zh-TW", "ja", "th", "ko"}
FAMILIAS = ["README{}.md", "docs/ECOSYSTEM{}.md", "docs/START_HERE{}.md", "docs/MANAGEMENT{}.md",
            "PROFESIONAL_ROLES{}.md"] + ["docs/guides/%s{}.md" % n for n in
            ("BUSINESS", "COLLABORATOR", "FREELANCE", "LEARNER", "RECRUITER", "TECH_LEAD")]


def digitos(t):
    return "".join(str(unicodedata.digit(c)) if unicodedata.category(c) == "Nd" else c for c in t)


def cifras(t):
    t = re.sub(r"\]\([^)]*\)", "]", digitos(t))
    t = re.sub(r"(?<=\d)[.,  ٬ ](?=\d{3}(?!\d))", "", t)
    return collections.Counter(re.findall(r"\d{2,}", t))


def filas(path):
    """clave = repositorio que enlaza la primera celda de la fila."""
    d = {}
    for linea in io.open(path, encoding="utf-8").read().split("\n"):
        m = re.match(r"\| *\[[^\]]*\]\(https://github\.com/[^/]+/([A-Za-z0-9._-]+)\)", linea)
        if m:
            d[m.group(1)] = linea
    return d


pedidos = [a for a in sys.argv[1:] if not a.startswith("-")] or LANGS
hallazgos = []
for fam in FAMILIAS:
    base = fam.format("")
    es = filas(base)
    for lang in pedidos:
        path = fam.format("." + lang)
        if not glob.glob(path):
            hallazgos.append((lang, "FALTA", path, ""))
            continue
        otra = filas(path)
        for repo, fila in es.items():
            if repo not in otra:
                hallazgos.append((lang, "FILA", path, repo))
                continue
            falta = cifras(fila) - cifras(otra[repo])
            if falta:
                hallazgos.append((lang, "CIFRAS", path, f"{repo}: faltan {sorted(falta)}"))
            cod = set(re.findall(r"`([^`]+)`", fila)) - set(re.findall(r"`([^`]+)`", otra[repo]))
            if cod:
                hallazgos.append((lang, "CODIGO", path, f"{repo}: faltan {sorted(cod)[:4]}"))
        for n, linea in enumerate(io.open(path, encoding="utf-8").read().split("\n"), 1):
            if re.search("Ã[\u0080-¿]|â€|ðŸ|�", linea):
                hallazgos.append((lang, "MOJIBAKE", path, f"línea {n}"))
            if lang not in SIN_ESPACIOS:
                for m in re.finditer(r"\*\*([^*\n]+)\*\*", linea):
                    antes, despues = linea[:m.start()][-1:], linea[m.end():][:1]
                    if antes.isalpha() or despues.isalpha():
                        hallazgos.append((lang, "MARCADO", path, f"línea {n}: {m.group(0)[:30]}"))

por = collections.Counter((h[0], h[1]) for h in hallazgos)
tipos = sorted({t for _, t in por})
print("idioma  " + " ".join(f"{t:>9}" for t in tipos))
for lang in pedidos:
    print(f"{lang:7} " + " ".join(f"{por[(lang, t)]:>9}" for t in tipos))
print(f"\nTOTAL: {len(hallazgos)} señales")
if "--detalle" in sys.argv:
    for h in hallazgos:
        print(" ".join(h))
sys.exit(1 if hallazgos else 0)
