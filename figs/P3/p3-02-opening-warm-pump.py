"""P3, Chapter 2, fig:acc-opening. A hand pump on the valve of a tyre, before and after thirty strokes (two made-up temperatures)."""

from math import cos, pi, sin

from _p3 import GREY, STRUT, WORK, page
from _p3_01 import display
from _p3_02 import COOL, HOT, RUBBER, cylinder, molecules

from chb.figlib import FULL, figure

W, H = FULL, 2.85


def scene(c, x, hot):
    colour = HOT if hot else COOL
    c.circle((x + 3.4, 2.2), 1.45, color=RUBBER, width=7.0)
    c.circle((x + 3.4, 2.2), 1.2, color=GREY, width=1.0)
    c.circle((x + 3.4, 2.2), 0.14, color=GREY, width=1.2)
    for k in range(6):
        a = pi * k / 6 + 0.2
        c.segment((x + 3.4 - 1.2 * cos(a), 2.2 - 1.2 * sin(a)), (x + 3.4 + 1.2 * cos(a), 2.2 + 1.2 * sin(a)), color=GREY, width=0.4)
    c.path([(x + 0.75, 0.95), (x + 1.35, 0.7), (x + 2.2, 1.0), (x + 2.38, 1.55)], color="ink", width=2.2, smooth=True)
    top = cylinder(c, x, 0.8, 0.8, 3.6, 0.75 if hot else 2.9, fill=colour, rod=2.4)
    molecules(c, (x, 0.85, x + 0.8, top - 0.2), 7, seed=4, r=0.05, colour=colour)
    c.segment((x - 0.25, top + 2.4), (x + 1.05, top + 2.4), color="ink", width=4.0)
    c.segment((x - 0.4, 0.72), (x + 1.2, 0.72), color="ink", width=3.0)


@figure("p3-02-opening-warm-pump", size=(W, H), kind="drawing",
        alt="A hand pump that is joined to the valve of a tyre, twice. Before the pumping the thermometer at the foot of the pump shows 20 degrees Celsius. After thirty strokes the piston is down, "
            "the foot of the pump is warm, and the thermometer shows 31 degrees.")
def pump(c):
    page(c, W, H)
    for x, hot, value, head in ((1.5, False, "20 °C", "before"), (8.4, True, "31 °C", "after 30 strokes")):
        scene(c, x, hot)
        display(c, x + 3.4, 4.65, value, w=1.6)
        c.path([(x + 2.6, 4.65), (x + 1.7, 4.4), (x + 1.35, 2.2), (x + 0.86, 1.15)], color="muted", width=1.5, smooth=True)
        c.text((x + 3.4, 5.35), STRUT + head, color=HOT if hot else COOL)
        c.segment((x - 1.1, 0.62), (x + 5.05, 0.62), color=GREY, width=0.8)
        c.text((x + 1.1, 0.25), STRUT + "foot of the pump", size="footnotesize", color="mutedtext")
    c.polygon([(8.35, 0.8), (9.25, 0.8), (9.25, 1.5), (8.35, 1.5)], color=HOT, width=1.8)
    c.arrow((7.75, 5.3), (7.75, 4.3), color=WORK, width=1.6)
    c.text((7.6, 4.8), STRUT + "push", pos="left", gap=0, color=WORK)
