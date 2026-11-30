#!/usr/bin/env python3
"""Alcance educacional: genera el gráfico (docs/img/education.<idioma>.svg) y el
documento detallado (docs/EDUCATION.<idioma>.md) en los 22 idiomas.

- Las clases de cada programa se leen de la tabla de currículos de
  docs/ECOSYSTEM.md, de modo que gráfico y documento cuadran con el contador.
- Los nombres de los programas se toman de la tabla del ECOSYSTEM de cada idioma.
- Los textos traducidos viven en scripts/education_i18n/*.txt.
- Los datos de cada programa (partes, horas, formatos, evidencia, estado) están
  en PROGRAMAS, tomados de lo que declara su propio repositorio.

    python3 scripts/education.py
"""
import re

from graphic_names import main as sellar
from svgkit import LANGS, Lienzo, ancho, cabecera_doc, cadenas, escribir, guardar_grafico, insignia, leer, miles, partir, sf

GH = "https://github.com/vladimiracunadev-create/"

# área: (emoji, fondo, borde, texto, repositorios)
AREAS = {
    "soft": ("💻", "#ddf4ff", "#0969da", "#0a3069", ["modern-software-engineering-program", "polyglot-programming-labs", "framework-ecosystems-labs",
                                                    "database-systems-labs", "python-data-science-program", "computational-mathematics-program"]),
    "ai": ("🧠", "#fbefff", "#8250df", "#3b1d73", ["artificial-intelligence-evolution-program", "neural-network-training-labs", "multi-cloud-engineering-program",
                                                  "modern-cybersecurity-program", "blockchain-learning-path", "modern-gamedev-program"]),
    "biz": ("🏢", "#fff1e5", "#bc4c00", "#5c2200", ["modern-business-creation-program", "finance-and-banking-evolution-program",
                                                    "marketing-sales-growth-evolution-program", "executive-leadership-founder-program"]),
    "teach": ("🎓", "#ffeff7", "#bf3989", "#5c1541", ["education-pedagogy-learning-sciences-program", "psychometrics-and-assessment-program"]),
    "sci": ("🔭", "#fff8c5", "#9a6700", "#4d2d00", ["astronomy-astrophysics-space-sciences-aerospace-engineering-learning-program",
                                                    "architecture-built-environment-learning-program", "machine-operator-program"]),
    "school": ("🏫", "#dafbe1", "#1a7f37", "#0f3d1e", ["chilean-school-learning-path"]),
}
ORDEN = ["school", "teach", "soft", "ai", "biz", "sci"]

