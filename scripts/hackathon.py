#!/usr/bin/env python3
"""Hackatón NASA Space Apps 2026: genera el gráfico (docs/img/hackathon.<idioma>.svg)
y el documento detallado (docs/HACKATHON.<idioma>.md) en los 22 idiomas.

Los textos traducidos viven en scripts/hackathon_i18n/*.txt. Los hechos (horas,
versiones, referencias y tecnologías) salen de la documentación publicada en
https://github.com/vladimiracunadev-create/spherex-releases

    python3 scripts/hackathon.py
"""
import sys

from graphic_names import main as sellar
from svgkit import LANGS, Lienzo, ancho, cabecera_doc, cadenas, escribir, guardar_grafico, insignia, partir, sf

GH = "https://github.com/vladimiracunadev-create/"
TEAM = "https://github.com/mauriciovalenzuela742/SPHEREX"
APP = "https://spherex-planet-x-tau.vercel.app/"
DL = "https://vladimiracunadev-create.github.io/spherex-releases/"
REL = GH + "spherex-releases"
# versión, hora de Santiago, día, horas desde el inicio (sábado 10:00)
RELEASES = [("v0.1.0", "21:48", "sat", 11.8), ("v0.2.0", "22:13", "sat", 12.22), ("v0.3.0", "23:47", "sat", 13.78),
            ("v0.3.1", "00:24", "sun", 14.4), ("v0.4.0", "06:58", "sun", 20.97), ("v0.4.1", "09:51", "sun", 23.85), ("v0.4.2", "10:44", "sun", 24.73)]
TECH = ["Python 3.11", "FastAPI", "pyvo", "astropy", "numpy", "scipy", "React", "TypeScript", "Vite", "Aladin Lite 3.8.2", "PWA", "Tauri 2",
        "Capacitor 6", "Vercel", "GitHub Actions", "SHA-256"]
MINE_REF = ["", "#43 · #44", "#84", "#86", "#71 · #72–#81", "spherex-releases"]
OBJETOS = ["WISE 0855−0714", "Barnard's Star", "Epsilon Indi B", "RW Aurigae", "R Draconis"]
DOCS = ["01_PROYECTO", "02_ARQUITECTURA", "03_API", "04_DATOS_SPHEREX", "05_BACKEND", "07_APPS_NATIVAS_Y_RELEASES", "09_RIESGOS_Y_AUDITORIA", "19_PITCH_Y_ENTREGA"]


