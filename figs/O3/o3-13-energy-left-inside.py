"""O3, Chapter 13: energy left inside."""

from _o3_13 import FAST, INK, IODINE, SLOW, Graph, lines, page
from chb.figlib import FULL, figure


@figure("o3-13-energy-left-inside", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="A falling curve. Across is the speed of iodide as a part of its largest speed, from 0 to 1. Upwards is the part of "
            "the energy that stays in the molecule. It falls from 100 percent at 0 to nothing at 1. Marks: an example of a slow ion of the fast meeting at 0.25 "
            "with 94 percent, edge of the disc at 0.71 with 50 percent, straight hit at 0.97 with 6 percent.")
def energy_left_inside(c):
    page(c, FULL, 2.45)
    g = Graph(c, (0, 1), (0, 100), (2.2, 1.25, 7.0, 4.2), (0, 0.25, 0.5, 0.75, 1), [(v, str(v)) for v in (0, 25, 50, 75, 100)],
              "speed of iodide divided by its largest speed", "energy inside, percent", fmt=lambda v: f"{v:g}")
    c.path([g(k / 60, 100 * (1 - (k / 60) ** 2)) for k in range(61)], color=INK, width=1.7)
    for v, t in ((260 / FAST, ["260 m/s, an example:", "a slow ion, fast meeting"]), (450 / SLOW, ["450 m/s, slow meeting:", "edge of the disc"]), (1000 / FAST, ["1,000 m/s, fast meeting:", "the straight hit"])):
        p = g(v, 100 * (1 - v * v))
        c.circle(p, 0.1, fill=IODINE, color="white", width=0.6, layer=3)
        far = 1.2 if v < 0.3 else 0.0                              # the first label stays clear of the name of the axis
        if far:
            c.segment((p[0] + 0.15, p[1] + 0.03), (p[0] + far + 0.1, p[1] + 0.12), color=IODINE, width=0.6)
        lines(c, p[0] + 0.25 + far, p[1] + 0.22, t, IODINE, pos="right")
