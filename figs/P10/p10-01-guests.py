"""P10, Chapter 1: the drawings of sections 3 and 4. The current, the guest, the parts of a sample, the gas, the two sums and the step on the table."""

import math

from _p10_fog import (
    ALPHA,
    BACK,
    BETA,
    DAUGHTER,
    FILL,
    GLASS,
    GREY,
    INK,
    MARK,
    METAL,
    MOTHER,
    SALT,
    bold,
    box,
    card,
    lead,
    lines,
    meter,
    page,
    tint,
    way,
    words,
)
from chb.figlib import FULL, figure

PLUS, MINUS = "#B91C1C", "#1D4ED8"


@figure("p10-01-air-that-conducts", size=(FULL, 2.8), aspect="auto", kind="apparatus",
        alt="Two flat plates with air between them. A thin layer of powder on the lower plate sends one ray upwards at a slant. Along the ray lie nine pairs of a positive and a negative ion. Arrows show positive ions on the way to the lower plate and negative ones on the way to the upper plate. Wires lead from the plates to a battery and an instrument.")
def air_conducts(c):
    """P10, Chapter 1, fig:fog-air."""
    page(c, FULL, 2.8)
    box(c, 1.3, 5.6, 8.9, 5.85, fill=tint(METAL, 0.35), color=INK, width=0.9)
    box(c, 1.3, 1.0, 8.9, 1.25, fill=tint(METAL, 0.35), color=INK, width=0.9)
    box(c, 2.2, 1.27, 8.0, 1.45, fill=SALT, color="#8A7A14", width=0.7)
    p, q = (3.0, 1.5), (7.4, 5.05)
    way(c, p, q, color=ALPHA, width=2.2)
    for k in range(9):
        s = 0.115 + 0.095 * k
        x, y = p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])
        for dx, dy, hue, sign in ((-0.17, 0.24, MINUS, "-"), (0.17, -0.24, PLUS, "+")):
            c.circle((x + dx, y + dy), 0.13, color=hue, fill="white", width=1.0, layer=MARK)
            c.segment((x + dx - 0.07, y + dy), (x + dx + 0.07, y + dy), color=hue, width=1.0, layer=MARK)
            if sign == "+":
                c.segment((x + dx, y + dy - 0.07), (x + dx, y + dy + 0.07), color=hue, width=1.0, layer=MARK)
        if k in (2, 5):
            way(c, (x - 0.17, y + 0.45), (x - 0.17, y + 1.3), color=MINUS, width=1.1)
        if k in (4, 7):
            way(c, (x + 0.17, y - 0.45), (x + 0.17, y - 1.3), color=PLUS, width=1.1)
    words(c, 1.35, 6.25, "plate, positive", pos="right", color=PLUS)
    words(c, 1.35, 0.55, "plate, negative", pos="right", color=MINUS)
    words(c, 5.6, 0.55, "a thin layer of powder", pos="right")
    lead(c, (7.3, 0.8), (7.2, 1.33))
    words(c, 1.35, 4.55, "air", pos="right")
    c.path([(8.9, 5.72), (10.6, 5.72), (10.6, 4.55)], color=INK, width=1.2)
    c.path([(10.6, 3.35), (10.6, 2.35)], color=INK, width=1.2)
    c.path([(10.6, 2.15), (10.6, 1.12), (8.9, 1.12)], color=INK, width=1.2)
    c.segment((10.2, 2.35), (11.0, 2.35), color=INK, width=1.4)
    c.segment((10.38, 2.15), (10.82, 2.15), color=INK, width=2.6)
    meter(c, 10.6, 3.95, 0.45)
    lines(c, 11.4, 4.2, ["the current", "is measured"])
    words(c, 11.4, 2.25, "a battery", pos="right")


