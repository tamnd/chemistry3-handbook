"""E3, Chapter 10: drops of oil, their skins, and how closely they lie."""

from _e3_10 import (
    FAT,
    FAT_LIGHT,
    FINE,
    FULL,
    GREY,
    INK,
    MAYO,
    OIL,
    PALE,
    PLATE,
    PROTEIN,
    SEA,
    area,
    card,
    cells,
    crowd,
    figure,
    glass,
    heads_on,
    lines,
    math,
    np,
    oil,
    page,
    rim,
    sea,
    soft,
    spline,
    spread,
    touching,
    way,
    words,
)
from chb.figlib import photo


def spoon(c, x, y, long, lean=0.0):
    """A spoon that stands: its end at (x, y) in the mass, and its handle goes up."""
    a, b = (x, y), (x + long * math.sin(lean), y + long * math.cos(lean))
    c.segment(a, b, color="#6B7280", width=4.0)
    c.circle(b, 0.09, color="#6B7280", fill="#6B7280", width=0.6)


def mound(c, x, y, w, high):
    """A pale mass with peaks on the level y."""
    pts = [(x - w / 2, y), (x - 0.38 * w, y + 0.55 * high), (x - 0.24 * w, y + 0.4 * high), (x - 0.08 * w, y + high), (x + 0.1 * w, y + 0.55 * high), (x + 0.26 * w, y + 0.8 * high), (x + 0.4 * w, y + 0.35 * high), (x + w / 2, y)]
    c.polygon(spline(pts, 8), fill=MAYO, color="#B9A36A", width=1.0, layer=PLATE)


@figure("e3-10-opening-yolk-and-cup", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Left, a glass with two layers, vinegar below and yellow oil on top. In the middle an arrow with the words: one yolk goes in, whisked slowly. "
            "Right, a glass full of a pale mass with peaks, and a spoon stands upright in it.")
def opening(c):
    page(c, FULL, 2.45)
    glass(c, 2.6, 0.9, 3.0, 4.0, 0.0, "white")
    c.polygon([(1.2, 0.97), (4.0, 0.97), (4.06, 1.7), (1.14, 1.7)], fill=SEA, color=None, layer=PLATE)
    c.polygon([(1.14, 1.7), (4.06, 1.7), (4.12, 4.1), (1.08, 4.1)], fill=OIL, color=None, layer=PLATE)
    c.segment((1.14, 1.7), (4.06, 1.7), color=INK, width=0.8)
    c.segment((1.08, 4.1), (4.12, 4.1), color=INK, width=0.8)
    words(c, 2.6, 2.9, "oil, a cup")
    words(c, 2.6, 1.34, "vinegar")
    words(c, 2.6, 0.4, "two layers")
    c.circle((6.75, 3.95), 0.62, color="#C2740A", fill="#FBBF24", width=1.2)
    words(c, 6.75, 5.0, "one yolk")
    way(c, (5.0, 2.7), (8.5, 2.7))
    words(c, 6.75, 2.2, "the oil runs in slowly,")
    words(c, 6.75, 1.76, "the whisk goes round")
    glass(c, 10.9, 0.9, 3.0, 4.0, 0.0, "white")
    c.polygon([(9.5, 0.97), (12.3, 0.97), (12.42, 4.1), (9.38, 4.1)], fill=MAYO, color=None, layer=PLATE)
    spoon(c, 10.75, 3.0, 2.75, 0.06)
    mound(c, 10.9, 4.1, 3.04, 0.42)
    words(c, 10.9, 2.3, "one thing")
    words(c, 10.9, 0.4, "a spoon stands in it")


def pressed(c, box, n, film, seed, width=1.3):
    """Drops that are pressed flat, with a skin each. It gives back the share of the box that is oil."""
    sea(c, box)
    x0, y0, x1, y1 = box
    full = 0.0
    for poly in cells(box, spread(box, n, seed), film):
        round_ = soft(poly)
        full += area(round_)
        c.polygon(round_, color=PROTEIN, fill=FAT_LIGHT, width=width)
    rim(c, box)
    return full / ((x1 - x0) * (y1 - y0))


@figure("e3-10-three-views-mayonnaise", size=(FULL, 2.75), aspect="auto", kind="three-views",
        alt="Three cards. What you see: a bowl with a pale mass and a spoon that stands in it. What the particles do: yellow drops, each with a red skin, pressed flat against each other with thin blue films between. "
            "What one writes down: A equals 3 V over r, with 200 millilitres and 1.5 micrometres this is 400 square metres.")
