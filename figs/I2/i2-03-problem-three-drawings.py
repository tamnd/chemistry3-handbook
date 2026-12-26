"""I2, Chapter 3, fig:cis-three-drawings. One formula with three en, drawn on a hexagon, a prism and an octahedron."""

from _i2_03 import bow, hand, hexagon, number, octahedron, page, panel, prism

from chb.figlib import FULL, figure

INKY = "#334155"


@figure("i2-03-problem-three-drawings", size=(FULL, 1.85), aspect="auto", kind="drawing",
        alt="Three drawings of a cobalt with six nitrogen atoms and three bows. J is a flat star. K is a straight prism with a bow along each upright edge. L is an "
            "octahedron, and its bows join three pairs of neighbours like the blades of a propeller.")
def problem_three_drawings(c):
    page(c, FULL, 1.85)
    pairs = (((0, 1), (2, 3), (4, 5)), ((0, 3), (1, 4), (2, 5)), ((0, 5), (2, 1), (3, 4)))
    assert hand(pairs[2]) == "Λ"
    for k, name in enumerate("JKL"):
        x, y = 2.3 + 4.43 * k, 2.25
        panel(c, x - 2.12, 0.1, x + 2.12, 4.6)
        if k == 0:
            at = hexagon(c, x, y, "Co", ["N"] * 6, s=1.35, r=0.28, frame=False)
        elif k == 1:
            at = prism(c, x + 0.1, y, "Co", ["N"] * 6, s=1.12, r=0.28, frame=False)
        else:
            at = octahedron(c, x, y, "Co", ["N"] * 6, s=1.35, r=0.28)
        for p, q in pairs[k]:
            bow(c, at[p], at[q], (x, y), out=0.28, colour=INKY, a=0.28, b=0.28, width=2.2)
        number(c, (x - 1.78, 4.23), name)