@figure("p10-01-more-than-the-uranium", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Four horizontal bars for the current in units of ten to the minus eleven ampere. Uranium metal 2.3, an ore of uranium oxide 8.3, a mineral of uranium, copper and phosphate 5.2, the same compound made from pure substances 0.9. A dashed line stands at the value of the metal.")
def more_than_uranium(c):
    """P10, Chapter 1, fig:fog-more."""
    page(c, FULL, 2.3)
    x = lambda v: 5.1 + 0.9 * v
    rows = (("uranium metal", 2.3, GREY), ("an ore of uranium oxide", 8.3, MOTHER), ("the mineral with copper", 5.2, MOTHER), ("the same, from pure parts", 0.9, GREY))
    for k, (name, v, hue) in enumerate(rows):
        y = 5.1 - 1.0 * k
        words(c, 4.9, y, name, pos="left")
        box(c, x(0), y - 0.3, x(v), y + 0.3, fill=hue if hue == MOTHER else tint(GREY, 0.35), color=INK, width=0.6)
        words(c, x(v) + 0.15, y, f"{v:g}", pos="right", **({"halo": True} if v == 2.3 else {}))
    c.segment((x(2.3), 1.55), (x(2.3), 5.7), color=INK, width=1.2, dash="dashed", layer=MARK)
    c.segment((x(0), 1.4), (x(9), 1.4), color=INK, width=0.8)
    for v in range(0, 10, 2):
        c.segment((x(v), 1.31), (x(v), 1.4), color=INK, width=0.6)
        words(c, x(v), 1.05, str(v), size="footnotesize")
    words(c, x(4.5), 0.45, r"current in 10$^{-11}$ ampere")


@figure("p10-01-activity-as-a-guide", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A tree of discs whose areas are masses. The powder, 100 grams with activity 400, is divided into A, 60 grams with 20, and B, 40 grams with 380. B is divided into C, 32 grams with 30, and D, 8 grams with 350. The small disc D is the darkest.")
def guide(c):
    """P10, Chapter 1, fig:fog-guide."""
    page(c, FULL, 3.0)
    top = math.log(350 / 8 + 1)

    def part(x, y, mass, act, name, side):
        r = 0.122 * math.sqrt(mass)
        k = 0.93 - 0.93 * math.log(act / mass + 1) / top
        c.circle((x, y), r, color=INK, fill=tint(MOTHER, k), width=1.0, layer=FILL)
        u = x + side * (r + 0.2)
        lines(c, u, y + 0.46, [bold(name), f"{mass} g", f"activity {act}"], pos="right" if side > 0 else "left")

    part(4.2, 5.9, 100, 400, "the powder", -1)
    part(7.2, 3.6, 60, 20, "part A", 1)
    part(3.0, 3.0, 40, 380, "part B", -1)
    part(6.3, 1.0, 32, 30, "part C", 1)
    part(3.0, 0.75, 8, 350, "part D", -1)
    for p, q in (((5.15, 5.0), (6.35, 4.3)), ((3.75, 4.7), (3.3, 3.85)), ((3.7, 2.5), (5.6, 1.5)), ((3.0, 2.15), (3.0, 1.2))):
        way(c, p, q, color=GREY)
    words(c, 13.3, 0.35, "invented", pos="left", color=GREY)
    lines(c, 10.1, 6.6, ["darker:", "more activity", "for each gram"])
    for k, a in enumerate((0.3, 1, 4, 10, 44)):
        box(c, 10.1 + 0.5 * k, 4.75, 10.6 + 0.5 * k, 5.2, fill=tint(MOTHER, 0.93 - 0.93 * math.log(a + 1) / top), color=INK, width=0.6)


def cube(c, x, y, a, fill, edge, width=0.9):
    """A cube with its front square at (x, y) and the edge a."""
    d = 0.38 * a
    c.polygon([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], fill=tint(fill, 0.35), color=edge, width=width, layer=FILL)
    c.polygon([(x, y + a), (x + a, y + a), (x + a + d, y + a + d), (x + d, y + a + d)], fill=tint(fill, 0.6), color=edge, width=width, layer=FILL)
    c.polygon([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], fill=tint(fill, 0.1), color=edge, width=width, layer=FILL)


@figure("p10-01-radium-in-a-ton", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A large grey cube with an edge of 38 centimetres, one tonne of uranium. Beside it, to the same scale, a cube as small as a dot in a thin ring, 0.34 grams of radium. A magnified view, ten times larger, shows its edge of 4 millimetres.")
def ton(c):
    """P10, Chapter 1, fig:fog-ton."""
    page(c, FULL, 2.8)
    a = 4.4
    cube(c, 0.4, 0.8, a, METAL, INK)
    words(c, 0.4 + a / 2, 0.4, "38 cm")
    lines(c, 0.75, 3.3, [bold("uranium"), "1 tonne"])
    s = a * 0.4 / 38
    cube(c, 8.0, 0.8, s, MOTHER, MOTHER, width=0.4)
    c.circle((8.03, 0.83), 0.2, color=GREY, width=0.9)
    words(c, 8.03, 0.35, "radium, same scale")
    lead(c, (8.13, 1.01), (9.05, 2.2))
    c.circle((9.7, 3.2), 1.18, color=GREY, fill="white", width=1.0, layer=BACK)
    cube(c, 9.42, 2.95, 10 * s, MOTHER, INK)
    words(c, 9.65, 2.6, "4 mm")
    lines(c, 11.1, 3.65, [bold("radium"), "0.34 g,", "ten times", "larger"])


@figure("p10-01-check-where-did-it-go", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="Bars to the left and right of a middle column. Part A has a mass of 70 grams and an activity of 40. Part B has a mass of 10 grams and an activity of 190.")
def where_go(c):
    """P10, Chapter 1, fig:fog-check-where."""
    page(c, FULL, 1.75)
    words(c, 5.0, 3.85, bold("mass in g"), pos="left")
    words(c, 6.9, 3.85, bold("activity"), pos="right")
    for y, name, m, act in ((2.75, "part A", 70, 40), (1.25, "part B", 10, 190)):
        words(c, 5.95, y, name)
        box(c, 5.0 - 0.055 * m, y - 0.35, 5.0, y + 0.35, fill=tint(GREY, 0.45), color=INK, width=0.8)
        words(c, 4.85 - 0.055 * m, y, str(m), pos="left")
        box(c, 6.9, y - 0.35, 6.9 + 0.028 * act, y + 0.35, fill=MOTHER, color=INK, width=0.8)
        words(c, 7.05 + 0.028 * act, y, str(act), pos="right")
    words(c, 13.3, 0.25, "invented", pos="left", color=GREY)


@figure("p10-01-gas-from-thorium", size=(FULL, 1.95), aspect="auto", kind="apparatus",
        alt="A closed vessel on the left holds a white powder. Rings of a gas leave it and drift with a stream of air through a tube into a second vessel with two plates. An instrument at the plates has its needle far to the right. A second instrument, a minute later, shows half as much.")
def gas(c):
    """P10, Chapter 1, fig:fog-gas."""
    c.view(0, 2.54 * FULL, 0.95, 0.95 + 2.54 * 1.95)
    tube = "#F4F8FB"
    for x0, y0, x1, y1 in ((0.95, 3.35, 1.7, 3.75), (4.0, 3.35, 6.0, 3.75)):
        box(c, x0, y0, x1, y1, fill=tube, layer=FILL)
        c.segment((x0, y0), (x1, y0), color=GLASS, width=1.8)
        c.segment((x0, y1), (x1, y1), color=GLASS, width=1.8)
    for x0, x1 in ((1.6, 4.1), (5.9, 9.0)):
        c.rounded_rect(x0, 2.1, x1, 5.0, 0.25, color=GLASS, width=2.0, fill=tube, layer=BACK)
    box(c, 1.5, 3.38, 1.72, 3.72, fill=tube, layer=FILL)
    box(c, 3.98, 3.38, 4.2, 3.72, fill=tube, layer=FILL)
    box(c, 5.8, 3.38, 6.02, 3.72, fill=tube, layer=FILL)
    way(c, (0.05, 3.55), (0.85, 3.55), color=GREY)
    words(c, 0.45, 4.15, "air", color=GREY)
    c.polygon([(1.75, 2.17), (1.95, 2.45), (2.4, 2.72), (2.9, 2.8), (3.4, 2.68), (3.8, 2.4), (3.95, 2.17)], fill="#E9E7DE", color=GREY, width=0.9, layer=FILL)
    for p in (((2.3, 3.0), (2.75, 3.25), (3.15, 3.05), (2.95, 3.75), (3.45, 3.5), (3.8, 3.6), (4.4, 3.5), (4.85, 3.62), (5.3, 3.5), (5.7, 3.6), (6.5, 3.35), (6.95, 3.9), (7.3, 3.2), (7.75, 3.7), (8.25, 3.35), (8.5, 3.9))):
        c.circle(p, 0.085, color=DAUGHTER, fill="white", width=1.4, layer=MARK)
    way(c, (4.6, 4.05), (5.4, 4.05), color=GREY)
    for y in (4.45, 2.6):
        box(c, 6.35, y, 8.55, y + 0.12, fill=METAL, color=INK, width=0.6)
    words(c, 2.85, 5.45, "thorium oxide")
    lead(c, (2.75, 5.2), (2.65, 2.6))
    words(c, 7.45, 5.45, "no thorium here")
    words(c, 5.0, 1.5, "a gas, with its activity", color=DAUGHTER)
    lead(c, (5.0, 1.75), (4.86, 3.52))
    c.path([(8.55, 4.5), (9.6, 4.5), (9.6, 5.0), (10.15, 5.0)], color=INK, width=1.1, layer=MARK)
    c.path([(8.55, 2.65), (9.4, 2.65), (9.4, 4.7), (10.15, 4.7)], color=INK, width=1.1, layer=MARK)
    meter(c, 10.8, 4.85, 0.9, r=0.8)
    lines(c, 11.8, 5.05, ["when the", "gas is in"])
    way(c, (10.8, 3.85), (10.8, 3.05), color=GREY)
    words(c, 11.05, 3.45, "a minute later", pos="right")
    meter(c, 10.8, 2.05, 0.45, r=0.8)
    lines(c, 11.8, 2.25, ["half as", "much"])


@figure("p10-01-sums-before-and-after", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two pairs of long bars for the decay of uranium-238. For the mass number, a bar of 238 stands over a bar of 234 and a short bar of 4. For the charge number, a bar of 92 stands over a bar of 90 and a short bar of 2. In each pair both rows end at the same place.")
def sums(c):
    """P10, Chapter 1, fig:fog-sums: the still picture of interactive/sums-before-and-after."""
    page(c, FULL, 2.7)
    words(c, 6.7, 6.4, r"$^{238}_{\ 92}$U $\rightarrow$ $^{234}_{\ 90}$Th $+$ $^{4}_{2}$He", size="large")
    x0, x1 = 1.9, 12.6
    for y, name, whole, part, small in ((4.15, "mass number", 238, 234, 4), (1.35, "charge number", 92, 90, 2)):
        s = (x1 - x0) / whole
        m = x0 + s * part
        words(c, x0, y + 1.25, name, pos="right")
        words(c, 0.1, y + 0.55, "before", pos="right")
        words(c, 0.1, y - 0.25, "after", pos="right")
        box(c, x0, y + 0.25, x1, y + 0.85, fill=MOTHER, color=INK, width=0.8)
        words(c, (x0 + x1) / 2, y + 0.55, f"uranium, {whole}", color="white")
        box(c, x0, y - 0.55, m, y + 0.05, fill="white", color=DAUGHTER, width=1.6)
        words(c, (x0 + m) / 2, y - 0.25, f"thorium, {part}")
        box(c, m, y - 0.55, x1, y + 0.05, fill=ALPHA, color=INK, width=0.6)
        words(c, x1 + 0.12, y - 0.25, f"+ {small}", pos="right", color=ALPHA)
        c.segment((x1, y - 0.8), (x1, y + 1.05), color=GREY, width=0.9, dash="dashed", layer=MARK)


ELEMENTS = ("Pb", "Bi", "Po", "At", "Rn", "Fr", "Ra", "Ac", "Th", "Pa", "U")


@figure("p10-01-one-step-on-the-table", size=(FULL, 2.5), aspect="auto", kind="periodic-table",
        alt="Eleven boxes in a row from lead, 82, to uranium, 92. A yellow arrow marked alpha goes from uranium two boxes to the left to thorium. Two blue arrows marked beta go one box to the right each, from thorium to protactinium and from protactinium to uranium. The four stations are labelled 238, 234, 234 and 234.")
def one_step(c):
    """P10, Chapter 1, fig:fog-step."""
    page(c, FULL, 2.5)
    w = 1.2
    x = lambda z: 0.15 + w * (z - 82 + 0.5)
    y0, y1 = 2.45, 3.75
    for k, s in enumerate(ELEMENTS):
        z = 82 + k
        on = z in (90, 91, 92)
        box(c, x(z) - w / 2, y0, x(z) + w / 2, y1, fill=tint(MOTHER, 0.82) if on else "white", color=GREY, width=0.9)
        words(c, x(z), y0 + 0.88, s, size="large")
        words(c, x(z), y0 + 0.32, str(z), size="footnotesize")
    top = [(x(92) - 2 * w * t, y1 + 0.12 + 1.15 * math.sin(math.pi * t)) for t in [k / 40 for k in range(41)]]
    c.path(top, color=ALPHA, width=2.2)
    way(c, top[-4], top[-1], color=ALPHA, width=2.2)
    words(c, x(91), y1 + 1.6, r"alpha: two places to the left", color=ALPHA)
    for a in (90, 91):
        low = [(x(a) + 0.05 + (w - 0.1) * t, y0 - 0.12 - 0.6 * math.sin(math.pi * t)) for t in [k / 30 for k in range(31)]]
        c.path(low, color=BETA, width=2.0)
        way(c, low[-4], low[-1], color=BETA, width=2.0)
    words(c, x(91), y0 - 1.1, "beta: one place to the right", color=BETA)
    words(c, 0.2, 1.15, "the way of uranium-238:", pos="right")
    words(c, 0.2, 0.45, r"$^{238}$U $\rightarrow$ $^{234}$Th $\rightarrow$ $^{234}$Pa $\rightarrow$ $^{234}$U", pos="right", size="large")


@figure("p10-01-check-find-the-daughter", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Four cards with equations. A, thorium-232 with charge number 90 gives a gap and an alpha particle. B, lead-214 with 82 gives bismuth-214 with 83 and a gap. C, a gap gives polonium-218 with 84 and an alpha particle. D, bismuth-214 with 83 gives a gap and a beta particle.")
def find_daughter(c):
    """P10, Chapter 1, fig:fog-check-daughter."""
    page(c, FULL, 2.1)
    rows = (("A", r"$^{232}_{\ 90}$Th $\rightarrow$ {\bfseries ?} $+$ $^{4}_{2}$He"), ("B", r"$^{214}_{\ 82}$Pb $\rightarrow$ $^{214}_{\ 83}$Bi $+$ {\bfseries ?}"),
            ("C", r"{\bfseries ?} $\rightarrow$ $^{218}_{\ 84}$Po $+$ $^{4}_{2}$He"), ("D", r"$^{214}_{\ 83}$Bi $\rightarrow$ {\bfseries ?} $+$ $^{\ 0}_{-1}$e"))
    for k, (name, eq) in enumerate(rows):
        x, y = 0.15 + 6.7 * (k % 2), 2.85 - 2.65 * (k // 2)
        card(c, x, y, x + 6.45, y + 2.3, color=GREY)
        words(c, x + 0.35, y + 1.85, bold(name), pos="right")
        words(c, x + 3.4, y + 1.05, eq, size="Large")
