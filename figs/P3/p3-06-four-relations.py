"""P3, Chapter 6, fig:gib-four-relations. The four relations of Maxwell and what reads each side."""

from _p3_06 import BIG, ENTROPY, FREE, HEAT, STOCK, WORK, page, say, tint

from chb.figlib import FULL, figure

H = 3.3
D = lambda a, b, h: rf"\left(\dfrac{{\partial {a}}}{{\partial {b}}}\right)_{{{h}}}"
ROWS = (("G", D("S", "p", "T"), "-" + D("V", "T", "p"), "nobody can read $S$", "ruler, thermometer"),
        ("A", D("S", "V", "T"), D("p", "T", "V"), "nobody can read $S$", "gauge, thermometer"),
        ("H", D("T", "p", "S"), D("V", "S", "p"), "thermometer, gauge", "ruler, heat over $T$"),
        ("U", D("T", "V", "S"), "-" + D("p", "S", "V"), "thermometer, ruler", "gauge, heat over $T$"))


@figure("p3-06-four-relations", size=(FULL, H), kind="drawing",
        alt="A table with four rows. From G: the change of S with p at constant T equals minus the change of V with T at constant p, read by a ruler and a thermometer. From A: the change of S with V at constant T equals "
            "the change of p with T at constant V, read by a pressure gauge and a thermometer. From H and from U: two relations at constant S. The first two rows are shaded.")
def relations(c):
    page(c, FULL, H)
    for x, t in ((0.6, "from"), (4.2, "read by"), (12.0, "read by")):
        say(c, x, 7.95, t, "mutedtext")
    c.segment((0, 7.55), (BIG, 7.55), color=STOCK, width=0.9)
    for k, (e, left, right, a, b) in enumerate(ROWS):
        y = 6.6 - 1.85 * k
        if k < 2:
            c.rounded_rect(0, y - 0.85, BIG, y + 0.85, 0.1, color=None, fill=tint(FREE, 0.9))
        say(c, 0.6, y, f"${e}$", FREE if e in "GA" else HEAT, size="large")
        say(c, 4.75, y, a, "mutedtext" if k > 1 else ENTROPY, "left", gap=0)
        say(c, 6.0, y, f"${left}$", ENTROPY if k < 2 else "ink")
        say(c, 7.1, y, "$=$")
        say(c, 8.35, y, f"${right}$", WORK if k < 2 else "ink")
        say(c, 9.45, y, b, "mutedtext" if k > 1 else WORK, "right", gap=0)
