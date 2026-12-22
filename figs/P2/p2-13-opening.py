"""P2, Chapter 13, fig:sea-opening. A glass of sea water with a shell, and 35 years of the pH north of Hawaii."""

from _p2_13 import ACID, MARK, YEARS, column, line, shell, tumbler

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

COLOURS = "real"   # dark mode of the site keeps them
PH = column("ph")
SLOPE, AT0, _, _ = line(YEARS, PH)
assert len(PH) == 339 and round(SLOPE, 4) == -0.0019


@figure("p2-13-opening", size=(FULL, 2.9), kind="drawing",
        alt="Left: a glass of sea water with a small ribbed shell on its floor. Right: a graph of the pH of the surface "
            "water north of Hawaii from 1988 to 2023. 339 points make a band that goes up and down each year and "
            "falls from 8.11 to 8.04.")
def opening(c):
    top = tumbler(c, 1.7, 0, w=3.0, h=5.6, level=0.78)
    shell(c, 1.7, 0.12, 1.05)
    c.text((1.7, top + 0.35), "sea water", pos="center")
    f = ph.Frame(c, (1986, 2026), (7.98, 8.16), box=(5.4, 0.6, 14.6, 5.5))
    f.axes("\\text{year}", "\\mathrm{pH}", xticks=[1990, 2000, 2010, 2020], yticks=[8.00, 8.05, 8.10, 8.15])
    c.points(f.pts(YEARS, PH), color=MARK, r=1.3)
    f.curve(lambda x: AT0 + SLOPE * x, 1988.8, 2024, color=ACID)
