#!/usr/bin/env python3
"""Alcance profesional: los cargos que se pueden asumir.

Genera, en los 22 idiomas:
- el gráfico docs/img/scope.<idioma>.svg que muestra el README, y
- la sección de cargos técnicos de PROFESIONAL_ROLES.<idioma>.md (entre las
  marcas TECH:START y TECH:END).

Los cargos de gestión, administración y negocio y su clasificación se leen de las
tablas numeradas de PROFESIONAL_ROLES. Los cargos técnicos se definen aquí; los
textos traducidos viven en scripts/scope_i18n/*.txt.

    python3 scripts/scope.py
"""
import re
import sys

from graphic_names import main as sellar
from svgkit import LANGS, Lienzo, ancho, cadenas, escribir, guardar_grafico, leer, partir, sf

# «@clave» = nombre traducido; el resto se usa igual en todos los idiomas
IDENTIDAD = [("@r_arch", "d1"), ("Legacy Modernization Architect", "d2"), ("Senior Full-Stack / Tech Lead", "d3"), ("AI Agents & Automation Architect", "d4")]
EXPANSION = ["@r_advisor", "AI Agent / Orchestration Engineer", "AI Enablement Engineer", "Systems / Rust Engineer", "Mobile Engineer (Flutter)", "Solutions Engineer",
             "Technical Product Builder", "Technical Trainer", "@r_dtc", "Business / Functional Analyst", "@r_pops", "AI Engineer (LLM / ML)",
             "Data Engineer", "DevSecOps / AppSec Engineer", "QA Automation / Test Engineer", "Technical Writer", "@r_teach",
             "Instructional Designer (EdTech)", "Technical Mentor"]
COMPLEMENTO = ["Platform Engineer / IDP", "DevOps / CI-CD", "Cloud / AWS Engineer", "@r_sre", "Automation Engineer", "@r_tcc",
               "Backend / API Engineer", "Fintech / Payments Engineer", "Developer Advocate / DevRel", "Developer Experience (DevEx) Engineer"]
ORDEN = ["EA", "CT", "CT/PP", "PP", "PP/OD", "OD"]
# primera sigla del código: (fondo, borde, texto, color de la sigla)
ESTILO = {"EA": ("#1a7f37", "#1a7f37", "#ffffff", "#ffffff"), "CT": ("#dafbe1", "#1a7f37", "#1f2328", "#116329"),
          "PP": ("#ddf4ff", "#0969da", "#1f2328", "#0a3069"), "OD": ("#ffffff", "#8c959f", "#57606a", "#57606a")}
INI, FIN = "<!-- TECH:START -->", "<!-- TECH:END -->"


def nombre(v, s):
    return s[v[1:]] if v.startswith("@") else v


def matriz(lg):
    """(áreas [(título, [(cargo, código)])], significado de cada sigla) de PROFESIONAL_ROLES."""
    t = leer(f"PROFESIONAL_ROLES{sf(lg)}.md")
    areas, sentido = [], {}
    for m in re.finditer(r"^\| \*\*(EA|CT|PP|OD)\*\* \| ([^|]+) \| ([^|]+) \|", t, re.M):
        sentido[m.group(1)] = (m.group(2).strip(), m.group(3).strip())  # categoría y significado
    for bloque in re.split(r"\n## ", t):
        cab = re.match(r"\d+\.\s*(.+)", bloque.split("\n")[0])
        if not cab:
            continue
        cargos = []
        for l in bloque.split("\n"):
            if l.startswith("| **"):
                c = [x.strip().replace("**", "") for x in l.split("|")]
                codigo = c[5].split("·")[0].strip()
                if codigo not in ORDEN:
                    raise SystemExit(f"{lg}: clasificación desconocida «{codigo}» en {c[1]}")
                cargos.append((re.split(r"(?<=）)\s*/\s*|\s+/\s*", c[1])[0], codigo))
        cargos.sort(key=lambda x: ORDEN.index(x[1]))
        areas.append((cab.group(1).strip(), cargos))
    if len(sentido) != 4 or not areas:
        raise SystemExit(f"{lg}: no se pudo leer la matriz de cargos")
    return areas, sentido


def seccion_tecnica(s):
    L = [INI, "", f"## 🎯 {s['h_id']}", "", f"| {s['th_role']} | {s['th_back']} |", "|---|---|"]
    L += [f"| {nombre(r, s)} | {s[d]} |" for r, d in IDENTIDAD]
    L += ["", f"## ↗ {s['h_exp']}", "", " · ".join(f"**{nombre(c, s)}**" for c in EXPANSION), "",
          f"## ⚙️ {s['h_comp']}", "", " · ".join(nombre(c, s) for c in COMPLEMENTO), "", FIN]
    return "\n".join(L)


