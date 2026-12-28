"""M3, Chapter 7, Section 2: three ways to lean, plates that take more charge, the ladder of permittivities, a field that is too fast, and the check."""

from _m3_07 import *

LEAN = {"e": PULL, "i": SOLID, "m": GLASS, "p": GREY}
# relative permittivities of the page: name, lowest, highest, what leans, the words for the number
LADDER = [("air", 1.0006, 1.0006, "e", "1.0006"), ("paper, with its air", 1.4, 1.4, "p", "1.4"), ("PTFE", 2.1, 2.1, "e", "2.1"), ("polypropylene", 2.2, 2.36, "e", "2.2 to 2.36"),
          ("polyethylene", 2.25, 2.25, "e", "2.25"), ("mica", 3, 6, "i", "3 to 6"), ("silica", 3.9, 3.9, "i", "3.9"), ("glass, Pyrex", 3.7, 10, "i", "3.7 to 10"),
          ("diamond", 5.5, 10, "e", "5.5 to 10"), ("silicon nitride", 7, 8, "i", "7 to 8"), ("sapphire", 8.9, 11.1, "i", "8.9 to 11.1"), ("silicon", 11.68, 11.68, "e", "11.7"),
          ("water, 20 °C", 80, 80, "m", "80"), ("titanium dioxide", 86, 173, "i", "86 to 173"), ("strontium titanate", 310, 310, "i", "310"),
          ("barium strontium titanate", 500, 500, "i", "500"), ("PZT", 500, 6000, "i", "500 to 6000"), ("barium titanate", 1200, 10000, "i", "1200 to 10,000")]


def water(c, x, y, angle, size=1.0):
    """A molecule of water with its plus side (the hydrogens) in the direction angle."""
    s = 0.62 * size
    for sg in (1, -1):
        a = math.radians(angle + sg * 52.2)
        px, py = x + s * math.cos(a), y + s * math.sin(a)
        c.circle((px, py), 0.25 * size, fill=tint(PLUS, 0.8), color=LINE, width=0.9, layer=FILL)
        words(c, px, py, "H", gap=0)
    c.circle((x, y), 0.4 * size, fill=tint(MINUS, 0.72), color=LINE, width=0.9, layer=MAIN)
    words(c, x, y, "O", gap=0)


@figure("m3-07-lean-but-stay", size=(FULL, 2.75), aspect="auto", kind="particles",
        alt="Two rows and three columns. Above, with no field: an atom with its nucleus in the middle of the electrons, a plus ion and a minus ion, and a water molecule that points up. "
            "Below, in a field to the right: the electrons have shifted to the left, the plus ion to the right and the minus ion to the left, and the hydrogen side of the water molecule points to the right.")
def lean(c):
    page(c, FULL, 2.75)
    top, low = 4.75, 1.75
    c.segment((0.3, 3.25), (13.1, 3.25), color="muted", width=0.6)
    for x, w in ((4.0, "electrons lean"), (7.7, "ions lean"), (11.4, "a molecule turns")):
        words(c, x, 6.6, w)
    words(c, 0.3, top, ["no field"], pos="right", gap=0)
    words(c, 0.3, low + 0.35, ["field"], pos="right", gap=0)
    arrow(c, 0.35, low - 0.15, 1.85, low - 0.15, LINE, 2.0)
    for y, on in ((top, 0), (low, 1)):
        c.circle((4.0 - 0.28 * on, y), 1.02, fill=tint(MINUS, 0.8), color=MINUS, width=1.0, layer=FILL)
        charge(c, 4.0, y, 1, 0.2)
        for x, sg in ((6.9, 1), (8.5, -1)):
            r = 0.45 if sg > 0 else 0.6
            if on:
                c.circle((x, y), r, color="muted", width=0.8, dash="dashed", layer=MARK)
            charge(c, x + 0.2 * on * sg, y, sg, r, layer=FILL)
        water(c, 11.4 - 0.15 * on, y - 0.2 * (1 - on), 0 if on else 78, 1.2)


@figure("m3-07-plates-need-more-charge", size=(FULL, 2.6), aspect="auto", kind="particles",
        alt="Two pairs of plates at the same voltage. In air four plus charges sit on the upper plate and four minus charges on the lower one. With polyethylene between them there are nine on each plate, "
            "and the faces of the solid carry five charges of the other sign.")
def more(c):
    page(c, FULL, 2.6)
    words(c, 3.3, 6.25, "air")
    words(c, 9.9, 6.25, "polyethylene between the plates")
    c.segment((6.45, 0.4), (6.45, 6.2), color="muted", width=0.6)
    yt, yb = 5.0, 1.75
    for x0, x1, n in ((1.0, 5.6, 4), (7.2, 12.6, 9)):
        for y, sg in ((yt, 1), (yb, -1)):
            rect(c, x0, y - 0.25, x1, y + 0.25, colour=LINE, width=0.9, fill=tint(METAL, 0.6), layer=FILL)
            for k in range(n):
                charge(c, x0 + (x1 - x0) * (k + 0.5) / n, y, sg, 0.17)
    for k in range(4):
        x = 1.0 + 4.6 * (k + 0.5) / 4
        arrow(c, x, yt - 0.42, x, yb + 0.42, GREY, 1.1, MAIN)
    slab(c, 7.2, yb + 0.36, 12.6, yt - 0.36, POLYMER, 0.86)
    for k in range(5):
        x = 7.2 + 5.4 * (k + 0.5) / 5
        charge(c, x, yt - 0.6, -1, 0.17)
        charge(c, x, yb + 0.6, 1, 0.17)
        for y in (3.0, 3.75):
            c.rounded_rect(x - 0.17, y - 0.3, x + 0.17, y + 0.3, 0.15, color=POLYMER, width=0.8, fill="#ffffff", layer=MAIN)
            charge(c, x, y - 0.14, 1, 0.11)
            charge(c, x, y + 0.14, -1, 0.11)
    words(c, 3.3, 0.95, "4 on each plate")
    words(c, 9.9, 0.95, "9 on each plate, 5 on each face")
    says(c, 13.35, 0.28, "drawn, with the numbers for a permittivity of 2.25")


