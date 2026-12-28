"""Q2, Chapter 13, fig:aga-lab-page. The six pairs of four programs and their distance to the measured crystals, by the short formula of the lab."""
from _q2_13 import BAD, CRYSTALS, CURVE, FULL, HYBRID, INK, STRUT, figure, frame, lines, page

NAMES = {"A": "VASP", "B": "DACAPO", "C": "OpenMX", "D": "WIEN2k", "M": "measured"}
FACTOR = {"Mg": 8, "Al": 17, "Si": 19, "Cu": 30, "Ag": 20, "Au": 30}


def gap(a, b):
    return sum(f * abs(round(CURVE[NAMES[a], x][0], 2) - round(CURVE[NAMES[b], x][0], 2)) for x, f in FACTOR.items()) / len(CRYSTALS)


assert [round(gap(*p), 1) for p in ("AD", "AC", "CD", "AB", "BC", "BD")] == [0.3, 2.0, 2.2, 3.6, 3.6, 3.9]
assert [round(gap(p, "M"), 1) for p in "ABCD"] == [13.6, 16.2, 15.0, 13.6]


@figure("q2-13-lab-one-page-of-2016", size=(FULL, 2.6), kind="graph",
        alt="Two rows of points over an axis from 0 to 18 meV. The upper row has the six pairs of programs: A and D at 0.3, A and C at 2.0, C and D at 2.2, and the three pairs with B at 3.6 to 3.9. The lower row has the distance to the measured crystals: A and D at 13.6, C at 15.0 and B at 16.2.")
def chart(c):
    page(c, FULL, 2.6)
    f = frame(c, (0, 18), (0, 4), (0.6, 1.3, 13.0, 6.4))
    f.axes("", "", xticks=(0, 2, 4, 6, 8, 10, 12, 14, 16, 18), yticks=(), over=0)
    c.segment(f(0, 2), f(18, 2), color="light", width=0.8)
    for v, y, words in ((gap("A", "D"), 3.3, "AD"), (gap("A", "C"), 3.3, "AC"), (gap("C", "D"), 2.85, "CD"), (gap("A", "B"), 3.3, "AB"), (gap("B", "C"), 2.85, "BC"), (gap("B", "D"), 2.4, "BD")):
        col = BAD if "B" in words else HYBRID
        c.point(f(v, y), color=col, hollow=True, r=2.6)
        c.text((f(v, y)[0] + 0.13, f(v, y)[1]), STRUT + words, pos="right", gap=0, color=col, size="footnotesize")
    for v, y, words in ((gap("A", "M"), 1.3, "A"), (gap("D", "M"), 0.8, "D"), (gap("C", "M"), 1.05, "C"), (gap("B", "M"), 1.05, "B")):
        c.point(f(v, y), color=INK, r=2.6)
        c.text((f(v, y)[0] + 0.13, f(v, y)[1]), STRUT + words, pos="right", gap=0, size="footnotesize")
    lines(c, f(11.5, 0)[0], f(0, 3.1)[1], "between two programs", color=HYBRID)
    lines(c, f(6.5, 0)[0], f(0, 1.05)[1], "from the measured crystals")
    lines(c, 6.8, 0.4, "mean gap over six crystals, meV for each atom", size="footnotesize")
