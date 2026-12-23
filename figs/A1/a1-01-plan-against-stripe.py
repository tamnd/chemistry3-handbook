"""A1, Chapter 1, fig:qst-stripe. A walk over a field with stripes, with a step of 6 m and of 5 m."""

from _a1 import ANALYTE, RIGHT, STRUT, WRONG, page
from _a1_01 import W

from chb.figlib import FULL, figure

PERIOD, WIDTH, RICH, POOR, LONG, FIRST = 6, 2, 90, 30, 60, 1.5


def soil(x):
    return RICH if x % PERIOD < WIDTH else POOR


def mean(step):
    return sum(soil(FIRST + step * k) for k in range(10)) / 10


FIELD = (WIDTH * RICH + (PERIOD - WIDTH) * POOR) / PERIOD
assert FIELD == 50 and mean(6) == 90 and mean(5) == 54


@figure("a1-01-plan-against-stripe", size=(FULL, 2.05), aspect="auto", kind="map",
        alt="Two walks over the same striped field. With a step of 6 metres all ten spoons fall into a dark stripe, and the mean is 90. With a step of 5 metres "
            "four spoons fall into dark stripes and six between them, and the mean is 54. The mean of the field is 50.")
def stripes(c):
    page(c, FULL, 2.05)
    x0, k = 0.2, 10.6 / LONG
    for step, y0 in ((6, 2.95), (5, 0.75)):
        h = 1.35
        c.polygon([(x0, y0), (x0 + k * LONG, y0), (x0 + k * LONG, y0 + h), (x0, y0 + h)], fill="#EFE6CC", color=None)
        for s in range(0, LONG, PERIOD):
            c.polygon([(x0 + k * s, y0), (x0 + k * (s + WIDTH), y0), (x0 + k * (s + WIDTH), y0 + h), (x0 + k * s, y0 + h)], fill="#C49A4E", color=None)
        for i in range(10):
            x = FIRST + step * i
            c.circle((x0 + k * x, y0 + h / 2), 0.13, n=24, fill=ANALYTE, color="white", width=0.8)
            c.text((x0 + k * x, y0 - 0.03), STRUT + str(soil(x)), pos="below", color="mutedtext")
        colour = WRONG if step == 6 else RIGHT
        c.text(((x0 + k * LONG + W) / 2, y0 + h - 0.28), STRUT + f"step {step} m")
        c.text(((x0 + k * LONG + W) / 2, y0 + h - 0.83), STRUT + f"mean {mean(step):.0f}", color=colour)
    c.text((x0, 4.78), STRUT + "mg/kg in each spoon; the field has a mean of 50", pos="right", color="mutedtext")