def grafico(lg, s):
    L = Lienzo(lg)
    L.rect(16, 16, 968, 60, "#0b1f4d")
    L.texto(32, 43, "🛰️ " + s["title"], 16, "#ffffff", True, maxw=610)
    L.texto(32, 64, "AstroTrack · SPHEREx · Planet X and SPHEREx · Santiago", 12, "#b6c8f0", maxw=610)
    nota = partir(lg, s["g_note"], 11, 300)
    for i, l in enumerate(nota):
        L.texto(968, 51 - (len(nota) - 1) * 8 + i * 16, l, 11, "#e6edf8", cursiva=True, ancla="end", maxw=310)
    kpis = [("6", s["k_team"]), ("25 h", s["k_time"]), ("7", s["k_rel"]), ("10", s["k_find"])]
    hk = 52 + max(len(partir(lg, e, 11, 210)) for _, e in kpis) * 15
    for i, (v, e) in enumerate(kpis):
        x = 16 + i * 244
        L.rect(x, 86, 236, hk, "#f6f8fa", "#d0d7de")
        L.texto(x + 118, 115, v, 24, "#0969da", True, "middle")
        L.parrafo(x + 118, 133, e, 210, 11, "#57606a", ancla="middle", interlinea=15)
    y = 86 + hk + 10

    # desafío
    ls = partir(lg, s["chal"], 11.5, 930)
    h = 34 + len(ls) * 17
    L.rect(16, y, 968, h, "#ddf4ff", "#0969da")
    L.texto(30, y + 22, "🎯 " + s["chal_h"], 13, "#0a3069", True)
    for i, l in enumerate(ls):
        L.texto(30, y + 42 + i * 17, l, 11.5, maxw=940)
    y += h + 10

    # flujo del producto
    cajas = [(s["fl1_t"], s["fl1_d"], False), (s["fl2_t"], s["fl2_d"], True), (s["fl3_t"], s["fl3_d"], False), (s["fl4_t"], s["fl4_d"], False)]
    partes = [(partir(lg, t, 12.5, 190, True), partir(lg, d, 11, 194), m) for t, d, m in cajas]
    hc = 20 + max(len(t) * 17 + len(d) * 15 for t, d, _ in partes) + 24
    resp = partir(lg, "↺ " + s["fl5"], 11, 930)
    apps = partir(lg, "★ " + s["fl_apps"], 11.5, 920, True)
    h = 34 + hc + 14 + len(apps) * 16 + 12 + len(resp) * 15 + 10
    L.rect(16, y, 968, h, "#f6f8fa", "#d0d7de")
    wm = ancho(lg, "★ " + s["mine"], 11, True)
    L.texto(30, y + 22, "⚙️ " + s["flow_h"], 13, "#24292f", True, maxw=900 - wm)
    L.texto(970, y + 22, "★ " + s["mine"], 11, "#bc4c00", True, "end")
    cy = y + 34
    for i, (t, d, mia) in enumerate(partes):
        x = 30 + i * 238
        L.rect(x, cy, 214, hc, "#fff1e5" if mia else "#ffffff", "#bc4c00" if mia else "#8c959f")
        yy = cy + 20
        for j, l in enumerate(t):
            L.texto(x + 107, yy + j * 17, l, 12.5, "#5c2200" if mia else "#24292f", True, "middle", maxw=200)
        yy += len(t) * 17 + 3
        for j, l in enumerate(d):
            L.texto(x + 107, yy + j * 15, l, 11, "#57606a", ancla="middle", maxw=202)
        if mia:
            L.texto(x + 107, cy + hc - 8, "★ " + s["mine"], 11, "#bc4c00", True, "middle")
        if i < 3:
            L.linea(x + 215, cy + hc / 2, x + 232, cy + hc / 2, "#57606a", 2)
            L.flecha(x + 237, cy + hc / 2, "#57606a")
    yy = cy + hc + 8
    L.rect(30, yy, 940, len(apps) * 16 + 12, "#fff1e5", "#bc4c00")
    for i, l in enumerate(apps):
        L.texto(500, yy + 18 + i * 16, l, 11.5, "#5c2200", True, "middle", maxw=920)
    yy += len(apps) * 16 + 26
    for i, l in enumerate(resp):
        L.texto(30, yy + 6 + i * 15, l, 11, "#57606a", cursiva=True, maxw=940)
    y += h + 10

    # mi parte
    tar = []
    for i in range(1, 7):
        tar.append((partir(lg, s[f"m{i}_t"], 12, 440, True), partir(lg, s[f"m{i}_d"], 11, 446)))
    filas = [tar[i:i + 2] for i in range(0, 6, 2)]
    hs = [18 + max(len(t) * 16 + len(d) * 15 for t, d in f) + 8 for f in filas]
    h = 36 + sum(hs) + 8 * 3
    L.rect(16, y, 968, h, "#fff8f1", "#bc4c00")
    L.texto(30, y + 23, "🙋 " + s["m_h"], 13, "#5c2200", True)
    yy = y + 36
    for fi, fila in enumerate(filas):
        for c, (t, d) in enumerate(fila):
            x = 30 + c * 474
            L.rect(x, yy, 466, hs[fi], "#ffffff", "#f0c7a3")
            for j, l in enumerate(t):
                L.texto(x + 12, yy + 20 + j * 16, l, 12, "#5c2200", True, maxw=444)
            for j, l in enumerate(d):
                L.texto(x + 12, yy + 20 + len(t) * 16 + 2 + j * 15, l, 11, maxw=448)
        yy += hs[fi] + 8
    y += h + 10

    # línea de tiempo
    x0, x1 = 50, 950
    pos = lambda horas: x0 + (x1 - x0) * horas / 25
    niveles = [[], [], [], []]
    marcas = []
    for v, hora, dia, hrs in RELEASES:
        x = pos(hrs)
        t = f"{v} · {hora}"
        w = ancho(lg, t, 11) + 8
        cx = min(max(x, 30 + w / 2), 972 - w / 2)
        for n in range(4):
            if all(cx - w / 2 > b or cx + w / 2 < a for a, b in niveles[n]):
                break
        niveles[n].append((cx - w / 2, cx + w / 2))
        marcas.append((x, cx, t, n, dia))
    nota = partir(lg, s["t_note"], 11, 930)
    h = 172 + len(nota) * 15
    L.rect(16, y, 968, h, "#f6f8fa", "#d0d7de")
    L.texto(30, y + 22, "🕰️ " + s["time_h"], 13, "#24292f", True)
    eje = y + 82
    L.linea(x0, eje, x1, eje, "#57606a", 3)
    medianoche = pos(14)
    L.linea(medianoche, eje - 9, medianoche, eje + 9, "#8c959f", 2)
    dy = {0: -14, 1: 26, 2: -34, 3: 46}
    for x, cx, t, n, dia in marcas:
        ty = eje + dy[n]
        L.linea(x, eje, cx, ty + (4 if dy[n] < 0 else -11), "#8c959f", 1)
        L.circulo(x, eje, 5, "#bc4c00" if t.startswith("v0.4.2") else "#0969da")
        L.texto(cx, ty, t, 11, "#1f2328", t.startswith("v0.4.2"), "middle")
    L.circulo(x0, eje, 7, "#1a7f37")
    L.circulo(x1, eje, 7, "#cf222e")
    L.texto(30, eje + 70, "● " + s["t_start"], 11.5, "#1a7f37", True, maxw=450)
    L.texto(970, eje + 70, s["t_end"] + " ●", 11.5, "#cf222e", True, "end", maxw=450)
    for i, l in enumerate(nota):
        L.texto(500, eje + 90 + i * 15, l, 11, "#57606a", cursiva=True, ancla="middle", maxw=940)
    y += h + 10

    # tecnologías
    filas, xx = [[]], 0
    for t in TECH:
        w = ancho("es", t, 11) + 22
        if xx + w > 938 and filas[-1]:
            filas.append([])
            xx = 0
        filas[-1].append((t, xx, w))
        xx += w + 7
    h = 40 + len(filas) * 29
    L.rect(16, y, 968, h, "#fbefff", "#8250df")
    L.texto(30, y + 22, "🧰 " + s["tech_h"], 13, "#3b1d73", True)
    for j, f in enumerate(filas):
        for t, x, w in f:
            L.rect(30 + x, y + 34 + j * 29, w, 22, "#ffffff", "#c8a8f0", 11)
            L.texto(30 + x + w / 2, y + 49 + j * 29, t, 11, ancla="middle")
    y += h + 10

    lim = partir(lg, "⚠️ " + s["limits"], 11.5, 930)
    h = 18 + len(lim) * 17
    L.rect(16, y, 968, h, "#fff8c5", "#9a6700", extra=' stroke-dasharray="6 4"')
    for j, t in enumerate(lim):
        L.texto(30, y + 23 + j * 17, t, 11.5, "#4d2d00", maxw=938)
    y += h + 16
    desc = " · ".join([s["chal"]] + [s[f"m{i}_t"] for i in range(1, 7)] + [s["limits"]])
    return L.svg(y, "🛰️ " + s["title"], desc)


