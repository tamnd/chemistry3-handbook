"""P10, Chapter 7, a problem. The curve of the last three thousand years."""

from _p10_07 import draw_curve, name, page, plot, says

from chb.figlib import FULL, figure

H = 3.5


@figure("p10-07-problem-last-3000-years", size=(FULL, H), kind="graph",
        alt="The curve IntCal20 from 1000 BC to AD 1950. It falls from 2,830 to about 200 with many waves. It is level from 750 to 420 BC near 2,450 and wavy from AD 1650 to 1950 between 90 and 260.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.15, 13.0, 8.0), (-1000, 1950), (0, 3000), (-1000, -500, 1, 500, 1000, 1500, 1950), tuple(range(0, 3001, 200)), "year", "radiocarbon age BP", grid=True, tick=name, ytick=lambda v: f"{v:,}")
    draw_curve(c, at, -1000, 1950, step=5, width=1.4)
    says(c, 13.35, 0.2, "drawn from IntCal20")
