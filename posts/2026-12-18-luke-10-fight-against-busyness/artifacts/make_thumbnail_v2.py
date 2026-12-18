"""Representative thumbnail v2: fine graphite strokes on grained ivory paper,
scattered on the left and gathering into one calm line on the right."""
import math, random, sys
from PIL import Image, ImageDraw, ImageFilter

W, H, S = 1672, 941, 2
rng = random.Random(1018)
# Subtle uncoated-paper grain: low-amplitude noise around the ivory tone.
noise = Image.effect_noise((W * S, H * S), 40).filter(ImageFilter.GaussianBlur(1.1))
def tone(base):
    return noise.point(lambda v, b=base: max(0, min(255, int(b + (v - 128) * 0.22))))
paper = Image.merge("RGB", (tone(246), tone(242), tone(233)))
ink = Image.new("RGBA", paper.size, (0, 0, 0, 0))
d = ImageDraw.Draw(ink)
cy = H * S / 2
x0, x_join, x_end = W * S * 0.05, W * S * 0.60, W * S * 0.93

def stroke(xa, ya, xb, yb, w, rgb, alpha):
    """Tapered stroke: thin at both ends, widest in the middle."""
    n = 14
    for k in range(n):
        u0, u1 = k / n, (k + 1) / n
        um = (u0 + u1) / 2
        width = max(1, w * math.sin(math.pi * um))
        a = int(alpha * (0.45 + 0.55 * math.sin(math.pi * um)))
        d.line((xa + (xb - xa) * u0, ya + (yb - ya) * u0,
                xa + (xb - xa) * u1, ya + (yb - ya) * u1),
               fill=rgb + (a,), width=int(round(width)))

for _ in range(340):
    t = rng.random() ** 1.25                      # 0 far left, 1 at the join
    x = x0 + (x_join - x0) * t
    spread = (1 - t) ** 1.15 * H * S * 0.39
    y = cy + rng.uniform(-1, 1) * spread
    ang = rng.uniform(-math.pi, math.pi) * (1 - t) ** 1.6
    ln = (22 + 54 * rng.random()) * S
    dx, dy = math.cos(ang) * ln / 2, math.sin(ang) * ln / 2
    g = int(158 - 70 * t)
    fade = 0.35 + 0.65 * t                         # outer marks fade into the paper
    stroke(x - dx, y - dy, x + dx, y + dy, (1.1 + 1.3 * t) * S,
           (g, g - 4, g - 10), int(235 * fade))
# The calm line starts inside the last aligned strokes and continues right:
# it swells from a hairline to a steady graphite width, then holds.
xa, xr, hw = x_join - 60 * S, x_join + 140 * S, 1.7 * S
d.polygon([(xa, cy), (xr, cy - hw), (x_end, cy - hw), (x_end, cy + hw), (xr, cy + hw)],
          fill=(80, 75, 68, 245))
r = 7 * S
xd = x_end - 6 * S
d.ellipse((xd - r, cy - r, xd + r, cy + r), fill=(168, 116, 66, 235))
img = Image.alpha_composite(paper.convert("RGBA"), ink).convert("RGB")
img = img.resize((W, H), Image.LANCZOS)
img.save(sys.argv[1], optimize=True)