# repo: (partes, horas, formatos, [(cantidad, clave de unidad)], estado)
# formatos: w web · n notebooks · l laboratorios ejecutables · a app sin conexión · p manual PDF · g glosario · m exportable a LMS
PROGRAMAS = {
    "chilean-school-learning-path": ("12 {u_levels}", "", "w", [(4152, "u_oa"), (149, "u_guides")], "s_human"),
    "education-pedagogy-learning-sciences-program": ("25 {u_parts}", "750", "wgm", [(60, "u_activities"), (325, "u_diagrams"), (14, "u_routes")], "s_evid"),
    "psychometrics-and-assessment-program": ("20 {u_parts}", "", "l", [(5, "u_instruments"), (344, "u_items"), (140, "u_sheets")], "s_peer"),
    "modern-software-engineering-program": ("51 {u_parts}", "", "w", [(47, "u_routes"), (8, "u_stages")], "s_repo"),
    "polyglot-programming-labs": ("", "", "wl", [(1360, "u_impl"), (10, "u_langs")], "s_ci"),
    "framework-ecosystems-labs": ("12 {u_parts}", "", "wl", [(113, "u_built"), (205, "u_sources")], "s_building"),
    "database-systems-labs": ("15 {u_parts}", "230", "wlg", [(27, "u_engines"), (120, "u_sources"), (150, "u_tests")], "s_ci"),
    "python-data-science-program": ("9 {u_parts}", "", "wnla", [(232, "u_lessons_app")], "s_repo"),
    "computational-mathematics-program": ("18 {u_parts}", "", "wng", [(360, "u_demos"), (1080, "u_notebooks"), (489, "u_terms")], "s_ci"),
    "artificial-intelligence-evolution-program": ("15 {u_parts}", "", "wna", [(708, "u_notebooks"), (148, "u_papers")], "s_repo"),
    "neural-network-training-labs": ("7 {u_modules}", "214", "wn", [(93, "u_notebooks")], "s_repo"),
    "multi-cloud-engineering-program": ("24 {u_parts}", "1288", "wlp", [(288, "u_labs"), (1032, "u_sources")], "s_repo"),
    "modern-cybersecurity-program": ("22 {u_parts}", "", "wap", [(7, "u_certs")], "s_ci"),
    "blockchain-learning-path": ("", "", "wla", [(91, "u_practices"), (508, "u_tests")], "s_ci"),
    "modern-gamedev-program": ("22 {u_parts}", "", "wl", [(10, "u_labs"), (301, "u_checks")], "s_ci"),
    "modern-business-creation-program": ("24 {u_parts}", "", "wpg", [(360, "u_diagrams"), (1251, "u_terms"), (1548, "u_pages")], "s_repo"),
    "finance-and-banking-evolution-program": ("", "534", "wl", [(27, "u_cases"), (298, "u_tests")], "s_repo"),
    "marketing-sales-growth-evolution-program": ("24 {u_parts}", "", "wa", [(17, "u_routes"), (1012, "u_metrics")], "s_repo"),
    "executive-leadership-founder-program": ("24 {u_parts}", "720", "wl", [(24, "u_cases"), (96, "u_labs"), (39, "u_templates")], "s_repo"),
    "astronomy-astrophysics-space-sciences-aerospace-engineering-learning-program": ("12 {u_areas} · 133 {u_blocks}", "", "wa", [(23, "u_sims"), (10, "u_workshops"), (24, "u_routes")], "s_e0"),
    "architecture-built-environment-learning-program": ("84 {u_parts}", "", "wa", [(60, "u_sessions"), (35, "u_routes")], "s_repo"),
    "machine-operator-program": ("41 {u_modules}", "502", "l", [(41, "u_machines")], "s_nosim"),
}
ICONO_FMT = {"w": "🌐", "n": "📓", "l": "🧪", "a": "📱", "p": "📄", "g": "📖", "m": "🏫"}
APPS = [("🎻", "violin-adventure", "app_violin", "24", "6"), ("🎸", "guitarra-adventure", "app_guitar", "24", "6"), ("🧣", "panuelo-al-viento-cueca-app", "app_cueca", "24", "8")]
ROLES = [("r_trainer", "CT/PP"), ("r_design", "CT/PP"), ("r_facil", "CT/PP"), ("r_coord", "PP"), ("r_teacher", "PP")]


def clases_es():
    sec = re.search(r"\n## 📚(.*?)\n## ", leer("docs", "ECOSYSTEM.md"), re.S).group(1)
    out = {}
    for l in sec.split("\n"):
        m = re.match(r"\| \[.*?\]\(" + re.escape(GH) + r"([\w\-.]+)\) \| ([\d.]+) \|", l)
        if m:
            out[m.group(1)] = int(m.group(2).replace(".", ""))
    return out


def nombres(lg):
    t = leer("docs", f"ECOSYSTEM{sf(lg)}.md")
    out = {}
    for m in re.finditer(r"^\| \[(.*?)\]\(" + re.escape(GH) + r"([\w\-.]+)\) \|", t, re.M):
        n = m.group(1).replace("**", "")
        n = re.sub(r"^[^\w(]+", "", n).strip()
        out.setdefault(m.group(2), n)
    return out


