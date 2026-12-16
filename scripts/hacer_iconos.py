"""Genera iconos de lanzador y pantalla de carga de la app Android. Uso: python3 scripts/hacer_iconos.py"""
import os, glob
from PIL import Image, ImageDraw
RES = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "android/app/src/main/res")
FONDO, MESA, NARANJA, LUZ, BORDE = "#12634A", "#0b3a2c", "#FF8A2B", "#FFB26B", "#e9efe7"
def dibujo(px, transparente, zona):
    """Mesa con la pelota. zona = fracción del lado que ocupa el dibujo (para la zona segura del icono adaptable)."""
    S = px * 4; im = Image.new("RGBA", (S, S), (0, 0, 0, 0) if transparente else FONDO); d = ImageDraw.Draw(im)
    w = S * zona; m = (S - w) / 2; b = max(2, int(w * .02))
    d.rounded_rectangle([m, m + w * .16, m + w, m + w * .84], radius=w * .04, fill=MESA, outline=BORDE, width=b)
    d.line([(m, m + w * .5), (m + w, m + w * .5)], fill=BORDE, width=b)
    r = w * .2; cx, cy = S / 2, S / 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NARANJA); d.ellipse([cx - r * .62, cy - r * .7, cx - r * .12, cy - r * .3], fill=LUZ)
    return im.resize((px, px), Image.LANCZOS)
def redondo(im):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([0, 0, im.size[0] - 1, im.size[1] - 1], fill=255)
    o = Image.new("RGBA", im.size, (0, 0, 0, 0)); o.paste(im, (0, 0), m); return o
dens = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
for k, f in dens.items():
    c = os.path.join(RES, "mipmap-" + k)
    legacy = dibujo(int(48 * f), False, .86)
    legacy.save(os.path.join(c, "ic_launcher.png")); redondo(legacy).save(os.path.join(c, "ic_launcher_round.png"))
    dibujo(int(108 * f), True, .58).save(os.path.join(c, "ic_launcher_foreground.png"))
open(os.path.join(RES, "values/ic_launcher_background.xml"), "w").write('<?xml version="1.0" encoding="utf-8"?>\n<resources>\n    <color name="ic_launcher_background">%s</color>\n</resources>\n' % FONDO)
for f in glob.glob(os.path.join(RES, "drawable*", "splash.png")):   # pantalla de carga: fondo verde con la pelota
    w, h = Image.open(f).size; im = Image.new("RGB", (w, h), "#072820"); d = ImageDraw.Draw(im); r = min(w, h) * .09; cx, cy = w / 2, h / 2
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NARANJA); d.ellipse([cx - r * .62, cy - r * .7, cx - r * .12, cy - r * .3], fill=LUZ); im.save(f)
print("iconos generados")