def three_views(c):
    page(c, FULL, 2.75)
    for k, name in enumerate(("What you see", "What the particles do", "What one writes down")):
        x = 0.1 + 4.48 * k
        card(c, x, 0.1, x + 4.3, 6.3)
        words(c, x + 2.15, 6.0, name)
    t = np.linspace(0, 1, 20)
    side = [(2.25 - 1.7 * (0.5 + 0.5 * math.sqrt(u)), 1.5 + 1.6 * u) for u in t]
    c.polygon(side[::-1] + [(4.5 - a, b) for a, b in side], fill=MAYO, color=INK, width=1.3, layer=PLATE)
    spoon(c, 2.35, 2.6, 2.6, 0.12)
    mound(c, 2.25, 3.1, 3.38, 0.5)
    words(c, 2.25, 0.9, "a pale mass")
    words(c, 2.25, 0.46, "that stands")
    pressed(c, (4.95, 1.5, 8.5, 5.4), 24, 0.13, 4)
    words(c, 6.73, 0.9, "drops of oil, each with a skin,")
    words(c, 6.73, 0.46, "pressed together")
    a = 3 * 200e-6 / 1.5e-6
    assert round(a) == 400
    x = 11.21
    c.text((x, 4.75), r"$A = \dfrac{3V}{r}$")
    words(c, x, 3.65, r"$V = 200\ \mathrm{mL}$")
    words(c, x, 3.1, "$r = 1.5$ µm")
    words(c, x, 2.2, r"$A = 400\ \mathrm{m^2}$")
    words(c, x, 0.9, "the area")
    words(c, x, 0.46, "of all skins")


@figure("e3-10-mayonnaise-micrograph", size=(FULL, 2.95), aspect="auto", kind="photograph",
        alt="Two photographs through a microscope side by side, each with a bar of 40 micrometres. Left, fresh: many small green drops of oil of a few micrometres with thin red lines between them. "
            "Right, after five hours of slow stirring: fewer and larger green drops of very different sizes, with red patches between them.")
def micrograph(c):
    page(c, FULL, 2.95)
    a = photo.show(c, photo.read("photos/yolk-emulsion-fresh"), 6.5, at=(0.1, 6.65), bar=False, credit=False)
    b = photo.show(c, photo.read("photos/yolk-emulsion-stirred"), 6.5, at=(6.86, 6.65), bar=False, credit=False)
    assert abs(a.photo.height * a.k - b.photo.height * b.k) < 0.02
    words(c, 3.35, 7.05, "fresh")
    words(c, 10.11, 7.05, "after five hours of slow stirring")


@figure("e3-10-skin-of-a-drop", size=(FULL, 2.9), aspect="auto", kind="particles",
        alt="Left, the curved border between yellow oil below and blue water above. Molecules of lecithin stand on it, each with a round head in the water and two zigzag tails in the oil. "
            "A red chain of protein winds along the border with loops into the water and into the oil. Right, two yellow drops with red skins touch and are flat there, with a thin blue film between the skins.")
def skin(c):
    page(c, FULL, 2.9)
    box = (0.1, 0.1, 8.3, 7.2)
    sea(c, box, PALE)
    mid, big = (4.2, -9.6), 13.2

    def on(x, up=0.0):
        a = math.asin((x - mid[0]) / big)
        return (mid[0] + (big + up) * math.sin(a), mid[1] + (big + up) * math.cos(a))
    c.polygon([(0.1, 0.1), *[on(x) for x in np.linspace(0.1, 8.3, 50)], (8.3, 0.1)], fill=FAT_LIGHT, color=None, layer=PLATE)
    c.path([on(x) for x in np.linspace(0.1, 8.3, 50)], color=FAT, width=0.7)
    for x in (0.55, 1.15, 1.75, 5.6, 6.2, 6.8, 7.4, 8.0):
        for s in (-1, 1):
            c.path([(on(x + 0.1 * s, -0.17 * k)[0] + 0.05 * (k % 2) * s, on(x + 0.1 * s, -0.17 * k)[1]) for k in range(9)], color=FAT, width=1.6)
        c.circle(on(x, 0.16), 0.2, color=FAT, fill="white", width=1.3)
    chain = [on(2.15, 0.1), on(2.3, 0.75), on(2.65, 1.1), on(2.9, 0.5), on(2.95, -0.35), on(3.2, -0.95), on(3.55, -0.5), on(3.6, 0.35), on(3.85, 1.15), on(4.25, 1.0), on(4.25, 0.2), on(4.35, -0.6), on(4.75, -0.85), on(4.95, -0.1), on(5.0, 0.55), on(5.2, 0.9)]
    c.path(spline(chain, 10), color=PROTEIN, width=3.0)
    words(c, 0.4, 6.85, "water", pos="right")
    words(c, 0.4, 0.45, "oil, the inside of the drop", pos="right")
    words(c, 3.6, 6.4, "protein")
    c.segment((3.6, 6.15), on(3.9, 1.2), color=GREY, width=0.7)
    words(c, 7.0, 5.95, "lecithin: a head")
    c.segment((7.0, 5.7), on(6.8, 0.38), color=GREY, width=0.7)
    words(c, 7.0, 1.05, "and two tails")
    c.segment((7.0, 1.3), on(6.8, -1.45), color=GREY, width=0.7)
    far = (8.7, 0.1, 13.36, 7.2)
    sea(c, far, PALE)
    r, y0 = 1.32, 3.5
    for s in (-1, 1):
        x0 = 11.03 + s * 0.91
        a = np.linspace(math.radians(50), math.radians(310), 60)
        pts = [(x0 - s * r * math.cos(t), y0 + r * math.sin(t)) for t in a]
        flat = 11.03 + s * 0.1
        pts = [(x, y) if s * (x - flat) > 0 else (flat, y) for x, y in pts]
        c.polygon(pts, color=PROTEIN, fill=FAT_LIGHT, width=2.6)
        words(c, x0 + 0.35 * s, y0, "oil")
    words(c, 11.03, 6.6, "skin on skin")
    c.segment((11.03, 6.35), (11.03, 4.35), color=GREY, width=0.7)
    words(c, 11.03, 0.95, "a thin film of water")
    words(c, 11.03, 0.5, "stays between them")
    rim(c, box)
    rim(c, far)


