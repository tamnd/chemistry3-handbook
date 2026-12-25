"""P5, Chapter 11, fig:pes-lab-sorted. The scale of the lab with all thirty crosses."""

from _p5 import GREY, LOST, STRUT, cross, page, says
from _p5_11 import Axis, oval

from chb.figlib import FULL, figure

CROSSES = ((15.58, 11), (15.85, 1), (16.70, 3), (16.93, 4), (17.16, 3), (17.39, 1), (17.61, 1), (18.75, 5), (19.05, 1))


@figure("p5-11-lab-sort-the-electrons", size=(FULL, 2.8), kind="graph",
        alt="A scale from 15 to 20 electronvolts with thirty crosses in nine towers: 11 and 1 near 15.6, then 3, 4, 3, 1 and 1 from 16.7 to 17.6, then 5 and 1 near 18.8. "
            "A ring runs around each of the three groups, and they have the names sigma, pi and sigma star.")
def crosses(c):
    if sum(n for _, n in CROSSES) != 30:
        raise ValueError("the lab has thirty cards")
    page(c, FULL, 2.8)
    ax = Axis(c, 0.9, 12.4, 1.2, 15, 20, range(15, 21), 0, "price in eV")
    for e, n in CROSSES:
        for k in range(n):
            cross(c, ax(e), 1.45 + 0.36 * k, 0.12, colour=LOST, width=1.5)
    for e, a, y, b, name, words, top in ((15.69, 0.85, 3.25, 2.4, r"$\sigma$", "12 crosses", 5.95), (17.155, 1.75, 1.98, 1.35, r"$\pi$", "12 crosses", 3.65),
                                         (18.88, 0.95, 2.15, 1.4, r"$\sigma^*$", "6 crosses", 3.85)):
        c.path(oval(ax(e), y, a, b), color=GREY, width=1.0, dash="dashed")
        c.text((ax(e), top + 0.55), name, size="large")
        c.text((ax(e), top + 0.08), STRUT + words, color="mutedtext")
    says(c, 13.35, 6.8, "calculated places, invented numbers")
