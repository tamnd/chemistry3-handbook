"""P2, Chapter 10, fig:sto-exr-boxes. For a problem: three boxes with the ions of one salt."""

from _p2_10 import box, disc, spread

from chb.figlib import FULL, figure

BOXES = (("A", 2, 4), ("B", 1, 8), ("C", 4, 2))
assert [m * x * x for _, m, x in BOXES] == [32, 64, 16]


@figure("p2-10-problem-boxes", size=(FULL, 2.4), kind="particles",
        alt="Three boxes of the same size. A has two calcium ions and four fluoride ions, B has one calcium ion and eight fluoride ions, "
            "C has four calcium ions and two fluoride ions.")
def boxes(c):
    for k, (name, m, x) in enumerate(BOXES):
        x0 = 9.1 * k
        box(c, x0, 0, x0 + 8.2, 6.6)
        spread(c, {"Ca^2+": m, "F-": x}, x0 + 0.2, 0.2, x0 + 8.0, 6.4, seed=3 + k, gap=0.25)
        c.text((x0 + 4.1, 7.3), name)
    disc(c, (6.6, -1.0), "Ca^2+")
    c.text((7.4, -1.0), "calcium ion", pos="right", gap=0)
    disc(c, (14.2, -1.0), "F-")
    c.text((14.95, -1.0), "fluoride ion", pos="right", gap=0)
