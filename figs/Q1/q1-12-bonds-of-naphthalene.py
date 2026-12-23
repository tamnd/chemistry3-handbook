"""Q1, Chapter 12, fig:huc-bonds-of-naphthalene. The bond orders of naphthalene and the measured lengths (CCCBDB)."""

from _q1_12 import CARBON, FULL, NAPH, NAPH_XY, atoms, cloud, lines, page, put, sticks

from chb.figlib import figure

ORDER = {(0, 1): 0.725, (1, 2): 0.603, (0, 9): 0.555, (4, 9): 0.518}
LENGTH = {(0, 1): "137", (1, 2): "141", (0, 9): "142", (4, 9): "142"}


@figure("q1-12-bonds-of-naphthalene", size=(FULL, 2.5), kind="structure",
        alt="The frame of naphthalene twice. Left, the thickness of a line follows the bond order: 0.725 for C1 to C2, 0.603 for C2 to C3, 0.555 for C1 to C8a and 0.518 "
            "for the bond in the middle. Right, the measured lengths of the same bonds: 137, 141, 142 and 142 picometres.")
def naphthalene(c):
    page(c, FULL, 2.5)
    _, _, _, total, _, p = cloud(10, NAPH, 10)
    assert round(total, 3) == 13.683 and all(round(p[b], 3) == v for b, v in ORDER.items())
    for k, (words, names) in enumerate((("order from the model", {b: f"{v:.3f}" for b, v in ORDER.items()}), ("measured length in pm", LENGTH))):
        at = (3.35 + 6.75 * k, 3.6)
        pts = put(NAPH_XY, at, 1.55)
        if k == 0:
            for (i, j), v in p.items():
                c.segment(pts[i], pts[j], color="ink", width=1.2 + 14 * (v - 0.5))
        else:
            sticks(c, pts, NAPH, width=1.4)
        atoms(c, pts, 0.11, CARBON)
        for (i, j), t in names.items():
            m = ((pts[i][0] + pts[j][0]) / 2, (pts[i][1] + pts[j][1]) / 2)
            side = {(0, 1): "above right", (1, 2): "right", (0, 9): "above", (4, 9): "right"}[i, j]
            c.label(m, t, pos=side, gap=5, tick=True)
        for i, name, side in ((0, "C1", "above"), (1, "C2", "right"), (2, "C3", "right"), (9, "C8a", "above")):
            c.text(pts[i], name, pos=side, gap=5, size="footnotesize", color="muted")
        lines(c, at[0], 0.6, words)
