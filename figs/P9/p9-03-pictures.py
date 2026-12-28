"""P9, Chapter 3: the drawn pictures. No picture gives a lamp, a dose or a way to make a glow at home."""

from _p9_glo import (
    BACK,
    BAD,
    DONE,
    FILL,
    FULL,
    GLOW,
    GREEN,
    GREY,
    HEAT,
    INK,
    LIGHT,
    PALE,
    STAR,
    Plot,
    ball,
    bold,
    card,
    figure,
    heat,
    hue,
    light,
    math,
    np,
    page,
    points,
    star,
    tint,
    wavy,
    words,
)

COLOURS = "real"

SHINE = "#22A447"


def hand(c, x, y, s=1.0, color=INK):
    """A hand from the right with a pointing finger. Its tip is at (x, y)."""
    p = [(0, 0), (0.12, 0.13), (0.95, 0.16), (1.05, 0.42), (1.9, 0.5), (1.9, -0.55), (1.0, -0.55), (0.8, -0.42), (0.72, -0.12), (0.1, -0.12)]
    c.polygon([(x + s * u, y + s * v) for u, v in p], fill="#F3DCC8", color=color, width=1.1, layer=FILL)
    for k in range(2):
        c.segment((x + s * 0.82, y - s * (0.2 + 0.13 * k)), (x + s * 1.15, y - s * (0.18 + 0.13 * k)), color=color, width=0.7)


def tube(c, x, y, h, w=1.0, fill="#EAF3F8"):
    """A test tube with its round end below. (x, y) is the middle of the round end."""
    r = w / 2
    t = np.linspace(math.pi, 2 * math.pi, 30)
    arc = [(x + r * math.cos(a), y + r * math.sin(a)) for a in t]
    c.polygon([(x - r, y + 0.82 * h), *arc, (x + r, y + 0.82 * h)], fill=fill, color=None, layer=FILL)
    c.path([(x - r - 0.08, y + h), (x - r, y + h - 0.06), *arc, (x + r, y + h - 0.06), (x + r + 0.08, y + h)], color=INK, width=1.3)
    c.segment((x - r, y + 0.82 * h), (x + r, y + 0.82 * h), color=GREY, width=0.8)


def eye(c, x, y, s=1.0):
    """An eye that looks to the left."""
    t = np.linspace(-1, 1, 30)
    lid = 0.32 * (1 - t**2)
    c.path([(x + s * 0.55 * a, y + s * b) for a, b in zip(t, lid, strict=True)], color=INK, width=1.4)
    c.path([(x + s * 0.55 * a, y - s * b) for a, b in zip(t, lid, strict=True)], color=INK, width=1.4)
    c.circle((x - s * 0.12, y), s * 0.2, color=INK, fill=INK)