def grafico(lg, s, cl, nom):
    L = Lienzo(lg)
    total = sum(cl.values())
    por_area = {a: sum(cl[r] for r in AREAS[a][4]) for a in AREAS}
    L.rect(16, 16, 968, 44, "#1f2328")
    L.texto(32, 43, "🎓 " + s["title"], 15, "#ffffff", True, maxw=560)
    L.texto(968, 42, s["g_note"], 11, "#c9d1d9", cursiva=True, ancla="end", maxw=370)
    kpis = [(str(len(cl)), s["k_prog"]), (miles(total, lg), s["k_class"]), (str(len(AREAS)), s["k_areas"]), (str(len(APPS)), s["k_apps"])]
    hk = 52 + max(len(partir(lg, e, 11, 210)) for _, e in kpis) * 15
    for i, (v, e) in enumerate(kpis):
        x = 16 + i * 244
        L.rect(x, 72, 236, hk, "#f6f8fa", "#d0d7de")
        L.texto(x + 118, 101, v, 24, "#0969da", True, "middle")
        L.parrafo(x + 118, 119, e, 210, 11, "#57606a", ancla="middle", interlinea=15)
    y = 72 + hk + 12

    def contenido(a):
        """Líneas de cada tarjeta de área: (texto, tamaño, color, cursiva, sangría)."""
        ls = [(l, 11, "#57606a", True, 0) for l in partir(lg, s[f"a_{a}_who"], 11, 448)]
        for r in sorted(AREAS[a][4], key=lambda r: -cl[r]):
            for i, l in enumerate(partir(lg, f"{nom[r]} · {miles(cl[r], lg)}", 11.5, 434)):
                ls.append((("• " if i == 0 else "  ") + l, 11.5, "#1f2328", False, 0))
        if a == "school":
            for k in ("g_school1", "g_school2", "g_school3"):
                for i, l in enumerate(partir(lg, s[k], 11, 424)):
                    ls.append((l, 11, "#0f3d1e", False, 14))
        for i, l in enumerate(partir(lg, s[f"a_{a}_use"], 11, 436)):
            ls.append((("→ " if i == 0 else "    ") + l, 11, AREAS[a][3], False, 0))
        return ls

    cols, alt = [[], []], [y, y]
    for a in ORDEN:
        ls = contenido(a)
        h = 52 + len(ls) * 16
        c = 0 if alt[0] <= alt[1] else 1
        cols[c].append((a, ls, alt[c], h))
        alt[c] += h + 10
    fondo = max(alt)
    for c, col in enumerate(cols):
        x = 16 + c * 488
        for i, (a, ls, yy, h) in enumerate(col):
            if i == len(col) - 1:
                h = fondo - 10 - yy
            em, bg, bd, tx, _ = AREAS[a]
            L.rect(x, yy, 480, h, bg, bd)
            cifra = f"{miles(por_area[a], lg)} · {round(100 * por_area[a] / total)}%"
            wc = ancho(lg, cifra, 12, True)
            L.texto(x + 14, yy + 22, f"{em} {s[f'a_{a}']}", 13, tx, True, maxw=440 - wc)
            L.texto(x + 466, yy + 22, cifra, 12, tx, True, "end")
            L.rect(x + 14, yy + 30, 452, 5, "#ffffff", rx=2)
            L.rect(x + 14, yy + 30, max(5, 452 * por_area[a] / total), 5, bd, rx=2)
            for j, (t, tam, col_t, cur, sang) in enumerate(ls):
                L.texto(x + 14 + sang, yy + 52 + j * 16, t, tam, col_t, cursiva=cur, maxw=452 - sang)
    y = fondo + 2

    # cómo se aprende
    chips, fila, xx = [[]], 0, 0
    for k, ic in ICONO_FMT.items():
        t = f"{ic} {s['f_' + k]}"
        w = ancho(lg, t, 11) + 20
        if xx + w > 940 and chips[-1]:
            chips.append([])
            xx = 0
        chips[-1].append((t, xx, w))
        xx += w + 8
    h = 40 + len(chips) * 30
    L.rect(16, y, 968, h, "#f6f8fa", "#d0d7de")
    L.texto(30, y + 22, "🧭 " + s["h_formats"], 13, "#24292f", True)
    for j, f in enumerate(chips):
        for t, x0, w in f:
            L.rect(30 + x0, y + 34 + j * 30, w, 22, "#ffffff", "#d0d7de", 11)
            L.texto(30 + x0 + w / 2, y + 49 + j * 30, t, 11, ancla="middle")
    y += h + 10

    # respaldo y aplicaciones
    izq = []
    for k in ("p1", "p2", "p3", "p4"):
        for i, l in enumerate(partir(lg, s[k], 11.5, 560)):
            izq.append(("✔ " if i == 0 else "    ") + l)
    der = []
    for em, repo, clave, lec, mundos in APPS:
        der += [(t, i == 0) for i, t in enumerate(partir(lg, f"{em} {s[clave]} · {lec} {s['u_lessons']}", 11.5, 326))]
    der += [(t, False) for t in partir(lg, "🧭 " + s["g_compass"], 11.5, 326)]
    h = 40 + max(len(izq), len(der)) * 17
    L.rect(16, y, 600, h, "#dafbe1", "#1a7f37")
    L.texto(30, y + 22, "✅ " + s["h_proof"], 13, "#0f3d1e", True, maxw=570)
    for j, t in enumerate(izq):
        L.texto(30, y + 44 + j * 17, t, 11.5, maxw=574)
    L.rect(624, y, 360, h, "#fbefff", "#8250df")
    L.texto(638, y + 22, "🎵 " + s["h_apps"], 13, "#3b1d73", True, maxw=332)
    for j, (t, _) in enumerate(der):
        L.texto(638, y + 44 + j * 17, t, 11.5, maxw=332)
    y += h + 10
    lim = partir(lg, "⚠️ " + s["g_limits"], 11.5, 930)
    h = 18 + len(lim) * 17
    L.rect(16, y, 968, h, "#fff8c5", "#9a6700", extra=' stroke-dasharray="6 4"')
    for j, t in enumerate(lim):
        L.texto(30, y + 23 + j * 17, t, 11.5, "#4d2d00", maxw=938)
    y += h + 16
    desc = " · ".join([f"{len(cl)} {s['k_prog']}", f"{miles(total, lg)} {s['k_class']}"] + [f"{s['a_' + a]} {miles(por_area[a], lg)}" for a in ORDEN])
    return L.svg(y, "🎓 " + s["title"], desc)


