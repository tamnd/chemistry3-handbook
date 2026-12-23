"""I1, Chapter 10, the summary: the two elements on one page, and their column in the table of the elements."""

import math

from _i1_10 import ACID, LENGTHS, MARK, OXYGEN, STICK, SULFUR, N, box, ce, page, say
from chb.figlib import FULL, figure, ptable

COLOURS = "real"   # dark mode of the site keeps them


@figure("i1-10-summary-oxygen-sulfur", size=(FULL, 3.6), kind="map",
        alt="Two columns. Oxygen: pairs, because 498 is more than 288; lengths of 121, 128, 135 and 145 picometres in oxygen, ozone, superoxide and peroxide; "
            "oxidation numbers from minus 2 to 0. Sulfur: rings of eight, because 532 is more than 429; 189 and 206 picometres in S2 and S8; oxidation numbers "
            "from minus 2 to plus 6, each with a species.")
def summary(c):
    page(c, FULL, 3.6)
    say(N["O=O"], 498), say(N["S=S"], 429)
    assert 2 * 144 == 288 and 2 * 266 == 532
    for x0, x1, name, colour in ((2.0, 7.55, "oxygen", OXYGEN), (7.75, 13.36, "sulfur", SULFUR)):
        box(c, x0, 0.1, x1, 8.5)
        c.circle((x0 + 0.5, 8.8), 0.22, fill=colour, width=0.7)
        c.text((x0 + 0.85, 8.8), name, pos="right", gap=0, size="normalsize")
    for y, words in ((7.5, ("with its", "own kind")), (4.85, ("length", "in pm")), (2.0, ("oxidation", "number"))):
        for i, line in enumerate(words):
            c.text((0.05, y + 0.25 - 0.45 * i), line, pos="right", gap=0, size="small", color="muted")
    for y in (6.35, 3.45):
        c.segment((2.0, y), (13.36, y), color="light", width=1.0)
    # with its own kind
    for i in range(3):
        x, y = 2.75 + 0.2 * (i % 2), 8.1 - 0.62 * i
        for d in (-0.05, 0.05):
            c.segment((x, y + d), (x + 0.5, y + d), color=STICK, width=1.0)
        for q in (x, x + 0.5):
            c.circle((q, y), 0.18, fill=OXYGEN, width=0.6)
    c.label((4.2, 7.75), r"498 > 2\times 144", pos="right", gap=0, size="small")
    c.text((4.2, 7.15), "pairs", pos="right", gap=0, size="small", color=MARK)
    pts = [(8.9 + 0.72 * math.cos(math.radians(45 * i + 22.5)), 7.45 + 0.72 * math.sin(math.radians(45 * i + 22.5))) for i in range(8)]
    for i in range(8):
        c.segment(pts[i], pts[i - 1], color=STICK, width=1.4)
    for p in pts:
        c.circle(p, 0.18, fill=SULFUR, width=0.6)
    c.label((10.0, 7.75), r"429 < 2\times 266", pos="right", gap=0, size="small")
    c.text((10.0, 7.15), "rings of eight", pos="right", gap=0, size="small", color=MARK)
    # lengths, at one scale
    k = 1.35 / 145.2
    for i, (s, (d, _)) in enumerate(LENGTHS.items()):
        y = 5.95 - 0.66 * i
        c.label((2.2, y), ce(s), pos="right", gap=0, size="small")
        for q in (3.6, 3.6 + k * d):
            c.circle((q, y), 0.15, fill=OXYGEN, width=0.5)
        c.segment((3.75, y), (3.45 + k * d, y), color=STICK, width=1.6)
        c.label((5.6, y), f"{d:.1f}" if d != 135 else "135", pos="right", gap=0, size="small")
    for y, s, d in ((5.5, "S2", 189.0), (4.4, "S8", 205.9)):
        c.label((7.95, y), ce(s), pos="right", gap=0, size="small")
        for q in (9.35, 9.35 + k * d):
            c.circle((q, y), 0.21, fill=SULFUR, width=0.5)
        c.segment((9.56, y), (9.14 + k * d, y), color=STICK, width=1.6)
        c.label((11.75, y), f"{d:.1f}" if s == "S8" else "189", pos="right", gap=0, size="small")
    # oxidation numbers
    for i, (n, s) in enumerate(((0, "O2"), (-1, "H2O2"), (-2, "H2O"))):
        y = 2.75 - 0.85 * i
        c.label((3.05, y), f"{n}".replace("-", "{-}"), pos="center", gap=0, size="normalsize", color=ACID)
        c.label((3.7, y), ce(s), pos="right", gap=0, size="small")
    for i, (n, s) in enumerate(((6, "H2SO4, SF6"), (4, "SO2"), (0, "S8"), (-1, "bridge"), (-2, "H2S"))):
        y = 3.05 - 0.63 * i
        c.label((8.75, y), (f"{{+}}{n}" if n > 0 else f"{n}".replace("-", "{-}")), pos="center", gap=0, size="normalsize", color=ACID)
        if s == "bridge":
            c.text((9.4, y), "two in a bridge", pos="right", gap=0, size="small")
        else:
            c.label((9.4, y), r",\ ".join(ce(t) for t in s.split(", ")), pos="right", gap=0, size="small")


@figure("i1-10-periodic-chalcogens", size=(0.9 * FULL, 3.2), kind="periodic-table",
        alt="The table of the elements with group 16 in colour: oxygen blue, a gas; sulfur yellow, a solid of rings; selenium and tellurium grey, solids of chains; "
            "polonium steel blue, a metal.")
def periodic(c):
    kinds = {"O": "#BBD9F2", "S": "#F3CE36", "Se": "#B4B8BD", "Te": "#B4B8BD", "Po": "#6E93B5"}
    ptable.ptable(c, colours=kinds)
    for x, colour, words in ((3.3, "#BBD9F2", "gas"), (5.0, "#F3CE36", "rings"), (7.2, "#B4B8BD", "endless chains"), (11.3, "#6E93B5", "metal")):
        ptable.square(c, x - 0.5, -1.0, colour, 0.3)
        c.text((x - 0.05, -1.0), words, pos="right", gap=0, size="footnotesize")
