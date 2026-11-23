"""Identidad de @soypepox (GTA 6, directos y gameplay): avatar 800x800, banner 2560x1440, marca de agua 150x150 y vista de móvil.
Estética de atardecer y neón (rosa y cian), sin logos ni tipografías de Rockstar. Uso: python3 soypepox/canal/brand.py"""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter, ImageFont
OUT = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(OUT, "..", "..", "assets", "fonts")
ANTON = os.path.join(FONTS, "Anton.ttf"); BLACK = os.path.join(FONTS, "InterDisplay-Black.otf")
PINK, CYAN, WHITE, NIGHT = (255, 46, 136), (0, 229, 255), (255, 255, 255), (13, 2, 33)
SKY = [(18, 3, 38), (74, 13, 107), (194, 24, 91), (255, 111, 60)]

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
def grad(w, h, stops):
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im); n = len(stops) - 1
    for y in range(h):
        t = y / max(1, h - 1); k = min(n - 1, int(t * n)); d.line([(0, y), (w, y)], fill=lerp(stops[k], stops[k + 1], t * n - k))
    return im

def sun(im, cx, cy, r, stripes=True):
    s = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0)); g = grad(2 * r, 2 * r, [(255, 214, 90), (255, 120, 80), PINK]).convert("RGBA")
    m = Image.new("L", (2 * r, 2 * r), 0); md = ImageDraw.Draw(m); md.ellipse([0, 0, 2 * r - 1, 2 * r - 1], fill=255)
    if stripes:
        for i in range(7):
            y = int(r * 1.05 + i * r * 0.14); h = int(4 + i * 3.2); md.rectangle([0, y, 2 * r, y + h], fill=0)
    s.paste(g, (0, 0), m)
    glow = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(glow).ellipse([cx - r * 1.25, cy - r * 1.25, cx + r * 1.25, cy + r * 1.25], fill=PINK + (90,))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(r * 0.35)))
    im.alpha_composite(s, (cx - r, cy - r))