def documento(lg, s, cl, nom):
    total = sum(cl.values())
    por_area = {a: sum(cl[r] for r in AREAS[a][4]) for a in AREAS}
    n = lambda v: miles(v, lg)
    horas = sum(int(p[1]) for p in PROGRAMAS.values() if p[1])
    con_horas = sum(1 for p in PROGRAMAS.values() if p[1])
    L = cabecera_doc(lg, "EDUCATION", "🎓 " + s["title"])
    L += [" ".join([insignia(s["k_prog"], len(cl), "0969da"), insignia(s["k_class"], n(total), "1a7f37"),
                    insignia(s["k_hours"], n(horas), "9a6700"), insignia(s["k_apps"], len(APPS), "8250df")]), "", "</div>", "",
          f"> {s['intro']}", "", f"## 🗺️ {s['h_map']}", "",
          f"| {s['th_area']} | {s['th_who']} | {s['th_progs']} | {s['th_class']} | % |", "|---|---|---:|---:|---:|"]
    for a in ORDEN:
        L.append(f"| [{AREAS[a][0]} **{s['a_' + a]}**](#{a}) | {s[f'a_{a}_who']} | {len(AREAS[a][4])} | {n(por_area[a])} | {round(100 * por_area[a] / total)} |")
    L += [f"| **{s['total']}** | | **{len(cl)}** | **{n(total)}** | 100 |", "", f"## 🔑 {s['h_key']}", "",
          " · ".join(f"{ic} {s['f_' + k]}" for k, ic in ICONO_FMT.items()), "",
          f"{s['key_state']}", "", "| | |", "|---|---|"]
    for k in ("s_ci", "s_evid", "s_human", "s_peer", "s_e0", "s_building", "s_nosim", "s_repo"):
        L.append(f"| **{s[k]}** | {s[k + '_d']} |")
    L.append("")
    for a in ORDEN:
        L += [f'<a id="{a}"></a>', "", f"## {AREAS[a][0]} {s['a_' + a]} · {n(por_area[a])}", "", f"**{s['th_who']}:** {s[f'a_{a}_who']}", "",
              f"**{s['th_use']}:** {s[f'a_{a}_use']}", "",
              f"| {s['th_prog']} | {s['th_class']} | {s['th_struct']} | {s['th_format']} | {s['th_evid']} | {s['th_state']} |",
              "|---|---:|---|:-:|---|---|"]
        for r in sorted(AREAS[a][4], key=lambda r: -cl[r]):
            partes, h, fmt, ev, estado = PROGRAMAS[r]
            estr = partes.format(**s) if partes else ""
            if h:
                estr = (estr + " · " if estr else "") + f"{n(int(h))} h"
            evid = " · ".join(f"{n(v)} {s[u]}" for v, u in ev)
            L.append(f"| [**{nom[r]}**]({GH}{r}) | {n(cl[r])} | {estr or '—'} | {''.join(ICONO_FMT[c] for c in fmt)} | {evid} | {s[estado]} |")
        L.append("")
        if a == "school":
            L += [f"### {s['h_school']}", "", f"| {s['th_block']} | {s['th_class']} | {s['th_detail']} |", "|---|---:|---|",
                  f"| {s['sc_gen']} | {n(8841)} | 12 {s['u_levels']} |",
                  f"| {s['sc_hc']} | {n(1560)} | 27 {s['u_subjects']} |", f"| {s['sc_tp']} | {n(2745)} | 35 {s['u_specialties']} |",
                  f"| {s['sc_epja']} | {n(1680)} | 17 {s['u_subjects']} |", f"| {s['sc_integr']} | {n(4156)} | {n(4152)} {s['u_oa']} |", "",
                  s["sc_note"], ""]
        if a == "teach":
            L += [f"### {s['h_teach']}", "", f"- {s['t1']}", f"- {s['t2']}", f"- {s['t3']}", f"- {s['t4']}", ""]
    L += [f"## 🎵 {s['h_apps']}", "", f"| {s['th_app']} | {s['u_lessons']} | {s['th_detail']} |", "|---|---:|---|"]
    for em, repo, clave, lec, mundos in APPS:
        L.append(f"| [{em} **{s[clave]}**]({GH}{repo}) | {lec} | {s[clave + '_d']} |")
    L += ["", f"## 🤖 {s['h_data']}", "", s["data_text"], "",
          f"- [**learning-path-datasets**]({GH}learning-path-datasets) · {n(16386)} {s['u_records']} · {n(14589)} train · {n(1797)} eval",
          f"- [**lifelong-learning-ecosystem**]({GH}lifelong-learning-ecosystem) · {s['g_compass']}", "",
          f"## ✅ {s['h_proof']}", "", f"1. {s['p1']}", f"2. {s['p2']}", f"3. {s['p3']}", f"4. {s['p4']}", "",
          s["hours_note"].replace("{h}", n(horas)).replace("{p}", str(con_horas)), "",
          f"## 👤 {s['h_roles']}", "", s["roles_intro"], "", f"| {s['th_role']} | {s['th_fit']} | {s['th_gap']} |", "|---|:-:|---|"]
    for k, c in ROLES:
        L.append(f"| **{s[k]}** | {c} | {s[k + '_gap']} |")
    L += ["", f"👉 [{s['l_roles']}](../PROFESIONAL_ROLES{sf(lg)}.md)", "", f"## 🚧 {s['h_limits']}", "",
          f"- {s['x1']}", f"- {s['x2']}", f"- {s['x3']}", f"- {s['x4']}", "", f"## ➡️ {s['h_next']}", "",
          f"- [{s['l_curricula']}](ECOSYSTEM{sf(lg)}.md#curricula)", f"- [{s['l_learner']}](guides/LEARNER{sf(lg)}.md)", ""]
    return "\n".join(L)


def main():
    cl = clases_es()
    repos = {r for a in AREAS.values() for r in a[4]}
    if repos != set(cl) or repos != set(PROGRAMAS):
        raise SystemExit(f"programas sin clasificar: {set(cl) ^ repos} {repos ^ set(PROGRAMAS)}")
    textos = cadenas("education_i18n")
    import sys
    idiomas = [a for a in sys.argv[1:]] or LANGS
    for lg in idiomas:
        nom = nombres(lg)
        guardar_grafico("education", lg, grafico(lg, textos[lg], cl, nom))
        escribir(documento(lg, textos[lg], cl, nom), "docs", f"EDUCATION{sf(lg)}.md")
    sellar()
    print("alcance educacional:", len(idiomas), "idiomas |", len(cl), "programas |", sum(cl.values()), "clases")


if __name__ == "__main__":
    main()
