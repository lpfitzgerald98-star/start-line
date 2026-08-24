from PIL import Image, ImageDraw

PINE = (18, 33, 27, 255)
CHALK = (233, 234, 228, 255)
GREEN = (47, 122, 78, 255)

def draw_icon(size, padding_ratio):
    img = Image.new("RGBA", (size, size), PINE)
    d = ImageDraw.Draw(img)
    pad = int(size * padding_ratio)
    # dashed target line down the middle
    cx = size // 2
    top = pad
    bottom = size - pad
    dash_len = max(2, size // 40)
    gap = max(2, size // 60)
    y = top
    while y < bottom:
        d.line([(cx, y), (cx, min(y + dash_len, bottom))], fill=CHALK, width=max(1, size // 90))
        y += dash_len + gap
    # draw a drawing flight curve (quadratic-ish via polyline) from bottom to just left of top
    import math
    pts = []
    n = 40
    x0, y0 = cx, bottom
    x1, y1 = cx - size * 0.12, top + size * 0.05
    for i in range(n + 1):
        t = i / n
        # simple bezier-ish curve bulging right then curving to target
        bulge = size * 0.16 * math.sin(t * math.pi)
        x = x0 + (x1 - x0) * t + bulge * (1 - t)
        y = y0 + (y1 - y0) * t
        pts.append((x, y))
    d.line(pts, fill=GREEN, width=max(3, size // 22), joint="curve")
    # ball dot at bottom
    r = max(3, size // 18)
    d.ellipse([cx - r, bottom - r, cx + r, bottom + r], fill=GREEN)
    return img

# Standard icons (any purpose) - tight-ish padding
draw_icon(192, 0.16).save("icon-192.png")
draw_icon(512, 0.16).save("icon-512.png")
# Apple touch icon - iOS adds its own rounding, no alpha needed but fine
draw_icon(180, 0.16).convert("RGB").save("apple-touch-icon.png")
# Maskable icons need more padding so content stays inside the safe circle
draw_icon(192, 0.26).save("icon-192-maskable.png")
draw_icon(512, 0.26).save("icon-512-maskable.png")
print("done")
