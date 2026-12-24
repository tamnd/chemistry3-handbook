"""T1, Chapter 12, Section 2. The cost of a tonne against the hours of a year in which the plant runs. Our round numbers."""

from _t1 import page
from _t1_12 import GAS, MAIN, PARTS, PLANT, dot, line, plot, thousands, tint, tonne, words

from chb.figlib import FULL, figure

H = 3.2


@figure("t1-12-hours-of-a-year", size=(FULL, H), kind="graph",
        alt="A curve. Across go the hours of running in a year, up goes the cost of a tonne in dollars. A level red band from 0 to 150 is the gas. Above it the curve falls from 1980 dollars at 1000 hours to 1065 at 2000, 586 at 4200, 455 at 6000 and 368 at 8400 hours. The axis ends at 8760 hours, the length of a year.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.2, 12.4, 6.75), (0, 8760), (0, 2000), range(0, 8001, 1000), range(0, 2001, 500), xlabel="hours of running in a year",
              ylabel="dollars for a tonne", grid=True, tick=thousands, ytick=thousands)
    gas = PARTS["gas"]
    c.path([at(0, 0), at(8760, 0), at(8760, gas), at(0, gas)], closed=True, color=GAS, width=0.9, fill=tint(GAS, 0.62), layer=MAIN)
    line(c, at, tonne, 990, 8760, color=PLANT, width=2.0)
    for h in (1000, 2000, 4200, 6000, 8400):
        p = at(h, tonne(h))
        dot(c, p, PLANT)
        words(c, p[0] + (0.62 if h == 1000 else 0.4 if h == 2000 else 0.1), p[1] + (0.0 if h == 1000 else 0.36), thousands(tonne(h)), halo=True)
    words(c, *at(4400, gas / 2), "gas, 150")
    words(c, *at(6400, 1050), ["the plant and the people,", "76.2 million in a year,", "shared by fewer tonnes"], colour=PLANT, halo=True)
    c.segment(at(8760, 0), at(8760, 700), width=0.8)
    words(c, *at(8500, 800), "8760", halo=True)