@figure("p9-03-opening-in-and-out", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Left, a hand turns a wheel with the colours of the rainbow. Violet, blue, green, yellow and red lie around it. Middle, a wall with a small window. Right, a lamp that shines green.")
def opening(c):
    """P9, Chapter 3, fig:glo-opening."""
    page(c, FULL, 3.0)
    x, y, r = 2.9, 4.0, 2.1
    band = (400, 430, 455, 480, 505, 530, 560, 585, 610, 650)
    n = len(band)
    for k, nm in enumerate(band):
        t = np.linspace(2 * math.pi * k / n, 2 * math.pi * (k + 1) / n, 14) + 0.3
        c.polygon([*((x + r * math.cos(a), y + r * math.sin(a)) for a in t), *((x + 0.95 * math.cos(a), y + 0.95 * math.sin(a)) for a in t[::-1])], fill=tint(hue(nm), 0.25), color="white", width=1.0, layer=FILL)
    c.circle((x, y), r, color=INK, width=1.4)
    c.circle((x, y), 0.95, color=INK, fill="white", width=1.2)
    c.circle((x, y), 0.16, color=INK, fill=INK)
    hand(c, x + 1.45, y - 1.35, 1.0)
    t = np.linspace(2.0, 3.0, 30)
    c.path([(x + 2.45 * math.cos(a), y + 2.45 * math.sin(a)) for a in t], color=GREY, width=1.3)
    c.arrow((x + 2.45 * math.cos(2.05), y + 2.45 * math.sin(2.05)), (x + 2.45 * math.cos(1.9), y + 2.45 * math.sin(1.9)), color=GREY, width=1.3)
    c.polygon([(6.9, 0.7), (7.5, 0.7), (7.5, 7.0), (6.9, 7.0)], fill="#E5E7EB", color=INK, width=1.2, layer=FILL)
    for k in range(9):
        v = 1.4 + 0.63 * k
        c.segment((6.9, v), (7.5, v), color=GREY, width=0.6)
        c.segment((7.2 if k % 2 else 7.05, v), (7.2 if k % 2 else 7.05, v + (0.63 if k < 8 else 0.56)), color=GREY, width=0.6)
    u, v = 10.5, 4.3
    c.circle((u, v), 1.9, color=None, fill=tint(SHINE, 0.86), layer=FILL)
    for k in range(12):
        a = 2 * math.pi * (k + 0.5) / 12
        c.segment((u + 1.35 * math.cos(a), v + 1.35 * math.sin(a)), (u + 1.8 * math.cos(a), v + 1.8 * math.sin(a)), color=SHINE, width=2.0)
    c.circle((u, v), 1.05, color=INK, fill=tint(SHINE, 0.35), width=1.4)
    c.polygon([(u - 0.5, v - 1.75), (u + 0.5, v - 1.75), (u + 0.5, v - 0.93), (u - 0.5, v - 0.93)], fill="#D1D5DB", color=INK, width=1.2)
    for k in range(3):
        c.segment((u - 0.5, v - 1.55 + 0.2 * k), (u + 0.5, v - 1.55 + 0.2 * k), color=INK, width=0.7)
    words(c, x, 0.8, "you choose the colour here")
    words(c, u, 0.8, "and not here", color=GREEN)


@figure("p9-03-stokes-in-1852", size=(FULL, 3.0), aspect="auto", kind="apparatus",
        alt="Two pictures of a tube behind a black screen with a hole, and an eye that looks from the right. Left, a smoke-coloured glass stands before the hole: the tube is dark. Right, the same glass stands before the eye: a blue arc shines in the tube behind the hole, and the eye sees it.")
def stokes(c):
    """P9, Chapter 3, fig:glo-stokes."""
    page(c, FULL, 3.0)
    for k, name in enumerate(("glass before the hole", "glass before the eye")):
        x = 0.2 + 6.85 * k
        words(c, x + 3.1, 7.2, bold(name))
        y = 4.0
        for s in (-1, 1):
            c.polygon([(x + 2.0, y + s * 0.3), (x + 2.18, y + s * 0.3), (x + 2.18, y + s * 2.6), (x + 2.0, y + s * 2.6)], fill=INK, color=None, layer=FILL)
        tube(c, x + 3.1, y - 1.7, 4.0, 1.3)
        glass = x + (1.35 if k == 0 else 4.45)
        c.polygon([(glass, y - 0.85), (glass + 0.2, y - 0.85), (glass + 0.2, y + 0.85), (glass, y + 0.85)], fill="#A8A29E", color=INK, width=1.0)
        for d in (-0.14, 0.14):
            end = x + 1.3 if k == 0 else x + 2.42
            light(c, (x + 0.15, y + d), (end, y + d), color="#5B4B6E", width=1.7)
        eye(c, x + 5.75, y)
        if k:
            t = np.linspace(-0.62, 0.62, 30)
            c.polygon([*((x + 2.92 - 0.42 * math.cos(1.3 * a), y + 0.75 * a) for a in t), *((x + 2.8 - 0.1 * math.cos(1.3 * a), y + 0.75 * a) for a in t[::-1])], fill="#3B82F6", color=None)
            light(c, (x + 3.85, y), (x + 5.05, y), color=GLOW, width=1.7)
            words(c, x + 3.1, 0.9, "the arc is there", color=GLOW)
        else:
            words(c, x + 3.1, 0.9, "no arc", color=GREY)
    words(c, 0.2, 5.0, "daylight", pos="right", color=GREY)
    c.segment((6.85, 0.6), (6.85, 7.4), color=PALE, width=0.8)


@figure("p9-03-three-views-green-protein", size=(FULL, 3.2), aspect="auto", kind="three-views",
        alt="Three panels. What you see: a tube with a liquid that shines green. What is there: a barrel of protein strands with a small dye in its middle. What we write: a thin curve for the light that goes in, with its top at 489 nanometres, and a thick curve for the light that comes out, with its top at 511.")
def views(c):
    """P9, Chapter 3, fig:glo-three-views."""
    page(c, FULL, 3.2)
    for k, (x0, x1, name) in enumerate(((0.15, 3.35, "you see"), (3.65, 7.45, "is there"), (7.75, 13.3, "we write"))):
        card(c, x0, 0.3, x1, 7.1, color=PALE)
        words(c, (x0 + x1) / 2, 7.55, bold(name))
        assert k < 3
    c.circle((1.75, 3.2), 1.5, color=None, fill=tint(SHINE, 0.86), layer=BACK)
    tube(c, 1.75, 2.0, 4.4, 1.3, fill=tint(SHINE, 0.25))
    x, y0, y1, r = 5.55, 1.6, 6.0, 1.15
    for k in range(6):
        u = x - r + 2 * r * (k + 0.5) / 6
        lean = 0.25
        c.polygon([(u - 0.16 - lean, y0), (u + 0.16 - lean, y0), (u + 0.16 + lean, y1 - 0.45), (u + 0.32 + lean, y1 - 0.45), (u + lean, y1), (u - 0.32 + lean, y1 - 0.45), (u - 0.16 + lean, y1 - 0.45)] if k % 2 == 0 else
                  [(u - 0.16 + lean, y1), (u + 0.16 + lean, y1), (u + 0.16 - lean, y0 + 0.45), (u + 0.32 - lean, y0 + 0.45), (u - lean, y0), (u - 0.32 - lean, y0 + 0.45), (u - 0.16 - lean, y0 + 0.45)],
                  fill=tint(GREEN, 0.78), color=tint(GREEN, 0.35), width=0.8, layer=FILL)
    dye(c, x, 3.75, 0.36, color=INK, fill=tint(SHINE, 0.3))
    star(c, x + 0.75, 4.35, 0.17)
    words(c, x, 0.9, "dye in a barrel")
    f = Plot(c, (8.1, 1.7, 13.0, 5.6), (420, 600), (0, 1.08))
    f.axes(xticks=(450, 500, 550), xlabel="", left=False)
    words(c, 10.5, 0.85, "wavelength, nm")
    for side, w in (("in", 1.1), ("out", 2.6)):
        v, h = points("EGFP", side)
        nm = 1e7 / v
        m = (nm >= 420) & (nm <= 600)
        f.points(nm[m], h[m], color=GREEN, width=w)
        assert abs(nm[int(np.argmax(h))] - {"in": 489, "out": 511}[side]) < 1.5
    words(c, 9.2, 5.0, "in")
    words(c, 11.9, 5.0, "out")


def ring(c, x, y, r, sides, turn, color, fill, squeeze=1.0):
    t = turn + 2 * np.pi * np.arange(sides) / sides
    c.polygon([(x + r * squeeze * math.cos(a), y + r * math.sin(a)) for a in t], fill=fill, color=color, width=1.6)


def dye(c, x, y, r, color=INK, fill="white", squeeze=1.0):
    """The dye in simple form: a ring of five and a ring of six with a bridge. `squeeze` makes the second ring narrow, as if it were turned."""
    a, b = (x - 1.55 * r, y - 0.35 * r), (x + 1.75 * r, y - 0.35 * r)
    ring(c, *a, r, 5, 0.31, color, fill)
    ring(c, *b, r, 6, math.pi / 6 if squeeze == 1 else math.pi / 2, color, fill, squeeze)
    p = (a[0] + r * math.cos(0.31), a[1] + r * math.sin(0.31))
    q = (b[0] - r * math.cos(math.pi / 6) * squeeze, b[1] + (0.5 * r if squeeze == 1 else 0))
    top = (0.5 * (p[0] + q[0]), max(p[1], q[1]) + 0.42 * r)
    c.path([p, top, q], color=color, width=1.6)
    return top


@figure("p9-03-same-door-both-ways", size=(FULL, 3.3), aspect="auto", kind="story",
        alt="Two pairs of rooms, one above the other in each pair. Left, a wide door between them: thick arrows go up and down, with the words strong absorption and short wait. Right, a narrow door: thin arrows go up and down, with the words weak absorption and long wait.")
def door(c):
    """P9, Chapter 3, fig:glo-same-door."""
    page(c, FULL, 3.3)
    for k, (name, gap, w, up, down) in enumerate((("wide door", 2.1, 5.0, "strong absorption", "short wait"), ("narrow door", 0.62, 1.4, "weak absorption", "long wait"))):
        x0 = 0.3 + 6.75 * k
        x1, mid = x0 + 6.1, x0 + 3.05
        words(c, mid, 7.95, bold(name))
        for a, b, color, fill in ((1.0, 4.0, INK, "#F3F4F6"), (4.2, 7.2, STAR, tint(STAR, 0.92))):
            c.polygon([(x0, a), (x1, a), (x1, b), (x0, b)], fill=fill, color=None, layer=FILL)
            words(c, x0 + 0.2, b - 0.35 if a > 2 else a + 0.35, "S$_1$" if a > 2 else "S$_0$", pos="right", color=color)
        c.path([(x0, 1.0), (x1, 1.0), (x1, 7.2), (x0, 7.2), (x0, 1.0)], color=INK, width=1.4)
        for a, b in ((x0, mid - gap / 2), (mid + gap / 2, x1)):
            c.polygon([(a, 4.0), (b, 4.0), (b, 4.2), (a, 4.2)], fill=INK, color=None)
        d = 0.27 * gap
        light(c, (mid - d, 2.6), (mid - d, 5.7), color=LIGHT, width=w)
        light(c, (mid + d, 5.7), (mid + d, 2.6), color=GLOW, width=w)
        n = 7 if k == 0 else 2
        for j in range(n):
            ball(c, x0 + 1.0 + 0.72 * j, 1.55 + 0.32 * (j % 2), 0.17)
        for j in range(2 if k == 0 else 5):
            ball(c, x0 + 1.3 + 0.85 * j, 6.6 - 0.28 * (j % 2), 0.17, excited=True)
        words(c, mid - d - 0.3, 3.15, up.split()[0], pos="left", color=LIGHT)
        words(c, mid - d - 0.3, 2.7, up.split()[1], pos="left", color=LIGHT)
        words(c, mid + d + 0.3, 5.2, down, pos="right", color=GLOW)
    words(c, 6.75, 0.45, "The door is the transition dipole.", color=GREY)


def dipole(c, x, y, angle, long, color, width=2.0):
    u, v = 0.5 * long * math.cos(angle), 0.5 * long * math.sin(angle)
    c.arrow((x - u, y - v), (x + u, y + v), color=color, width=width)


@figure("p9-03-solvent-turns-round", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="A dye with eight neighbours at three moments. Before the flash the dye has a short arrow and the small arrows around it stand loosely against it. Right after the flash the dye has a long arrow and the small arrows stand as before. Later the small arrows have all turned to fit the long arrow.")
def solvent(c):
    """P9, Chapter 3, fig:glo-solvent. A sketch in one plane."""
    page(c, FULL, 3.0)
    off = (0.5, -0.4, 0.55, -0.6, 0.4, -0.55, 0.45, -0.5)
    for k, (name, more, long) in enumerate((("before", "they fit the short arrow", 0.7), ("right after", "nobody has moved", 1.75), ("later", "they have turned", 1.75))):
        x, y = 2.25 + 4.48 * k, 4.0
        t = np.linspace(0, 2 * math.pi, 60, endpoint=False)
        c.polygon(list(zip(x + 1.15 * np.cos(t), y + 0.62 * np.sin(t), strict=True)), color=STAR if k else INK, fill=tint(STAR, 0.78) if k else "#E5E7EB", width=1.4)
        dipole(c, x, y, 0, long, STAR if k else INK, 3.0)
        for j in range(8):
            t = 2 * math.pi * (j + 0.5) / 8
            u, v = x + 1.72 * math.cos(t), y + 1.55 * math.sin(t)
            field = math.atan2(3 * math.cos(t) * math.sin(t), 3 * math.cos(t) ** 2 - 1)   # along the field of the dye
            c.circle((u, v), 0.36, color=GREY, fill="#EEF2F7", width=0.9)
            dipole(c, u, v, field + (off[j] if k < 2 else 0), 0.55, GLOW, 1.6)
        words(c, x, 6.7, bold(name))
        words(c, x, 1.35, more)
    c.arrow((4.35, 4.0), (4.65, 4.0), color=INK, width=1.4)
    c.arrow((8.83, 4.0), (9.13, 4.0), color=INK, width=1.4)
    words(c, 4.5, 0.55, "flash", color=LIGHT)
    words(c, 9.0, 0.55, "picoseconds to nanoseconds", color=HEAT)


@figure("p9-03-stiff-and-loose", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Left, a flat dye of two rings and a bridge between walls: the walls hold it, and an arrow of light leaves. Right, the same dye without walls: one ring has turned about the bridge, and a wavy arrow of heat leaves.")
def stiff(c):
    """P9, Chapter 3, fig:glo-stiff."""
    page(c, FULL, 3.0)
    y = 3.9
    for x, name in ((3.2, "in the barrel"), (10.0, "free in the liquid")):
        words(c, x, 7.1, bold(name))
    for s in (-1, 1):
        c.rounded_rect(1.0, y + s * 1.6 - 0.3, 5.4, y + s * 1.6 + 0.3, 0.2, color=GREEN, fill=tint(GREEN, 0.8), width=1.2, layer=FILL)
        for k in range(4):
            u = 1.75 + 0.97 * k
            c.segment((u, y + s * 0.92), (u, y + s * 1.28), color=GREEN, width=1.0, dash="dashed")
    dye(c, 3.15, y + 0.1, 0.6, fill=tint(SHINE, 0.5))
    light(c, (5.0, y), (6.4, y), color=SHINE, width=2.6)
    words(c, 3.2, 1.3, "it cannot turn, it waits, it glows", color=GREEN)
    x = 9.75
    top = dye(c, x, y + 0.1, 0.6, fill="#E5E7EB", squeeze=0.3)
    t = np.linspace(-0.4 * math.pi, 0.95 * math.pi, 40)
    v, w = x + 1.05, y + 1.25
    c.path([(v + 0.42 * math.cos(a), w + 0.2 * math.sin(a)) for a in t], color=STAR, width=1.5)
    c.arrow((v - 0.36, w + 0.12), (v - 0.44, w - 0.06), color=STAR, width=1.5)
    assert top[1] > y
    words(c, x + 1.05, y + 1.85, "twist", color=STAR)
    wavy(c, (11.6, y), (13.1, y), color=HEAT, width=1.6, turns=4, amp=0.13)
    words(c, 10.0, 1.3, "it twists and is back without light", color=GREY)
    c.segment((6.75, 0.8), (6.75, 7.2), color=PALE, width=0.8)


@figure("p9-03-error-glow-as-a-mirror", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Left, a violet ray meets a mirror and leaves it in violet at the same angle. Right, a violet ray meets a molecule. The molecule rests with a star, and green photons leave it to all sides.")
def mirror(c):
    """P9, Chapter 3, fig:glo-error-mirror."""
    page(c, FULL, 3.0)
    violet = "#5B2BB8"
    words(c, 3.2, 7.1, bold("a mirror"))
    words(c, 10.0, 7.1, bold("a molecule"))
    c.polygon([(0.9, 2.0), (5.5, 2.0), (5.5, 2.3), (0.9, 2.3)], fill="#CBD5E1", color=INK, width=1.1)
    for k in range(9):
        c.segment((1.1 + 0.5 * k, 2.0), (0.85 + 0.5 * k, 1.7), color=GREY, width=0.8)
    c.segment((3.2, 2.3), (3.2, 4.9), color=GREY, width=0.8, dash="dashed")
    light(c, (0.9, 5.3), (3.17, 2.34), color=violet, width=2.4)
    light(c, (3.23, 2.34), (5.5, 5.3), color=violet, width=2.4)
    words(c, 3.2, 1.1, "same colour, same angle, at once", color=GREY)
    x, y = 10.2, 3.9
    light(c, (7.2, 5.6), (x - 0.5, y + 0.28), color=violet, width=2.4)
    ball(c, x, y, 0.45, excited=True)
    for a in (75, 25, -25, -80, 215, 128):
        t = math.radians(a)
        light(c, (x + 0.62 * math.cos(t), y + 0.62 * math.sin(t)), (x + 1.95 * math.cos(t), y + 1.95 * math.sin(t)), color=SHINE, width=1.7)
    words(c, 10.0, 1.1, "its own colour, any way, after a rest", color=GREY)
    c.segment((6.75, 0.8), (6.75, 7.2), color=PALE, width=0.8)
