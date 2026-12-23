"""I1, Chapter 10, Section 4: the map of sulfur, two gases that make one solid, a label, and the bridge of two sulfur atoms."""

import math

from _i1_10 import ACID, BASE, DOWN, MAP_ACID, MAP_BASE, MARK, OXYGEN, STICK, SULFUR, UP, Axes, box, ce, page
from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them


def sign(n):
    return f"{{+}}{n}" if n > 0 else f"{n}".replace("-", "{-}")


@figure("i1-10-map-of-sulfur", size=(FULL, 3.6), kind="graph",
        alt="Two lines over the oxidation number of sulfur from minus 2 to plus 6. In acid, red: hydrogen sulfide a little below zero, sulfur at zero, sulfur dioxide at "
            "1.80, sulfate at 2.11 volts. In base, blue: the ion HS minus at 0.95, sulfur at zero, sulfite at minus 2.64, sulfate at minus 4.51. Dashed lines join minus 2 "
            "and plus 4: the element is below the red one and above the blue one.")
def sulfur_map(c):
    page(c, FULL, 3.6)
    a = Axes(c, (1.35, 1.1, 13.1, 8.6), (-2.6, 6.6), (-5, 3), [(n, sign(n)) for n in (-2, 0, 2, 4, 6)], [(v, sign(v)) for v in range(-4, 3, 2)])
    c.segment(a(-2.6, 0), a(6.6, 0), width=0.8)
    for data, colour in ((MAP_ACID, ACID), (MAP_BASE, BASE)):
        c.segment(a(-2, data[-2]), a(4, data[4]), color=colour, width=0.9, dash="dashed")
        rows = sorted(data.items())
        c.path([a(*p) for p in rows], color=colour, width=2.4)
        for p in rows:
            c.circle(a(*p), 0.12, fill=colour if p[0] else SULFUR, width=0.7)
    # the element is under the dashed line in acid and over it in base
    middle = {name: (2 * data[4] + 4 * data[-2]) / 6 for name, data in (("acid", MAP_ACID), ("base", MAP_BASE))}
    assert abs(middle["acid"] - 0.408) < 0.001 and abs(middle["base"] + 0.244) < 0.001
    for n, v, s, pos, colour in ((-2, MAP_ACID[-2], "H2S", "below", ACID), (4, MAP_ACID[4], "SO2", "above left", ACID), (6, MAP_ACID[6], "SO4^2-", "above", ACID),
                                 (-2, MAP_BASE[-2], "HS^-", "above", BASE), (4, MAP_BASE[4], "SO3^2-", "below left", BASE)):
        c.label(a(n, v), ce(s), pos=pos, gap=7, size="normalsize", color=colour)
    c.label(a(5.05, -4.62), ce("SO4^2-"), pos="center", gap=0, size="normalsize", color=BASE)
    c.label(a(-0.62, -0.95), ce("S8"), pos="center", gap=0, size="normalsize")
    c.label(a(2.05, 1.6), r"\mathrm{pH}\ 0", pos="center", gap=0, size="small", color=ACID)
    c.label(a(1.3, -1.75), r"\mathrm{pH}\ 14", pos="center", gap=0, size="small", color=BASE)
    c.label((1.35, 8.88), r"\text{height in V}", pos="right", gap=0, size="small")
    c.text((13.1, 0.25), "oxidation number of sulfur", pos="left", gap=0, size="small")


@figure("i1-10-two-gases-one-solid", size=(0.95 * FULL, 2.3), kind="particles",
        alt="Left, two molecules of hydrogen sulfide with the number minus 2 and one of sulfur dioxide with plus 4. Two arrows, two electrons on each, go from the first "
            "two sulfur atoms to the third. Right, three sulfur atoms with 0 and two molecules of water.")
