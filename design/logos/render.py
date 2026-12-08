import os
from PIL import Image, ImageDraw

BASE = os.path.dirname(os.path.abspath(__file__))
S = 4  # supersample factor; master canvas 2048
SIZES = [16, 32, 48, 64, 180, 192, 512]

EMERALD = (5, 150, 105, 255)
DARK = (6, 95, 70, 255)
WHITE = (255, 255, 255, 255)

FORK = [
    (233, 238, 279, 402, 23),
    (206, 168, 306, 252, 14),
    (206, 96, 230, 188, 11),
    (245, 96, 269, 188, 11),
    (284, 96, 308, 188, 11),
]


def sc(v):
    return v * S


def render(with_shadow=True):
    img = Image.new("RGBA", (sc(512), sc(512)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, sc(512), sc(512)], radius=sc(112), fill=EMERALD)
    for x0, y0, x1, y1, r in FORK:
        if with_shadow:
            d.rounded_rectangle([sc(x0 + 7), sc(y0 + 9), sc(x1 + 7), sc(y1 + 9)], radius=sc(r), fill=DARK)
    for x0, y0, x1, y1, r in FORK:
        d.rounded_rectangle([sc(x0), sc(y0), sc(x1), sc(y1)], radius=sc(r), fill=WHITE)
    return img


out = os.path.join(BASE, "01-fork")
os.makedirs(out, exist_ok=True)
for s in SIZES:
    master = render(with_shadow=s > 32)
    master.resize((s, s), Image.LANCZOS).save(os.path.join(out, f"01-fork-{s}.png"))
print("rendered", SIZES)
