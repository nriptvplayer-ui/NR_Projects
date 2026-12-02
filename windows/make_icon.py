# Gera as imagens do ícone do NR Max Tube (PNG + ICO) com Pillow.
# Mantém o mesmo desenho de org.kde.plasmatube.svg.
import sys, glob
from PIL import Image, ImageDraw, ImageFont, ImageChops, ImageFilter

S = 1024  # tamanho de trabalho (supersampling)
k = S / 256

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
def grad(size, stops, diag=True):
    w, h = size
    g = Image.new("RGB", size)
    px = g.load()
    for y in range(h):
        for x in range(w):
            t = (x / (w - 1) + y / (h - 1)) / 2 if diag else x / (w - 1)
            for i in range(len(stops) - 1):
                if stops[i][0] <= t <= stops[i + 1][0]:
                    u = (t - stops[i][0]) / (stops[i + 1][0] - stops[i][0])
                    px[x, y] = lerp(stops[i][1], stops[i + 1][1], u)
                    break
    return g

def rr_mask(box, r, outline=None):
    m = Image.new("L", (S, S), 0)
    d = ImageDraw.Draw(m)
    if outline:
        d.rounded_rectangle(box, r, fill=255)
        inner = [box[0]+outline, box[1]+outline, box[2]-outline, box[3]-outline]
        d.rounded_rectangle(inner, max(r-outline, 0), fill=0)
    else:
        d.rounded_rectangle(box, r, fill=255)
    return m

def hexc(h): return tuple(int(h[i:i+2], 16) for i in (1, 3, 5))

full = (S, S)
img = Image.new("RGBA", full, (0, 0, 0, 0))

# fundo
bg = grad(full, [(0, hexc("#1b1148")), (0.55, hexc("#3a1275")), (1, hexc("#0b0824"))])
base = rr_mask((8*k, 8*k, 248*k, 248*k), 56*k)
img.paste(bg, (0, 0), base)

# brilho rosa central
glow = Image.new("RGBA", full, (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse((128*k-120*k, 112*k-120*k, 128*k+120*k, 112*k+120*k), fill=(255, 79, 163, 150))
glow = glow.filter(ImageFilter.GaussianBlur(60*k/2))
glow.putalpha(ImageChops.multiply(glow.getchannel("A"), base))
img = Image.alpha_composite(img, glow)

ring = grad(full, [(0, hexc("#00e5ff")), (0.5, hexc("#7c4dff")), (1, hexc("#ff2d95"))])
img.paste(ring, (0, 0), rr_mask((14*k, 14*k, 242*k, 242*k), 50*k, outline=int(5*k)))

# disco central
disc = Image.new("RGBA", full, (0, 0, 0, 0))
dd = ImageDraw.Draw(disc)
cx, cy, r = 128*k, 116*k, 74*k
dd.ellipse((cx-r, cy-r, cx+r, cy+r), fill=(11, 8, 36, 140))
img = Image.alpha_composite(img, disc)
dm = Image.new("L", full, 0)
d2 = ImageDraw.Draw(dm)
d2.ellipse((cx-r, cy-r, cx+r, cy+r), fill=255)
d2.ellipse((cx-r+6*k, cy-r+6*k, cx+r-6*k, cy+r-6*k), fill=0)
img.paste(ring, (0, 0), dm)

# triângulo de play (cantos arredondados via máscara suavizada)
pm = Image.new("L", full, 0)
ImageDraw.Draw(pm).polygon([(108*k, 74*k), (108*k, 158*k), (182*k, 116*k)], fill=255)
pm = pm.filter(ImageFilter.MaxFilter(1)).filter(ImageFilter.GaussianBlur(5*k))
pm = pm.point(lambda v: 255 if v > 128 else 0).filter(ImageFilter.GaussianBlur(1.2))
play = grad(full, [(0, hexc("#ffe259")), (0.5, hexc("#ff8a3d")), (1, hexc("#ff2d55"))])
img.paste(play, (0, 0), pm)
shine = Image.new("RGBA", full, (0, 0, 0, 0))
ImageDraw.Draw(shine).polygon([(112*k, 84*k), (112*k, 100*k), (146*k, 112*k)], fill=(255, 255, 255, 90))
sm = Image.new("L", full, 0); sm.paste(pm)
shine.putalpha(ImageChops.multiply(shine.getchannel("A"), pm))
img = Image.alpha_composite(img, shine)

# selo "NR MAX"
bm = rr_mask((40*k, 196*k, 216*k, 232*k), 18*k)
img.paste(Image.new("RGB", full, hexc("#0b0824")), (0, 0), bm)
badge = grad(full, [(0, hexc("#00e5ff")), (1, hexc("#7c4dff"))], diag=False)
img.paste(badge, (0, 0), rr_mask((40*k, 196*k, 216*k, 232*k), 18*k, outline=int(3*k)))

font = None
for p in ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"] + glob.glob("/usr/share/fonts/**/*Bold*.ttf", recursive=True):
    try:
        font = ImageFont.truetype(p, int(21*k)); break
    except Exception: pass
d = ImageDraw.Draw(img)
t1, t2 = "NR ", "MAX"
w1 = d.textlength(t1, font=font); w2 = d.textlength(t2, font=font)
x0 = 128*k - (w1 + w2) / 2
ty = 214*k
d.text((x0, ty), t1, font=font, fill=(255, 255, 255, 255), anchor="lm")
d.text((x0 + w1, ty), t2, font=font, fill=(0, 229, 255, 255), anchor="lm")

out = sys.argv[1] if len(sys.argv) > 1 else "."
for s in (16, 24, 32, 48, 64, 128, 256, 512):
    img.resize((s, s), Image.LANCZOS).save(f"{out}/nrmaxtube-{s}.png")
img.resize((256, 256), Image.LANCZOS).save(
    f"{out}/nrmaxtube.ico", sizes=[(16,16),(24,24),(32,32),(48,48),(64,64),(128,128),(256,256)])
print("ok")
