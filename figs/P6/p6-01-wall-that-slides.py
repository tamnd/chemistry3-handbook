"""P6, Chapter 1, fig:thr-wall-that-slides. The number of ways for each place of a wall between 30 and 10 atoms."""

from _p6_01 import BACK, FULL, MANY, WAY, atoms, bead, box, page, pl, rect, tint, words

from chb.figlib import figure


@figure("p6-01-wall-that-slides", size=(FULL, 3.0), kind="graph",
        alt="Above: a tube with a wall at three quarters of its length, 30 atoms on the left and 10 on the right. "
            "Below, on the same axis: a hill for the number of ways, compared with the best place, with its top at "
            "0.75.")
def f(c):
    page(c, FULL, 3.0)
    def rel(x):
        return (x / 0.75) ** 30 * ((1 - x) / 0.25) ** 10


    assert abs(rel(0.75) - 1) < 1e-12 and max(range(1, 1000), key=lambda k: rel(k / 1000)) == 750
    f = pl.Frame(c, (0, 1), (0, 1.1), box=(1.6, 1.3, 11.9, 4.5))
    f.axes("", "", xticks=(0, 0.25, 0.5, 0.75, 1), xticklabels=["0", "0.25", "0.5", "0.75", "1"], yticks=(0, 0.5, 1), over=0.2)
    words(c, 6.75, 0.35, "place of the wall, in lengths of the tube")
    words(c, 1.75, 4.55, "ways, best place = 1", pos="right", color=MANY)
    c.path([f(0, 0)] + [f(k / 300, rel(k / 300)) for k in range(301)] + [f(1, 0)], closed=True, color=None, fill=tint(MANY, 0.8), layer=BACK)
    f.curve(rel, 0, 1, color=MANY, n=300)
    wall = f(0.75, 0)[0]
    box(c, 1.6, 5.3, 11.9, 6.8)
    rect(c, wall - 0.09, 5.3, wall + 0.09, 6.8, fill="#111827", k=0.3)
    for q in atoms(11, 30, 1.6, 5.3, wall - 0.1, 6.8, r=0.12):
        bead(c, *q, r=0.12)
    for q in atoms(12, 10, wall + 0.1, 5.3, 11.9, 6.8, r=0.12):
        bead(c, *q, r=0.12)
    c.helper((wall, 5.3), f(0.75, 0))
    words(c, 5.4, 7.2, "30 atoms", color=WAY)
    words(c, (wall + 11.9) / 2, 7.2, "10 atoms", color=WAY)