@figure("e3-10-oil-in-water-water-in-oil", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Two boxes. Left, blue water with yellow drops of fat in it, and the round heads of the skin stand outside the drops, in the water. Right, yellow fat with blue drops of water in it, and the heads stand inside the drops, again in the water.")
def in_out(c):
    page(c, FULL, 2.6)
    places = ((1.15, 4.4, 0.72), (3.15, 4.3, 0.85), (5.15, 4.55, 0.62), (1.75, 2.35, 0.85), (4.0, 2.25, 0.8), (5.72, 3.0, 0.38))
    for x, fill, inner, inside, name, book in ((0.1, SEA, FAT_LIGHT, False, "fat in water: cream", "o/w"), (6.96, FAT_LIGHT, SEA, True, "water in fat: butter", "w/o")):
        sea(c, (x, 1.1, x + 6.4, 5.5), fill)
        for u, v, r in places:
            c.circle((x + u, v), r, color=FAT, fill=inner, width=0.8)
            heads_on(c, x + u, v, r, round(2 * math.pi * r / 0.26), inside, 0.075, 0.24)
        words(c, x + 3.2, 0.72, name)
        words(c, x + 3.2, 0.26, book)
        words(c, x + 3.2, 6.0, "outside: water" if not inside else "outside: fat")


@figure("e3-10-check-which-is-outside", size=(FULL, 2.35), aspect="auto", kind="particles",
        alt="Three boxes A, B and C. A: blue with yellow drops, each with a red line around it. B: yellow with blue drops, each with a red line around it. C: blue with yellow drops without any line.")
def outside(c):
    page(c, FULL, 2.35)
    drops = crowd((0, 0, 4.1, 3.5), [0.52, 0.48, 0.44, 0.4, 0.4, 0.36, 0.33, 0.3, 0.28, 0.25, 0.22], 0.08, 7)
    for k, (name, fill, inner, skin_) in enumerate((("A", SEA, FAT_LIGHT, 1), ("B", FAT_LIGHT, SEA, 1), ("C", SEA, FAT_LIGHT, 0))):
        x = 0.1 + 4.58 * k
        sea(c, (x, 1.0, x + 4.1, 4.5), fill)
        for u, v, r in drops:
            oil(c, x + u, 1.0 + v, r, skin_, fill=inner, edge=GREY, width=2.0)
        words(c, x + 2.05, 5.2, name)
    x = 1.5
    for what, fill in (("oil", FAT_LIGHT), ("water", SEA)):
        c.rounded_rect(x, 0.22, x + 0.55, 0.62, 0.06, color=GREY, fill=fill, width=0.8)
        words(c, x + 0.7, 0.42, what, pos="right")
        x += 2.7
    c.segment((x, 0.42), (x + 0.6, 0.42), color=PROTEIN, width=2.4)
    words(c, x + 0.75, 0.42, "skin of an emulsifier", pos="right")


@figure("e3-10-halve-the-drop", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Left, one large yellow ball of the width d. An arrow goes to eight balls of half the width, two rows of four. Below: volume 1 and area 1 on the left, volume 1 and area 8 times one quarter, which is 2, on the right.")
def halve(c):
    page(c, FULL, 2.3)
    r = 1.25
    oil(c, 2.0, 3.6, r)
    c.segment((2.0 - r, 5.1), (2.0 + r, 5.1), color=INK, width=0.8, arrow="<->")
    words(c, 2.0, 5.42, "$d$")
    way(c, (4.0, 3.6), (5.8, 3.6))
    for i in range(4):
        for j in range(2):
            oil(c, 7.2 + 1.6 * i, 2.92 + 1.42 * j, r / 2)
    c.segment((7.2 + 4.8 - r / 2, 5.25), (12.0 + r / 2, 5.25), color=INK, width=0.8, arrow="<->")
    words(c, 12.0, 5.56, "$d/2$")
    assert 8 * (1 / 2) ** 3 == 1 and 8 * (1 / 2) ** 2 == 2
    words(c, 2.0, 1.55, "one drop")
    words(c, 9.6, 1.55, "eight drops")
    for y, name, a, b in ((0.95, "oil", "$1$", r"$8 \times \frac{1}{8} = 1$"), (0.35, "area", "$1$", r"$8 \times \frac{1}{4} = 2$")):
        words(c, 5.0, y, name)
        words(c, 2.0, y, a)
        words(c, 9.6, y, b)


@figure("e3-10-enough-skin-or-not", size=(FULL, 2.5), aspect="auto", kind="particles",
        alt="Three boxes with blue water. Left, 27 small yellow drops, each with a whole red skin. Middle, the same 27 drops, each with red on only a third of its border. An arrow. Right, one drop three times as wide with a whole red skin.")
def enough(c):
    page(c, FULL, 2.5)
    drops = crowd((0, 0, 3.7, 3.9), [0.25] * 27, 0.05, 3)
    assert len(drops) == 27 == 3**3
    turn = [37 * k * k % 360 for k in range(27)]
    for k in range(2):
        x = 0.1 + 4.1 * k
        sea(c, (x, 1.35, x + 3.7, 5.25))
        for (u, v, r), t in zip(drops, turn, strict=True):
            oil(c, x + u, 1.35 + v, r, 1 if k == 0 else 1 / 3, t, width=2.0)
    sea(c, (9.66, 1.35, 13.36, 5.25))
    oil(c, 11.51, 3.3, 0.75, width=2.6)
    way(c, (8.1, 3.3), (9.5, 3.3))
    words(c, 8.8, 3.7, "join")
    for x, up, a, b in ((1.95, "enough skin", "27 drops,", "each one covered"), (6.05, "a third of the skin", "27 drops,", "bare places"), (11.51, "the same oil and skin", "one drop, as a ball 27 times", "as large, and covered")):
        words(c, x, 5.75, up)
        words(c, x, 0.85, a)
        words(c, x, 0.4, b)


@figure("e3-10-loose-close-squeezed", size=(FULL, 2.55), aspect="auto", kind="particles",
        alt="Three boxes. At 30 percent, yellow drops far from each other in blue water. At 64 percent, round drops that touch from wall to wall. At 80 percent, drops with flat sides and round corners, with only thin blue films between them.")
def squeezed(c):
    page(c, FULL, 2.55)
    box = [(0.1 + 4.58 * k, 1.35, 4.2 + 4.58 * k, 5.45) for k in range(3)]
    sea(c, box[0])
    for x, y, r in crowd(box[0], [0.36] * 11 + [0.3] * 2, 0.16, 12):
        oil(c, x, y, r)
    sea(c, box[1])
    sizes = [0.4, 0.36, 0.33] * 11
    k = math.sqrt(0.80 * 4.1**2 / sum(math.pi * r * r for r in sizes))
    drops, over = touching(box[1], [k * r for r in sizes], 5)
    assert over < 0.06, over
    for x, y, r in drops:
        oil(c, x, y, r - 0.012)
    share = pressed(c, box[2], 33, 0.06, 6)
    assert 0.8 < share < 0.95, share
    for b, n, a in zip(box, ("30 %", "64 %", "80 %"), ("the drops swim", "they touch", "they press each other flat"), strict=True):
        words(c, (b[0] + b[2]) / 2, 5.95, n.replace("%", r"\%"))
        words(c, (b[0] + b[2]) / 2, 0.85, a)
    lines(c, 0.1, 0.35, ["share of oil by volume. Drawn flat: on paper the balls fill more than they do in a box."], size=FINE)
