"""P2, Chapter 5, fig:far-van-t-hoff-line. ln K against 1/T for the splitting of N2O4 and for the making of ammonia."""

import math

from _p2_05 import AMMONIA, BACKWARD, POINTS, SPLIT, constant

from chb.figlib import FULL, figure
from chb.figlib import physics as pl


@figure("p2-05-van-t-hoff-line", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="ln K from minus 10 to 20 against 1000 K divided by T, from 1.4 to 3.8. The line of ammonia rises from minus 8 at the "
            "hot left end to 17 at 0 degrees Celsius. The line of N2O4 falls from 12 to minus 4. Three measured points between 27 "
            "and 111 degrees lie on it. On top is a scale in degrees Celsius.")
def van_t_hoff_line(c):
    pl.plot_frame(c, 1.4, 3.8, -10, 20, x="1000\\,\\mathrm{K}/T", y="", xticks=(1.5, 2, 2.5, 3, 3.5), yticks=(-10, -5, 0, 5, 10, 15, 20))
    c.label((1.4, 20), r"\ln K", pos="above left", gap=6)
    c.segment((1.4, 0), (3.8, 0), color="muted", width=0.6)
    for t in (0, 25, 100, 200, 300):
        x = 1000 / (273.15 + t)
        c.segment((x, 19.3), (x, 20), color="muted", width=0.8)
        c.text((x, 20), f"{t} °C", pos="above", gap=3)
    for terms, col in ((AMMONIA, BACKWARD), (SPLIT, "accent")):
        c.segment(*[(x, math.log(constant(terms, 1000 / x))) for x in (1.4, 3.7)], color=col, width=1.5)
    for t, k in POINTS:
        c.point((1000 / t, math.log(k)), r=2.6)
    c.label((2.15, 1.0), r"\mathrm{N_2 + 3\,H_2 \rightleftharpoons 2\,NH_3}", pos="above left", color=BACKWARD, gap=4)
    c.label((1.92, 8.0), r"\mathrm{N_2O_4 \rightleftharpoons 2\,NO_2}", pos="above right", color="accent", gap=3)
