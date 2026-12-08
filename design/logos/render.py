import math, os
from PIL import Image, ImageDraw

BASE = "/workspace/logos"
S = 4  # supersample factor; master canvas 2048
CONCEPTS = ["01-fork", "02-cloche-steam", "03-m-leaf"]
SIZES = [16, 32, 48, 180, 192, 512]

EMERALD = (5, 150, 105, 255)
DEEP = (4, 120, 87, 255)
DARK = (6, 95, 70, 255)
WHITE = (255, 255, 255, 255)
MIST = (167, 243, 208, 255)
AMBER = (251, 191, 36, 255)
AMBER_D = (217, 119, 6, 255)


def sc(v):
    return v * S


def rrect(d, box, r, fill):
    d.rounded_rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])], radius=sc(r), fill=fill)


def rect(d, box, fill):
    d.rectangle([sc(box[0]), sc(box[1]), sc(box[2]), sc(box[3])], fill=fill)


def circle(d, cx, cy, r, fill):
    d.ellipse([sc(cx - r), sc(cy - r), sc(cx + r), sc(cy + r)], fill=fill)


def poly(d, pts, fill):
    d.polygon([(sc(x), sc(y)) for x, y in pts], fill=fill)


def rot_pts(pts, deg, cx=0.0, cy=0.0):
    a = math.radians(deg)
    c, s = math.cos(a), math.sin(a)
    return [(cx + (x - cx) * c - (y - cy) * s, cy + (x - cx) * s + (y - cy) * c) for x, y in pts]


