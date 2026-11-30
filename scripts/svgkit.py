"""Utilidades comunes de los generadores de gráficos y documentos del perfil.

Cada gráfico se compone en coordenadas de izquierda a derecha; en árabe y persa
se refleja automáticamente. El texto se mide con una fuente que contenga la
escritura de cada idioma, para ajustar las líneas sin desbordar las cajas.
Requiere Pillow y opencc-python-reimplemented (chino tradicional).
"""
import glob
import os
import re
import xml.etree.ElementTree as ET

from PIL import ImageFont

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANGS = ["es", "en", "pt", "it", "fr", "zh", "zh-TW", "ja", "ko", "tr", "ru", "vi", "th", "de", "uk", "pl", "ar", "fa", "id", "nl", "hi", "el"]
RTL = {"ar", "fa"}
FAMILIA = ("system-ui,-apple-system,'Segoe UI',Roboto,'Noto Sans','Noto Sans CJK SC','Noto Sans Arabic',"
           "'Noto Sans Thai','Noto Sans Devanagari',Arial,sans-serif")
_WIN = r"C:\Windows\Fonts"
_POR_IDIOMA = {"zh": ("msyh.ttc", "msyhbd.ttc"), "zh-TW": ("msjh.ttc", "msjhbd.ttc"), "ja": ("YuGothM.ttc", "YuGothB.ttc"),
               "ko": ("malgun.ttf", "malgunbd.ttf"), "th": ("LeelawUI.ttf", "LeelaUIb.ttf"), "hi": ("Nirmala.ttc", "Nirmala.ttc")}
_cache = {}


def sf(lg):
    return "" if lg == "es" else "." + lg


def leer(*ruta):
    return open(os.path.join(RAIZ, *ruta), encoding="utf-8").read()


def escribir(texto, *ruta):
    open(os.path.join(RAIZ, *ruta), "w", encoding="utf-8", newline="\n").write(texto)


def cadenas(carpeta):
    """Lee scripts/<carpeta>/*.txt: bloques «@@ idioma» con líneas «clave|texto»."""
    out = {}
    for f in sorted(glob.glob(os.path.join(RAIZ, "scripts", carpeta, "*.txt"))):
        lg = None
        for linea in open(f, encoding="utf-8").read().split("\n"):
            if linea.startswith("@@ "):
                lg = linea[3:].strip()
                out[lg] = {}
            elif "|" in linea and lg:
                k, v = linea.split("|", 1)
                out[lg][k.strip()] = v.strip()
    if "zh-TW" not in out and "zh" in out:  # chino tradicional a partir del simplificado
        from opencc import OpenCC
        cc = OpenCC("s2twp")
        out["zh-TW"] = {k: cc.convert(v).replace("可擴充套件", "可擴充") for k, v in out["zh"].items()}  # «扩展» no es un complemento
    base = set(out["es"])
    for lg in LANGS:
        if lg not in out:
            raise SystemExit(f"{carpeta}: falta el idioma {lg}")
        faltan, sobran = base - set(out[lg]), set(out[lg]) - base
        if faltan or sobran:
            raise SystemExit(f"{carpeta}/{lg}: faltan {sorted(faltan)} sobran {sorted(sobran)}")
    return out


def miles(n, lg):
    s = f"{n:,}"
    if lg in ("es", "pt", "it", "de", "id", "nl", "tr", "el", "vi"):
        return s.replace(",", ".")
    if lg in ("fr", "ru", "uk", "pl"):
        return s.replace(",", "\u00a0")
    return s