@figure("m3-07-permittivity-ladder", size=(FULL, 3.55), aspect="auto", kind="graph",
        alt="Relative permittivities on an axis in powers of ten, from air with 1.0006 over plastics near 2, silica 3.9, diamond, sapphire 8.9 to 11.1 and silicon 11.7 to water 80, titanium dioxide, "
            "strontium titanate 310, and PZT and barium titanate with up to ten thousand. Colours tell if electrons, ions or molecules lean.")
def ladder(c):
    page(c, FULL, 3.55)
    x0, x1, y0, step = 4.3, 12.1, 1.75, 0.395
    top = y0 + step * len(LADDER)

    def at(v):
        return x0 + (x1 - x0) * math.log10(v) / 4

    for p, w in enumerate(("1", "10", "100", "1000", "10,000")):
        c.segment((at(10**p), y0), (at(10**p), top), color="light", width=0.7, layer=BACK)
        words(c, at(10**p), y0 - 0.32, w)
    for k, (name, lo, hi, kind, word) in enumerate(LADDER):
        y = y0 + step * (k + 0.5)
        col = LEAN[kind]
        words(c, x0 - 0.2, y, name, pos="left", gap=0)
        if hi > lo:
            rect(c, at(lo), y - 0.11, at(hi), y + 0.11, colour=col, width=0.9, fill=tint(col, 0.45), layer=FILL)
        else:
            dot(c, at(lo), y, col, 0.11)
        if at(hi) < 9:
            words(c, at(hi) + 0.22, y, word, pos="right", gap=0, colour="mutedtext")
        else:
            words(c, at(lo) - 0.22, y, word, pos="left", gap=0, colour="mutedtext")
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    words(c, (x0 + x1) / 2, y0 - 0.74, "relative permittivity", colour="mutedtext")
    x = 0.4
    for key, w, dx in (("e", "electrons lean", 3.3), ("i", "ions too", 2.4), ("m", "molecules turn", 3.4), ("p", "fibres and air", 0)):
        dot(c, x, 0.4, LEAN[key], 0.11)
        words(c, x + 0.25, 0.4, w, pos="right", gap=0)
        x += dx


@figure("m3-07-fast-field-slow-ions", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="A sketch of the permittivity against the frequency of the field. The line goes down in three steps: near ten to the ten hertz the molecules drop out, near ten to the thirteen the ions, "
            "and above ten to the fifteen the electrons. Visible light lies on the last floor before the end.")
def fast(c):
    page(c, FULL, 2.55)
    at = plot(c, (1.2, 1.3, 12.7, 5.5), (6, 17), (0, 5), (), (0, 1), "frequency of the field, Hz", "permittivity")
    for p in (8, 10, 13, 15):
        x, y = at(p, 0)
        c.segment((x, y - 0.08), (x, y), width=0.8)
        words(c, x, y - 0.34, f"$10^{{{p}}}$")

    def f(u):
        return 1 + sum(h / (1 + math.exp((u - m) / w)) for h, m, w in ((1.9, 10, 0.17), (1.0, 13, 0.12), (0.8, 15.6, 0.1)))

    a, b = at(14.6, 0), at(14.88, 5)
    rect(c, a[0], a[1], b[0], b[1], colour="#E9A23B", width=0.6, fill=tint("#E9A23B", 0.6), layer=BACK)
    words(c, b[0] + 0.1, b[1] - 0.2, "visible light", pos="right", gap=0)
    curve(c, at, f, 6, 17, PULL, 2.2, n=300)
    for u, v, w in ((7.9, 5.05, "all three follow"), (11.6, 3.2, "ions and electrons"), (13.75, 1.35, "electrons"), (16.55, 0.55, "nobody")):
        x, y = at(u, v)
        words(c, x, y, w, gap=0)
    says(c, 13.35, 0.28, "drawn by hand, no real solid")


@figure("m3-07-check-who-leans", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="An empty table. The rows are silicon, polyethylene, table salt and liquid water, the columns are electrons, ions and molecules that turn.")
def who(c):
    page(c, FULL, 1.75)
    xs, h = (0.4, 4.6, 7.4, 10.0, 13.0), 0.72
    for i, w in enumerate(("electrons", "ions", "molecules turn")):
        words(c, (xs[i + 1] + xs[i + 2]) / 2, 4.02, w)
    for j, name in enumerate(("silicon", "polyethylene", "table salt", "water, liquid")):
        y = 3.62 - j * h
        words(c, xs[0] + 0.15, y - h / 2, name, pos="right", gap=0)
        for i in (1, 2, 3):
            rect(c, xs[i] + 0.1, y - h + 0.07, xs[i + 1] - 0.1, y - 0.07, colour=GREY, width=0.9, fill="#ffffff", layer=FILL)
