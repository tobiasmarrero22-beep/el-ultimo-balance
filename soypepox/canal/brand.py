"""Identidad de YouTube de @soypepox según su estilo propio (alertas, pantalla de pausa y cámara del usuario, 23-nov-2026):
negro con rejilla de puntos, «soypepox.» en blanco muy grueso, mayúsculas espaciadas en gris y el mate en línea blanca.
Salida: banner.png (2560x1440), banner_vista_movil.png, avatar.png (800x800), marca_agua.png (150x150).
Uso: python3 soypepox/canal/brand.py"""
import os
from PIL import Image, ImageDraw, ImageFont
OUT = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(OUT, "..", "..", "assets", "fonts")
BLACK = os.path.join(FONTS, "InterDisplay-Black.otf"); SEMI = os.path.join(FONTS, "InterDisplay-SemiBold.otf")
BG, WHITE, GREY, LINE, DOT = (11, 11, 11), (255, 255, 255), (165, 165, 165), (236, 236, 236), (30, 30, 30)
F = lambda p, s: ImageFont.truetype(p, s)

def canvas(w, h):
    im = Image.new("RGB", (w, h), BG); d = ImageDraw.Draw(im)
    for y in range(12, h, 24):
        for x in range(12, w, 24): d.point((x, y), fill=DOT)
    return im

def spaced(d, xy, text, font, fill, track, anchor="l"):
    """Texto con letras espaciadas (como «P E P O X» de las alertas). anchor: l | m | r (vertical centrado)."""
    widths = [d.textlength(c, font=font) for c in text]; total = sum(widths) + track * (len(text) - 1)
    x = xy[0] - (total if anchor == "r" else total / 2 if anchor == "m" else 0)
    for c, w in zip(text, widths):
        d.text((x, xy[1]), c, font=font, fill=fill, anchor="lm"); x += w + track
    return total

def mate(d, cx, cy, k=1.0, col=LINE, w=None):
    """El mate de la pantalla de pausa: calabaza, boca, bombilla y vapor, en línea."""
    w = w or max(3, int(9 * k)); r = 105 * k
    d.ellipse([cx - r, cy - r * 0.92, cx + r, cy + r], outline=col, width=w)
    d.ellipse([cx - r * 0.78, cy - r * 0.92 - 16 * k, cx + r * 0.78, cy - r * 0.92 + 16 * k], fill=BG, outline=col, width=w)
    d.line([(cx + 25 * k, cy - r * 0.95), (cx + 85 * k, cy - r * 1.95)], fill=col, width=w)
    d.line([(cx + 72 * k, cy - r * 2.0), (cx + 102 * k, cy - r * 1.88)], fill=col, width=w)
    for sx in (-55, -15):
        x0 = cx + sx * k; y0 = cy - r * 1.35
        d.line([(x0, y0), (x0 + 6 * k, y0 - 18 * k), (x0 - 2 * k, y0 - 36 * k), (x0 + 4 * k, y0 - 52 * k)], fill=col, width=w, joint="curve")

# ---------- Banner 2560x1440 (zona segura en todos los dispositivos: 1546x423 centrada) ----------
BW, BH = 2560, 1440; CX, CY = BW // 2, BH // 2
ban = canvas(BW, BH); d = ImageDraw.Draw(ban)
big = F(BLACK, 330)
for i, x in enumerate(range(-400, BW + 400, int(d.textlength("soypepox ", font=big)))):  # palabra de fondo en contorno, como en tu pantalla
    d.text((x, CY + 20), "soypepox", font=big, anchor="lm", fill=BG, stroke_width=2, stroke_fill=(40, 40, 40))
main = F(BLACK, 215); tw = d.textlength("soypepox.", font=main)
gx = CX - (tw + 90 + 230) / 2            # grupo (texto + mate) centrado dentro de la zona segura de 1546 px
x0, x1 = gx, gx + tw
d.text((x0, CY - 20), "soypepox.", font=main, anchor="lm", fill=WHITE)
d.line([(x0 + 30, CY + 95), (x1, CY + 95)], fill=(120, 120, 120), width=3)
spaced(d, (x1, CY + 140), "GTA VI · CHARLAS · MATE", F(SEMI, 42), GREY, 13, anchor="r")
mate(d, x1 + 90 + 110, CY + 40, 0.9)
spaced(d, (x0 + 8, CY - 145), "PEPOX", F(BLACK, 36), WHITE, 15)
ban.save(os.path.join(OUT, "banner.png"), optimize=True)
sx0, sy0 = (BW - 1546) // 2, (BH - 423) // 2
ban.crop((sx0, sy0, sx0 + 1546, sy0 + 423)).save(os.path.join(OUT, "banner_vista_movil.png"))

# ---------- Avatar 800x800 (se ve en círculo) ----------
A = 800; av = canvas(A, A); d = ImageDraw.Draw(av)
d.text((A // 2, A // 2 - 30), "p.", font=F(BLACK, 520), anchor="mm", fill=WHITE)
av.save(os.path.join(OUT, "avatar.png"))

# ---------- Marca de agua 150x150 (círculo negro con «p.», fondo transparente) ----------
W2 = 600; wm = Image.new("RGBA", (W2, W2), (0, 0, 0, 0)); d = ImageDraw.Draw(wm)
d.ellipse([0, 0, W2 - 1, W2 - 1], fill=BG + (235,))
d.text((W2 // 2, W2 // 2 - 25), "p.", font=F(BLACK, 400), anchor="mm", fill=WHITE + (255,))
wm.resize((150, 150), Image.LANCZOS).save(os.path.join(OUT, "marca_agua.png"))
print("listo: banner.png, banner_vista_movil.png, avatar.png, marca_agua.png")