def documento(lg, s):
    L = cabecera_doc(lg, "HACKATHON", "🛰️ " + s["title"])
    L += [" ".join([insignia(s["k_team"], 6, "0969da"), insignia(s["k_time"], "25 h", "8250df"), insignia(s["k_rel"], 7, "1a7f37"), insignia(s["k_find"], 10, "bc4c00")]),
          "", f"🌐 [{s['b_app']}]({APP}) · 📦 [{s['b_dl']}]({DL}) · 🏷️ [spherex-releases]({REL}) · 👥 [{s['b_repo']}]({TEAM})", "", "</div>", "",
          f"> {s['intro']}", "", f"## 🎯 {s['chal_h']}", "", s["chal"], "", f"| {s['th_field']} | {s['th_value']} |", "|---|---|"]
    for k in ("event", "chal", "dates", "pitch", "ai", "judge"):
        L.append(f"| **{s['f_' + k]}** | {s['v_' + k]} |")
    L += ["", f"## 🔭 {s['d_h_what']}", "", f"- {s['w1']}", f"- {s['w2']}", f"- {s['w3']}", f"- {s['w4']}", "",
          f"## 🌟 {s['d_h_test']}", "", s["test_intro"], "", f"| {s['th_obj']} | {s['th_type']} | {s['th_see']} |", "|---|---|---|"]
    for i, o in enumerate(OBJETOS, 1):
        L.append(f"| **{o}** | {s[f'ob{i}_t']} | {s[f'ob{i}_s']} |")
    L += ["", f"## 🏗️ {s['d_h_arch']}", "", "```mermaid", "flowchart LR", '  U["RA · Dec"] --> V["React + Aladin Lite"]',
          '  V -->|A| H["IRSA HiPS"]', '  V -->|B| B["FastAPI"]', '  B --> C[("cache")]', '  B --> S["IRSA SIA2"]', '  B -->|PNG| V', "```", "",
          f"- **A** — {s['arch_a']}", f"- **B** — {s['arch_b']}", "", f"| {s['th_dec']} | {s['th_why']} |", "|---|---|"]
    for i in range(1, 5):
        L.append(f"| **{s[f'dc{i}']}** | {s[f'dc{i}w']} |")
    L += ["", f"## 👥 {s['d_h_team']}", "", s["team_intro"], "", f"| {s['th_code']} | {s['th_does']} |", "|:-:|---|"]
    for i, c in enumerate(["D1", "D2", "V1", "V2", "C", "N"], 1):
        L.append(f"| {'**D1** ★' if c == 'D1' else c} | {s[f'ro{i}']} |")
    L += ["", '<a id="mine"></a>', "", f"## 🙋 {s['d_h_mine']}", "", f"| {s['th_does']} | {s['th_what']} | {s['th_pr']} |", "|---|---|---|"]
    enlaces = ["`/api/epochs`", f"[#43]({TEAM}/pull/43) · [#44]({TEAM}/pull/44)", f"[#84]({TEAM}/pull/84)", f"[#86]({TEAM}/pull/86)",
               f"[#71]({TEAM}/pull/71) · [#72–#81]({TEAM}/issues)", f"[spherex-releases]({REL})"]
    for i in range(1, 7):
        L.append(f"| **{s[f'm{i}_t']}** | {s[f'm{i}_d']} | {enlaces[i - 1]} |")
    L += ["", f"## 🕰️ {s['d_h_time']}", "", s["time_intro"], "", f"| {s['th_ver']} | {s['th_when']} | {s['th_what']} |", "|---|---|---|",
          f"| 🟢 | {s['day_sat']} · 10:00 | {s['t_start']} |"]
    for i, (v, hora, dia, _) in enumerate(RELEASES, 1):
        L.append(f"| [**{v}**]({REL}/releases/tag/{v}) | {s['day_' + dia]} · {hora} | {s[f'rv{i}']} |")
    L += [f"| 🔴 | {s['day_sun']} · 11:00 | {s['t_end']} |", "", f"## 🧰 {s['d_h_tech']}", "", f"| {s['th_layer']} | |", "|---|---|",
          f"| **{s['ly_back']}** | Python 3.11 · FastAPI · pyvo (SIA2) · astropy (FITS, WCS) · numpy · scipy · pytest · ruff |",
          f"| **{s['ly_view']}** | React 18 · TypeScript · Vite · Aladin Lite 3.8.2 |",
          f"| **{s['ly_apps']}** | PWA · Tauri 2 (Windows, macOS, Linux) · Capacitor 6 (Android) |",
          f"| **{s['ly_deploy']}** | Vercel · GitHub Actions · GitHub Releases · GitHub Pages · SHA-256 |",
          f"| **{s['ly_sources']}** | [NASA/IPAC IRSA](https://irsa.ipac.caltech.edu/) (`spherex_dr1`, `spherex_qr3`) · [SIMBAD](https://simbad.cds.unistra.fr/) · Gaia · [SPHEREx](https://spherex.caltech.edu/) |",
          "", f"## 🎤 {s['d_h_deliv']}", "", f"- {s['dv1']}", f"- {s['dv2']}", f"- {s['dv3']}", "",
          f"## 🔁 {s['d_h_learn']}", "", s["learn_intro"], "", f"**✅ {s['keep']}**", "", f"- {s['k1']}", f"- {s['k2']}", f"- {s['k3']}", "",
          f"**🔧 {s['improve']}**", "", f"- {s['i1']}", f"- {s['i2']}", f"- {s['i3']}", f"- {s['i4']}", "",
          f"## 🤖 {s['d_h_ai']}", "", s["ai_text"], "", f"## 🚧 {s['d_h_limits']}", "", f"- {s['l1']}", f"- {s['l2']}", f"- {s['l3']}", f"- {s['l4']}", "",
          f"## 📚 {s['d_h_more']}", "", s["more_intro"], ""]
    for i, d in enumerate(DOCS, 1):
        L.append(f"- [{s[f'doc{i}']}]({REL}/blob/main/documentacion/{d}.md)")
    L.append("")
    return "\n".join(L)


def main():
    textos = cadenas("hackathon_i18n")
    idiomas = sys.argv[1:] or LANGS
    for lg in idiomas:
        guardar_grafico("hackathon", lg, grafico(lg, textos[lg]))
        escribir(documento(lg, textos[lg]), "docs", f"HACKATHON{sf(lg)}.md")
    sellar()
    print("hackatón:", len(idiomas), "idiomas")


if __name__ == "__main__":
    main()