def actualizar_matriz(lg, s):
    p = f"PROFESIONAL_ROLES{sf(lg)}.md"
    t = leer(p)
    nueva = seccion_tecnica(s)
    if INI in t:
        t = t[:t.index(INI)] + nueva + t[t.index(FIN) + len(FIN):]
    else:
        i = re.search(r"^## 1\.", t, re.M).start()  # antes de la primera área numerada
        t = t[:i] + nueva + "\n\n" + t[i:]
    escribir(t, p)


def en_filas(items, maxw, medir, sep=7):
    filas, x = [[]], 0
    for it in items:
        w = min(medir(it), maxw)
        if x + w > maxw and filas[-1]:
            filas.append([])
            x = 0
        filas[-1].append((it, x, w))
        x += w + sep
    return filas


def grafico(lg, s):
    areas, sentido = matriz(lg)
    total = sum(len(c) for _, c in areas)
    cuenta = {k: sum(1 for _, cs in areas for _, c in cs if c.split("/")[0] == k) for k in ESTILO}
    L = Lienzo(lg)
    L.rect(16, 16, 968, 60, "#1f2328")
    L.texto(32, 43, f"✅ {s['title']} · {s['sub']}", 16, "#ffffff", True, maxw=930)
    L.texto(32, 64, f"{s['form']} · {s['years']}", 12, "#c9d1d9", maxw=930)
    y = 86

    # identidad principal
    tarjetas = [(partir(lg, nombre(r, s), 12.5, 205, True), partir(lg, s[d], 11, 206)) for r, d in IDENTIDAD]
    alto = 18 + max(len(r) * 17 + len(d) * 15 for r, d in tarjetas) + 8
    L.rect(16, y, 968, alto + 44, "#dafbe1", "#1a7f37")
    L.texto(30, y + 23, f"🎯 {s['h_id']} · {s['h_id_sub']}", 13, "#0f3d1e", True, maxw=940)
    for i, (r, d) in enumerate(tarjetas):
        x = 30 + i * 236
        L.rect(x, y + 34, 228, alto, "#ffffff", "#1a7f37")
        for j, t in enumerate(r):
            L.texto(x + 10, y + 54 + j * 17, t, 12.5, "#0f3d1e", True, maxw=210)
        for j, t in enumerate(d):
            L.texto(x + 10, y + 56 + len(r) * 17 + j * 15, t, 11, maxw=210)
    y += alto + 54

    def bloque(y, titulo, items, fondo, borde, tinta, destacado=None):
        filas = en_filas(items, 940, lambda t: ancho(lg, t, 11.5, t == destacado) + 22)
        h = 38 + len(filas) * 29
        L.rect(16, y, 968, h, fondo, borde)
        L.texto(30, y + 23, titulo, 13, tinta, True, maxw=940)
        for j, f in enumerate(filas):
            for t, x, w in f:
                d = t == destacado
                L.rect(30 + x, y + 34 + j * 29, w, 23, borde if d else "#ffffff", borde, 11)
                L.texto(30 + x + w / 2, y + 50 + j * 29, t, 11.5, "#ffffff" if d else "#1f2328", d, "middle", maxw=w - 14)
        return y + h + 10

    exp = [nombre(c, s) for c in EXPANSION]
    y = bloque(y, f"↗ {s['h_exp']} · {s['n_roles'].format(n=len(exp))}", exp, "#ddf4ff", "#0969da", "#0a3069", exp[0])
    comp = [nombre(c, s) for c in COMPLEMENTO]
    y = bloque(y, f"⚙️ {s['h_comp']} · {s['n_roles'].format(n=len(comp))}", comp, "#fbefff", "#8250df", "#3b1d73")

    # gestión: encabezado
    L.rect(16, y, 968, 36, "#1f2328")
    L.texto(30, y + 23, f"🧭 {s['h_mgmt']} · {s['n_mgmt'].format(n=total, m=len(areas))}", 13, "#ffffff", True, maxw=940)
    y += 44

    # leyenda: una fila por sigla, con su categoría y su significado
    claves = [(k, partir(lg, f"{sentido[k][0]} ({cuenta[k]})", 12, 215, True), partir(lg, sentido[k][1], 11.5, 616)) for k in ESTILO]
    altos = [max(34, 17 + max(len(n), len(d)) * 15) for _, n, d in claves]
    combo = partir(lg, s["combo"], 11.5, 790)
    alto_combo = max(34, 17 + len(combo) * 15)
    h = 36 + sum(altos) + alto_combo + 6
    L.rect(16, y, 968, h, "#ffffff", "#bf8700", extra=' style="stroke-width:2.5"')
    L.texto(30, y + 24, f"📖 {s['h_legend']}", 14, "#4d2d00", True, maxw=940)
    yy = y + 36
    for (k, nom, sig), alto_f in zip(claves, altos):
        bg, bd, tx, _ = ESTILO[k]
        L.linea(30, yy, 970, yy, "#d0d7de", 1)
        L.rect(30, yy + 6, 58, 23, bg, bd, 11)
        L.texto(59, yy + 22, k, 12.5, tx, True, "middle")
        for j, t in enumerate(nom):
            L.texto(102, yy + 22 + j * 15, t, 12, "#1f2328", True, maxw=220)
        for j, t in enumerate(sig):
            L.texto(342, yy + 22 + j * 15, t, 11.5, "#1f2328", maxw=624)
        yy += alto_f
    L.linea(30, yy, 970, yy, "#d0d7de", 1)
    for i, k in enumerate(("CT/PP", "PP/OD")):
        bg, bd, tx, _ = ESTILO[k.split("/")[0]]
        L.rect(30 + i * 66, yy + 6, 58, 23, bg, bd, 11)
        L.texto(59 + i * 66, yy + 22, k, 11.5, tx, True, "middle", maxw=50)
    for j, t in enumerate(combo):
        L.texto(170, yy + 22 + j * 15, t, 11.5, "#1f2328", maxw=796)
    y += h + 10

    # áreas en dos columnas
    alt, cols = [y, y], [[], []]
    for i, (titulo, cargos) in enumerate(areas):
        filas = en_filas(cargos, 456, lambda c: ancho(lg, c[0], 11) + ancho("es", c[1], 9, True) + 26)
        tit = partir(lg, f"{i + 1}. {titulo} · {len(cargos)}", 12.5, 450, True)
        h = 17 + len(tit) * 17 + len(filas) * 27
        k = 0 if alt[0] <= alt[1] else 1
        cols[k].append((tit, filas, alt[k], h))
        alt[k] += h + 8
    fondo = max(alt)
    for k, col in enumerate(cols):
        x0 = 16 + k * 488
        for n, (tit, filas, yy, h) in enumerate(col):
            if n == len(col) - 1:
                h = fondo - 8 - yy
            L.rect(x0, yy, 480, h, "#f6f8fa", "#d0d7de")
            for j, t in enumerate(tit):
                L.texto(x0 + 12, yy + 21 + j * 17, t, 12.5, "#24292f", True, maxw=456)
            base = yy + 13 + len(tit) * 17
            for j, f in enumerate(filas):
                for (cargo, codigo), x, w in f:
                    bg, bd, tx, cc = ESTILO[codigo.split("/")[0]]
                    wc = ancho("es", codigo, 9, True)
                    L.rect(x0 + 12 + x, base + j * 27, w, 22, bg, bd, 10)
                    L.texto(x0 + 20 + x, base + 15 + j * 27, cargo, 11, tx, maxw=w - wc - 22)
                    L.texto(x0 + 12 + x + w - 8, base + 15 + j * 27, codigo, 9, cc, True, "end")
    y = fondo
    nota = partir(lg, "⚠️ " + s["note"], 11.5, 920)
    h = 15 + len(nota) * 17
    L.rect(16, y, 968, h, "#fff8c5", "#9a6700", extra=' stroke-dasharray="6 4"')
    for j, t in enumerate(nota):
        L.texto(500, y + 21 + j * 17, t, 11.5, "#4d2d00", ancla="middle", maxw=940)
    y += h + 16
    desc = " · ".join([nombre(r, s) for r, _ in IDENTIDAD] + exp + comp + [s["n_mgmt"].format(n=total, m=len(areas))])
    return L.svg(y, f"✅ {s['title']}", desc)


def main():
    textos = cadenas("scope_i18n")
    idiomas = sys.argv[1:] or LANGS
    for lg in idiomas:
        actualizar_matriz(lg, textos[lg])
        guardar_grafico("scope", lg, grafico(lg, textos[lg]))
    sellar()
    print("alcance profesional:", len(idiomas), "idiomas")


if __name__ == "__main__":
    main()
