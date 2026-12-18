"""Draw the representative thumbnail: scattered strokes settling into one line."""
import math, random, sys
from PIL import Image, ImageDraw

W, H, S = 1672, 941, 2
random.seed(1018)
img = Image.new("RGB", (W * S, H * S), (246, 242, 233))
d = ImageDraw.Draw(img)
cy = H * S / 2
end_x = W * S * 0.66
# Scattered short strokes on the left that gradually align toward one horizontal line.
for i in range(260):
    t = random.random() ** 1.35          # 0 = far left (scattered), 1 = near the line
    x = W * S * (0.08 + 0.56 * t)
    spread = (1 - t) ** 1.2 * H * S * 0.38
    y = cy + random.uniform(-1, 1) * spread
    ang = random.uniform(-math.pi, math.pi) * (1 - t) ** 1.5
    ln = (18 + 46 * random.random()) * S
    dx, dy = math.cos(ang) * ln / 2, math.sin(ang) * ln / 2
    g = int(150 - 60 * t)
    d.line((x - dx, y - dy, x + dx, y + dy), fill=(g, g - 4, g - 10), width=int(2.2 * S))
# One calm line continuing to the right, ending in a small warm dot.
d.line((end_x, cy, W * S * 0.86, cy), fill=(92, 86, 78), width=int(3.2 * S))
r = 11 * S
d.ellipse((W * S * 0.86 - r, cy - r, W * S * 0.86 + r, cy + r), fill=(176, 120, 64))
img = img.resize((W, H), Image.LANCZOS)
img.save(sys.argv[1], optimize=True)
