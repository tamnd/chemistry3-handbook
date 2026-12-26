"""S15, Chapter 9, fig:mlr-map-with-the-solution-road. The map of Chapter 3 with a fourth place, the volume of a solution."""

from _s15 import MARK, page
from _s15_09 import place, road, words

from chb.figlib import FULL, figure


@figure("s15-09-map-with-the-solution-road", size=(FULL, 2.55), kind="drawing",
        alt="The map with the moles n in the middle. To the left a road with the sign M goes to the mass m, to the right a road with the sign N_A goes to the particles N. "
            "New: a road down with the sign c goes to the volume V of a solution. Moles divided by c give the volume, and volume times c gives the moles.")
def f(c):
    page(c, FULL, 2.55)
    y, w, h = 4.9, 2.8, 1.3
    n = place(c, 6.67, y, w, h, "moles", "n", MARK, strong=True)
    m = place(c, 1.65, y, w, h, "mass", "m")
    p = place(c, 11.69, y, w, h, "particles", "N")
    v = place(c, 6.67, 1.0, w, h, "volume", "V", "#B45309", strong=True)
    road(c, m, n, "M", r"{\div}\,M", r"{\times}\,M")
    road(c, n, p, r"N_\mathrm{A}", r"{\times}\,N_\mathrm{A}", r"{\div}\,N_\mathrm{A}")
    road(c, n, v, "c", r"{\div}\,c", r"{\times}\,c", "#B45309")
    words(c, 8.3, 1.2, ["the new place:", "litres of a solution"], pos="right", gap=0, color="mutedtext")