def draw_rotated(canvas, shapes, deg, center=(256, 268)):
    layer = Image.new("RGBA", (sc(512), sc(512)), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    cx, cy = center
    for kind, args, fill in shapes:
        pts = None
        if kind == "rrect":
            x0, y0, x1, y1, r = args
            # approximate rounded rect as polygon with corner samples
            pts = []
            corners = [(x1 - r, y0 + r, 0), (x1 - r, y1 - r, 90), (x0 + r, y1 - r, 180), (x0 + r, y0 + r, 270)]
            for ccx, ccy, start in corners:
                for t in range(0, 91, 15):
                    ang = math.radians(start + t)
                    pts.append((ccx + r * math.cos(ang), ccy + r * math.sin(ang)))
        if kind == "rect":
            pts = [(args[0], args[1]), (args[2], args[1]), (args[2], args[3]), (args[0], args[3])]
        elif kind == "circle":
            cx0, cy0, r = args
            pts = [(cx0 + r * math.cos(math.radians(t)), cy0 + r * math.sin(math.radians(t))) for t in range(0, 360, 10)]
        elif kind == "poly":
            pts = list(args)
        pts = [(x + cx, y + cy) for x, y in pts]
        poly(d, pts, fill)
    layer = layer.rotate(deg, resample=Image.BICUBIC, center=(sc(cx), sc(cy)))
    canvas.alpha_composite(layer)


def fork_shapes(color, dy=0):
    return [
        ("rrect", (-20, -40 + dy, 20, 160 + dy, 20), color),
        ("rrect", (-36, -176 + dy, 36, -124 + dy, 10), color),
        ("rrect", (-36, -200 + dy, -20, -122 + dy, 8), color),
        ("rrect", (-8, -200 + dy, 8, -122 + dy, 8), color),
        ("rrect", (20, -200 + dy, 36, -122 + dy, 8), color),
    ]


def knife_shapes(color, dy=0):
    blade = [(-20, -24 + dy), (-20, -130 + dy), (-16, -156 + dy), (-2, -174 + dy), (20, -180 + dy), (20, -110 + dy), (20, -24 + dy)]
    return [("rrect", (-20, -24 + dy, 20, 160 + dy, 20), color), ("poly", blade, color)]


def concept1(with_shadow=True):
    img = Image.new("RGBA", (sc(512), sc(512)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rrect(d, (0, 0, 512, 512), 112, EMERALD)
    fork = [
        ("rrect", (233, 238, 279, 402), 23),
        ("rrect", (206, 168, 306, 252), 14),
        ("rrect", (206, 96, 230, 188), 11),
        ("rrect", (245, 96, 269, 188), 11),
        ("rrect", (284, 96, 308, 188), 11),
    ]
    if with_shadow:
        for _, b, r in fork:
            rrect(d, (b[0] + 7, b[1] + 9, b[2] + 7, b[3] + 9), r, DARK)
    for _, b, r in fork:
        rrect(d, b, r, WHITE)
    return img


def concept2():
    img = Image.new("RGBA", (sc(512), sc(512)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rrect(d, (0, 0, 512, 512), 112, DEEP)
    # shadow set
    sh = Image.new("RGBA", (sc(512), sc(512)), (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    ds.pieslice([sc(94), sc(182), sc(418), sc(490)], 180, 360, fill=DARK)
    circle(ds, 262, 150, 24, DARK)
    rrect(ds, (80, 350, 444, 380), 15, DARK)
    img.alpha_composite(sh)
    # dome
    d.pieslice([sc(96), sc(176), sc(416), sc(496)], 180, 360, fill=WHITE)
    # knob + stem
    circle(d, 256, 144, 24, WHITE)
    rect(d, (236, 156, 276, 182), WHITE)
    # base
    rrect(d, (74, 344, 438, 374), 15, WHITE)
    # steam
    steam_l = [(206, 108), (198, 88), (213, 76), (206, 56), (201, 44), (212, 28)]
    steam_r = [(306, 108), (314, 88), (299, 76), (306, 56), (311, 44), (300, 28)]
    d.line([(sc(x), sc(y)) for x, y in steam_l], fill=MIST, width=sc(20), joint="curve")
    d.line([(sc(x), sc(y)) for x, y in steam_r], fill=MIST, width=sc(20), joint="curve")
    circle(d, *steam_l[0], 10, MIST)
    circle(d, *steam_l[-1], 10, MIST)
    circle(d, *steam_r[0], 10, MIST)
    circle(d, *steam_r[-1], 10, MIST)
    return img


def concept3():
    img = Image.new("RGBA", (sc(512), sc(512)), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    rrect(d, (0, 0, 512, 512), 112, EMERALD)
    m = [(132, 372), (132, 162), (248, 296), (364, 162), (364, 372)]
    d.line([(sc(x + 7), sc(y + 9)) for x, y in m], fill=DARK, width=sc(62), joint="curve")
    d.line([(sc(x), sc(y)) for x, y in m], fill=WHITE, width=sc(62), joint="curve")
    for p in m[:1] + m[-1:]:
        circle(d, p[0], p[1], 31, WHITE)
        circle(d, p[0] + 7, p[1] + 9, 31, DARK)
    # leaf at top of right stem
    leaf_local = [(0, 0), (14, -30), (48, -38), (66, -12), (50, 12), (16, 14)]
    leaf = [(x + 366, y + 150) for x, y in rot_pts(leaf_local, 38)]
    poly(d, leaf, AMBER)
    vein = rot_pts([(4, -2), (58, -12)], 38)
    vein = [(x + 366, y + 150) for x, y in vein]
    d.line([(sc(x), sc(y)) for x, y in vein], fill=AMBER_D, width=sc(5))
    return img


BUILDERS = {"01-fork": concept1, "02-cloche-steam": concept2, "03-m-leaf": concept3}

for name, fn in BUILDERS.items():
    d = os.path.join(BASE, name)
    os.makedirs(d, exist_ok=True)
    for s in SIZES:
        if name == "01-fork" and s <= 32:
            master = concept1(with_shadow=False)
        else:
            master = fn()
        out = os.path.join(d, f"{name}-{s}.png")
        master.resize((s, s), Image.LANCZOS).save(out)

sheet = Image.new("RGBA", (3 * 264 + 8, 292), (32, 32, 36, 255))
dr = ImageDraw.Draw(sheet)
for i, name in enumerate(CONCEPTS):
    im = Image.open(os.path.join(BASE, name, f"{name}-512.png")).resize((256, 256), Image.LANCZOS)
    sheet.paste(im, (4 + i * 264, 32), im)
    dr.text((4 + i * 264, 8), name, fill=(255, 255, 255, 255))
sheet.save(os.path.join(BASE, "contact-sheet.png"))
print("rendered")