def two_gases(c):
    page(c, 0.95 * FULL, 2.3)

    def three(x, y, s, r, ends, q, up=False):
        for t in (-1, 1):
            p = (x + t * 0.62, y + (0.42 if up else -0.42))
            c.segment((x, y), p, color=STICK, width=2.0)
            c.circle(p, q, fill=ends, width=0.6)
        c.circle((x, y), r, fill=s, width=0.7)
    for i, x in enumerate((1.05, 5.35)):
        three(x, 2.0, SULFUR, 0.42, "white", 0.2)
        c.label((x, 2.0), r"{-}2", pos="center", gap=0, size="small", color=ACID)
        c.arrow((x + (0.5 if i == 0 else -0.5), 2.45), (3.2 + (-0.5 if i == 0 else 0.5), 3.45), color=UP, width=1.8)
        c.label((x + (0.75 if i == 0 else -0.75), 3.2), r"2\,\mathrm{e}^-", pos="center", gap=0, size="small", color=UP)
    three(3.2, 3.75, SULFUR, 0.42, OXYGEN, 0.32, True)
    c.label((3.2, 3.75), r"{+}4", pos="center", gap=0, size="small", color=ACID)
    c.arrow((6.4, 2.8), (7.4, 2.8), width=1.8)
    for x, y in ((8.6, 3.95), (9.45, 3.95), (9.03, 3.2)):
        c.circle((x, y), 0.42, fill=SULFUR, width=0.7)
        c.label((x, y), "0", pos="center", gap=0, size="small", color=ACID)
    c.text((9.03, 1.95), "yellow solid", pos="center", gap=0, size="small")
    for y in (4.2, 2.95):
        three(11.6, y, OXYGEN, 0.32, "white", 0.2)
    c.text((11.6, 1.95), "water", pos="center", gap=0, size="small")
    c.text((3.2, 0.9), "two gases", pos="center", gap=0, size="small")
    c.label((3.2, 0.35), rf"2\,{ce('H2S')} + {ce('SO2')}", pos="center", gap=0, size="small")
    c.label((9.9, 0.9), rf"3\,\mathrm{{S}} + 2\,{ce('H2O')}", pos="center", gap=0, size="small")


@figure("i1-10-sulfite-in-wine", size=(0.7 * FULL, 2.35), kind="drawing",
        alt="A paper label of a wine that does not exist: the word white, the year 2024, 12.5 percent, 750 millilitres, and at the bottom in a frame the line Contains "
            "sulfites.")
def wine(c):
    page(c, 0.7 * FULL, 2.35)
    c.rounded_rect(1.3, 0.25, 8.1, 5.7, 0.15, fill="#FBF6E6", color="#8C6D2F", width=1.2)
    c.rounded_rect(1.45, 0.4, 7.95, 5.55, 0.1, color="#8C6D2F", width=0.5)
    c.text((4.7, 4.9), "Hill of Examples", pos="center", gap=0, size="Large")
    c.text((4.7, 4.1), "white wine, 2024", pos="center", gap=0, size="normalsize")
    c.path([(3.0, 2.95), (3.7, 3.55), (4.5, 3.1), (5.3, 3.7), (6.4, 2.95)], color="#7A8F3C", width=1.6)
    c.label((1.75, 2.35), r"12.5\,\%\ \text{vol}", pos="right", gap=0, size="small")
    c.label((7.65, 2.35), r"750\ \mathrm{mL}", pos="left", gap=0, size="small")
    box(c, 2.75, 0.85, 6.65, 1.6, fill="white", color=MARK, width=1.6)
    c.text((4.7, 1.22), "Contains sulfites", pos="center", gap=0, size="normalsize")


@figure("i1-10-bridge-of-sulfur", size=(0.9 * FULL, 2.2), kind="structure",
        alt="Left, two oxygen atoms with minus 1 each, bound to each other and each to a hydrogen atom. Right, two sulfur atoms with minus 1 each, bound to each other "
            "between two long chains. Arrows show one electron that goes to each sulfur atom from its carbon atom.")
