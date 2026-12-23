"""B1, Chapter 3, fig:ami-check-field. Four rows with an arrow each; the arrow of row C is wrong."""

from _b1 import STRUT, badge, page, tint
from _b1_03 import bar

from chb.figlib import FULL, figure

ROWS = (("A", "lysine", 9.74, 7.0, 1), ("B", "aspartic acid", 2.77, 5.0, -1), ("C", "a protein", 4.6, 7.0, 1), ("D", "lysozyme", 11.35, 7.0, 1))


@figure("b1-03-check-charge-and-field", size=(FULL, 2.5), kind="drawing",
        alt="Four rows between a plus plate at the left and a minus plate at the right. Row A: lysine, pI 9.74, at pH 7.0, arrow to the minus plate. "
            "Row B: aspartic acid, pI 2.77, at pH 5.0, arrow to the plus plate. Row C: a protein, pI 4.6, at pH 7.0, arrow to the minus plate. "
            "Row D: lysozyme, pI 11.35, at pH 7.0, arrow to the minus plate.")
def draw(c):
    page(c, FULL, 2.5)
    wrong = [name for name, _, pi, ph, way in ROWS if (1 if pi > ph else -1) != way]
    assert wrong == ["C"]
    c.text((3.95, 5.95), STRUT + "pI", color="mutedtext")
    c.text((5.25, 5.95), STRUT + "pH", color="mutedtext")
    for x, kind in ((6.35, "plus"), (12.75, "minus")):
        bar(c, x, 0.4, 0.35, 5.3, "ink", tint("ink", 0.7), 0.8)
        badge(c, kind, x + 0.17, 5.95, 0.17)
    for k, (name, what, pi, ph, way) in enumerate(ROWS):
        y = 5.0 - 1.3 * k
        c.text((0.35, y), STRUT + name)
        c.text((0.85, y), STRUT + what, pos="right", gap=0)
        c.text((3.95, y), STRUT + (f"{pi:.1f}" if name == "C" else f"{pi:.2f}"))
        c.text((5.25, y), STRUT + f"{ph:.1f}")
        if k:
            c.segment((0.2, y + 0.65), (6.1, y + 0.65), color="light", width=0.6)
        c.circle((9.72, y), 0.22, n=40, fill=tint("ink", 0.8), color="ink", width=1.0)
        c.arrow((9.72 + 0.3 * way, y), (9.72 + 2.2 * way, y), color="accent", width=1.8)