def fuente(lg, tam, negrita=False):
    k = (lg, tam, negrita)
    if k not in _cache:
        nombres = _POR_IDIOMA.get(lg, ("arial.ttf", "arialbd.ttf"))
        n = nombres[1 if negrita else 0]
        cand = [os.path.join(_WIN, n), os.path.join(_WIN, n.replace(".ttc", ".ttf")), os.path.join(_WIN, "arialbd.ttf" if negrita else "arial.ttf"),
                "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
        _cache[k] = ImageFont.truetype(next(c for c in cand if os.path.exists(c)), tam)
    return _cache[k]


def ancho(lg, s, tam, negrita=False):
    emojis = len(re.findall(r"[\U0001F000-\U0001FAFF\u2600-\u27BF]", s))
    limpio = re.sub(r"[\U0001F000-\U0001FAFF\u2600-\u27BF\uFE0F\u200D]", "", s)
    return fuente(lg, tam, negrita).getlength(limpio) * 1.05 + emojis * tam * 1.35


_PEGADOS = set("，。、；：！？）」』】%％")


def _trozos(lg, s):
    if lg in ("zh", "zh-TW", "ja"):
        t = re.findall(r"[A-Za-z0-9.,+#/×→\-–]+\s*|\s+|.", s)
        out = []
        for x in t:
            if out and x[0] in _PEGADOS:
                out[-1] += x
            else:
                out.append(x)
        return out
    return re.findall(r"\S+\s*", s)


def _clusters(s):
    """Divide en grupos de letra + signos combinantes (para palabras más anchas que la caja)."""
    import unicodedata
    out = []
    for c in s:
        if out and (unicodedata.category(c).startswith("M") or c in "ะาำๅ" or out[-1][-1] in "เแโใไ"):
            out[-1] += c
        else:
            out.append(c)
    return out


def partir(lg, s, tam, maxw, negrita=False):
    lineas, actual = [], ""
    for t in _trozos(lg, s):
        if ancho(lg, (actual + t).rstrip(), tam, negrita) <= maxw:
            actual += t
            continue
        if actual:
            lineas.append(actual.rstrip())
            actual = ""
        if ancho(lg, t.rstrip(), tam, negrita) <= maxw:
            actual = t
        else:
            for c in _clusters(t):
                if actual and ancho(lg, actual + c, tam, negrita) > maxw:
                    lineas.append(actual)
                    actual = ""
                actual += c
    if actual.strip():
        lineas.append(actual.rstrip())
    return lineas or [""]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


class Lienzo:
    def __init__(self, lg, ancho_total=1000):
        self.lg, self.W, self.rtl, self.out = lg, ancho_total, lg in RTL, []

    def rect(self, x, y, w, h, fill, stroke=None, rx=8, extra=""):
        if self.rtl:
            x = self.W - x - w
        s = f' stroke="{stroke}" stroke-width="1.4"' if stroke else ""
        self.out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{rx}" fill="{fill}"{s}{extra}/>')

    def circulo(self, x, y, r, fill, stroke="#ffffff"):
        if self.rtl:
            x = self.W - x
        self.out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')

    def linea(self, x1, y1, x2, y2, color, grosor=1.5, extra=""):
        if self.rtl:
            x1, x2 = self.W - x1, self.W - x2
        self.out.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{grosor}"{extra}/>')

    def flecha(self, x, y, color):
        """Punta de flecha que apunta en el sentido de lectura y termina en x."""
        p = [(x, y), (x - 7, y - 5), (x - 7, y + 5)]
        if self.rtl:
            p = [(self.W - a, b) for a, b in p]
        self.out.append('<path d="M' + " L".join(f"{a:.1f} {b:.1f}" for a, b in p) + f' Z" fill="{color}"/>')

    def texto(self, x, y, s, tam=11, color="#1f2328", negrita=False, ancla="start", cursiva=False, maxw=None):
        if self.rtl:
            x = self.W - x
        a = f' font-size="{tam}" fill="{color}"'
        if negrita:
            a += ' font-weight="bold"'
        if cursiva:
            a += ' font-style="italic"'
        if ancla != "start":
            a += f' text-anchor="{ancla}"'
        # árabe y persa: de derecha a izquierda, salvo textos centrados sin letras de esa escritura («25 h»)
        if self.rtl and (ancla != "middle" or re.search("[\u0600-\u06ff]", s)):
            a += ' direction="rtl"'
            s = "\u200f" + re.sub(r"(?<!\w)/(?=\w)", "\u200e/", s)  # las rutas /api/... conservan su barra delante
            s = re.sub(r"\d+\.x→\d+\.x", lambda m: "\u2066" + m.group(0) + "\u2069", s)  # «5.x→8.x» se lee de izquierda a derecha
        if maxw and ancho(self.lg, s, tam, negrita) > maxw:
            a += f' textLength="{maxw:.0f}" lengthAdjust="spacingAndGlyphs"'
        self.out.append(f'<text x="{x:.1f}" y="{y:.1f}"{a}>{esc(s)}</text>')

    def parrafo(self, x, y, s, maxw, tam=11, color="#1f2328", negrita=False, interlinea=None, cursiva=False, ancla="start"):
        """Escribe s ajustado a maxw; devuelve la altura usada."""
        il = interlinea or tam + 4
        ls = partir(self.lg, s, tam, maxw, negrita)
        for i, l in enumerate(ls):
            self.texto(x, y + i * il, l, tam, color, negrita, ancla, cursiva, maxw)
        return len(ls) * il

    def svg(self, alto, titulo, desc):
        cab = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.W} {alto:.0f}" width="{self.W}" height="{alto:.0f}" '
               f'role="img" aria-labelledby="t d" font-family="{FAMILIA}">\n<title id="t">{esc(titulo)}</title>\n<desc id="d">{esc(desc)}</desc>\n'
               f'<rect x="0.7" y="0.7" width="{self.W - 1.4}" height="{alto - 1.4:.0f}" rx="12" fill="#ffffff" stroke="#d0d7de"/>\n')
        s = cab + "\n".join(self.out) + "\n</svg>\n"
        ET.fromstring(s.encode("utf-8"))
        return s


def guardar_grafico(familia, lg, svg):
    """Escribe docs/img/<familia>.<idioma>.svg y elimina las versiones selladas anteriores."""
    for f in glob.glob(os.path.join(RAIZ, "docs", "img", f"{familia}.{lg}." + "[0-9a-f]" * 8 + ".svg")):
        os.remove(f)
    escribir(svg, "docs", "img", f"{familia}.{lg}.svg")


def cabecera_doc(lg, nombre, titulo):
    """Título, enlace de vuelta y selector de idioma, copiados del documento ECOSYSTEM del idioma."""
    eco = leer("docs", f"ECOSYSTEM{sf(lg)}.md").split("\n")
    volver = eco[2]
    cambio = next(l for l in eco if l.startswith("**🌐**")).replace("ECOSYSTEM", nombre)
    return ['<div align="center">', "", f"# {titulo}", "", volver, "", cambio, ""]


def insignia(etiqueta, valor, color):
    import urllib.parse
    q = lambda s: urllib.parse.quote(s.replace("-", "--").replace("_", "__"), safe="")
    return f"![{etiqueta} {valor}](https://img.shields.io/badge/{q(etiqueta)}-{q(str(valor))}-{color}?style=for-the-badge)"