def bridge(c):
    page(c, 0.9 * FULL, 2.2)
    x, y = 2.1, 3.0
    for a, b in (((x - 0.7, y), (x + 0.7, y)), ((x - 0.7, y), (x - 1.35, y + 0.85)), ((x + 0.7, y), (x + 1.35, y - 0.85))):
        c.segment(a, b, color=STICK, width=2.4)
    for q in (-1, 1):
        c.circle((x + 0.7 * q, y), 0.4, fill=OXYGEN, width=0.7)
        c.label((x + 0.7 * q, y - 0.75 * (1 if q < 0 else -1)), r"{-}1", pos="center", gap=0, size="normalsize", color=ACID)
        c.circle((x + 1.35 * q, y - 0.85 * q), 0.26, fill="white", width=0.7)
    c.text((x, 0.8), "peroxide bond", pos="center", gap=0, size="small")
    c.label((x, 0.3), ce("H2O2"), pos="center", gap=0, size="small", color="muted")
    c.segment((4.35, 0.4), (4.35, 5.2), color="light", width=1.0)
    x = 8.2
    for q in (-1, 1):
        # a chain that runs along the edge, with the carbon atom that carries the sulfur
        pts = [(x + q * (2.75 + 0.22 * math.sin(3.4 * t)), 1.35 + t) for t in [i / 40 * 3.6 for i in range(41)]]
        c.path(pts, color="#5C4A86", width=5.0)
        c.segment((x + q * 0.85, y), (x + q * 1.95, y), color=STICK, width=2.4)
        c.segment((x + q * 1.95, y), (x + q * 2.6, y + 0.1), color=STICK, width=2.4)
        c.circle((x + q * 1.95, y), 0.34, fill="#43474D", width=0.7)
        c.label((x + q * 1.95, y), r"\mathrm{C}", pos="center", gap=0, size="small", color="white")
        c.arrow((x + q * 1.85, y + 0.6), (x + q * 0.95, y + 0.6), color=DOWN, width=1.5)
        c.label((x + q * 1.42, y + 0.95), r"1\,\mathrm{e}^-", pos="center", gap=0, size="small", color=DOWN)
    c.segment((x - 0.75, y), (x + 0.75, y), color=STICK, width=2.4)
    for q in (-1, 1):
        c.circle((x + 0.75 * q, y), 0.5, fill=SULFUR, width=0.7)
        c.label((x + 0.75 * q, y - 0.85), r"{-}1", pos="center", gap=0, size="normalsize", color=ACID)
    c.text((x, 0.8), "bridge between two chains", pos="center", gap=0, size="small")
    c.text((x, 0.3), "as in hair", pos="center", gap=0, size="small", color="muted")


@figure("i1-10-check-map-reading", size=(0.8 * FULL, 2.9), kind="graph",
        alt="The map of an invented element X. X at the number 0 has the height 0, X plus at 1 has 0.8, X 3 plus at 3 has minus 1.2, and XO2 plus at 5 has 0.9 volts.")
def check(c):
    page(c, 0.8 * FULL, 2.9)
    a = Axes(c, (1.35, 1.05, 10.5, 6.75), (-0.5, 5.6), (-2, 2), [(n, sign(n)) for n in range(6)], [(v, sign(v)) for v in range(-2, 3)])
    c.segment(a(-0.5, 0), a(5.6, 0), width=0.8)
    pts = [(0, 0.0, "X", "above left"), (1, 0.8, "X^+", "above"), (3, -1.2, "X^3+", "below"), (5, 0.9, "XO2^+", "above left")]
    # only the second one stands over the line between its neighbours
    for i in (1, 2):
        (x0, y0), (x, y), (x1, y1) = (p[:2] for p in pts[i - 1:i + 2])
        assert (y > y0 + (y1 - y0) * (x - x0) / (x1 - x0)) == (i == 1)
    c.path([a(x, y) for x, y, *_ in pts], color=ACID, width=2.4)
    for x, y, s, pos in pts:
        c.circle(a(x, y), 0.12, fill=ACID, width=0.7)
        c.label(a(x, y), ce(s), pos=pos, gap=6, size="normalsize")
    c.label((1.35, 7.05), r"\text{height in V}", pos="right", gap=0, size="small")
    c.text((10.5, 0.2), "oxidation number of X", pos="left", gap=0, size="small")