def skyline(d, y, w, seed, col=(26, 6, 48)):
    rnd = random.Random(seed); x = 0
    while x < w:
        bw = rnd.randint(40, 120); bh = rnd.randint(60, 260); d.rectangle([x, y - bh, x + bw, y], fill=col)
        if rnd.random() < 0.3: d.rectangle([x + bw // 2 - 3, y - bh - 40, x + bw // 2 + 3, y - bh], fill=col)
        x += bw + rnd.randint(0, 12)

def palm(d, x, y, h, flip=1, col=(10, 2, 24)):
    pts = [(x + flip * math.sin(t / 10 * 1.1) * h * 0.18, y - t / 10 * h) for t in range(11)]
    for i in range(10): d.line([pts[i], pts[i + 1]], fill=col, width=int(h * 0.05 * (1.2 - i / 12)))
    tx, ty = pts[-1]
    for ang in [-160, -130, -100, -70, -40, -15, 15]:
        a = math.radians(ang); L = h * 0.42
        ex, ey = tx + math.cos(a) * L * flip, ty + math.sin(a) * L * 0.55 + L * 0.25
        mx, my = tx + math.cos(a) * L * 0.5 * flip, ty + math.sin(a) * L * 0.5 - L * 0.08
        d.polygon([(tx, ty), (mx, my - h * 0.03), (ex, ey), (mx, my + h * 0.03)], fill=col)

def grid(im, top, w, h):
    g = Image.new("RGBA", (w, h - top), NIGHT + (255,)); gd = ImageDraw.Draw(g); hh = h - top; vx = w / 2
    for i in range(-24, 25):
        gd.line([(vx + i * 18, 0), (vx + i * w / 14, hh)], fill=CYAN + (170,), width=3)
    for k in range(1, 14):
        yy = hh * (k / 13) ** 2.2; gd.line([(0, yy), (w, yy)], fill=PINK + (160,), width=3)
    glow = g.filter(ImageFilter.GaussianBlur(6)); im.alpha_composite(glow, (0, top)); im.alpha_composite(g, (0, top))

def neon_text(im, xy, text, size, path=ANTON, anchor="mm", main=WHITE, off=8):
    f = ImageFont.truetype(path, size); lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); ld = ImageDraw.Draw(lay)
    ld.text(xy, text, font=f, anchor=anchor, fill=PINK + (255,)); im.alpha_composite(lay.filter(ImageFilter.GaussianBlur(size * 0.12)))
    for col, dx in [(CYAN, -off), (PINK, off)]:
        l2 = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(l2).text((xy[0] + dx, xy[1]), text, font=f, anchor=anchor, fill=col + (255,)); im.alpha_composite(l2)
    l3 = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(l3).text(xy, text, font=f, anchor=anchor, fill=main + (255,), stroke_width=max(3, size // 60), stroke_fill=NIGHT + (255,)); im.alpha_composite(l3)

# ---------- Banner 2560x1440 (zona segura en todos los dispositivos: 1546x423 centrada) ----------
BW, BH, HOR = 2560, 1440, 905
ban = grad(BW, HOR, SKY).convert("RGBA"); ban = ban.crop((0, 0, BW, BH)) if False else Image.alpha_composite(Image.new("RGBA", (BW, BH), NIGHT + (255,)), Image.new("RGBA", (BW, BH))) 
ban.paste(grad(BW, HOR, SKY), (0, 0))
rnd = random.Random(3); d = ImageDraw.Draw(ban)
for _ in range(120): x, y = rnd.randint(0, BW), rnd.randint(0, 420); d.ellipse([x, y, x + 3, y + 3], fill=(255, 255, 255, rnd.randint(80, 200)))
sun(ban, BW // 2, 760, 330)
d = ImageDraw.Draw(ban); skyline(d, HOR, BW, 7)
grid(ban, HOR, BW, BH)
d = ImageDraw.Draw(ban)
palm(d, 330, HOR + 30, 760, 1); palm(d, 120, HOR + 60, 560, 1); palm(d, BW - 330, HOR + 30, 760, -1); palm(d, BW - 110, HOR + 60, 560, -1)
neon_text(ban, (BW // 2, 690), "PEPOX", 330)
f2 = ImageFont.truetype(BLACK, 62); d = ImageDraw.Draw(ban)
sub = "GTA 6  ·  DIRECTOS  ·  GAMEPLAY"
d.text((BW // 2 + 4, 878 + 4), sub, font=f2, anchor="mm", fill=NIGHT + (255,)); d.text((BW // 2, 878), sub, font=f2, anchor="mm", fill=CYAN + (255,))
ban.convert("RGB").save(os.path.join(OUT, "banner.png"), optimize=True)
sx0, sy0 = (BW - 1546) // 2, (BH - 423) // 2
ban.crop((sx0, sy0, sx0 + 1546, sy0 + 423)).convert("RGB").save(os.path.join(OUT, "banner_vista_movil.png"))

# ---------- Avatar 800x800 (se ve en círculo) ----------
A = 800
av = Image.new("RGBA", (A, A), NIGHT + (255,)); av.paste(grad(A, 520, SKY), (0, 0))
sun(av, A // 2, 470, 230); grid(av, 520, A, A)
neon_text(av, (A // 2, 395), "P", 560, off=10)
mask = Image.new("L", (A, A), 0); ImageDraw.Draw(mask).ellipse([0, 0, A - 1, A - 1], fill=255)
circ = Image.new("RGBA", (A, A), (0, 0, 0, 0)); circ.paste(av, (0, 0), mask)
av.convert("RGB").save(os.path.join(OUT, "avatar.png"))
# ---------- Marca de agua 150x150 (fondo transparente) ----------
circ.resize((150, 150), Image.LANCZOS).save(os.path.join(OUT, "marca_agua.png"))
print("listo: banner.png, banner_vista_movil.png, avatar.png, marca_agua.png")
