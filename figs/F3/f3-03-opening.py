"""F3, Chapter 3, fig:sca-opening. One rod, five pieces, 100 results."""

from _f3_03 import MEAN, READ, SPOTS, percent, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

LEFT, RIGHT = 1.0, 12.4                 # cm, the ends of the rod in the drawing
BARS = (1, 5, 20, 50, 85)


def place(bar):
    """The middle of a bar of 1 m in the drawn rod of 100 m."""
    return LEFT + (RIGHT - LEFT) * (bar - 0.5) / 100


@figure("f3-03-opening", size=(FULL, 3.3), kind="drawing",
        alt="A long rod is drawn at the bottom, with five short pieces marked in it: bars 1, 5, 20, 50 and 85 of 100. A "
            "line leads from each piece to a column of twenty dots. The height of a dot is the magnesium that one "
            "analysis found. In every column the dots are thrown between 0.062 and 0.076 percent, and one dot over bar "
            "50 stands alone at 0.082.")
def opening(c):
    f = ph.Frame(c, (0, 5), (60, 84), box=(LEFT, 2.1, RIGHT, 7.6))
    c.path([f(0, 84), f(0, 60), f(5, 60)], width=0.5)
    for k in range(60, 85, 4):
        c.path([f(0, k), f(5, k)], color="light", width=0.4, layer=BACK)
        c.label(f(0, k), percent(k), pos="left", size="footnotesize", tick=True)
    c.text((LEFT, 7.95), "magnesium found, in percent", pos="right", gap=0)
    c.path([(LEFT, 0), (RIGHT, 0), (RIGHT + 0.22, 0.16), (RIGHT + 0.22, 0.46), (LEFT + 0.22, 0.46), (LEFT, 0.3)],
           closed=True, width=0.8, fill=tint("ink", 0.88))
    c.path([(LEFT, 0.3), (RIGHT, 0.3), (RIGHT + 0.22, 0.46)], width=0.6)
    c.path([(RIGHT, 0), (RIGHT, 0.3)], width=0.6)
    for i, bar in enumerate(BARS):
        x = place(bar)
        c.polygon([(x - 0.09, 0), (x + 0.09, 0), (x + 0.09, 0.3), (x - 0.09, 0.3)], fill=MEAN, color=MEAN, width=0.4)
        foot = f(i + 0.5, 60)
        c.path([(x, 0.5), (foot[0], 1.45)], color="muted", width=0.5)
        c.text((foot[0], 1.75), f"bar {bar}")
        for b, p, *pair in SPOTS:
            if b == bar:
                for j, v in enumerate(pair):
                    c.point(f(i + 0.13 + 0.073 * (p - 1) + 0.037 * j, v), color=READ, r=1.7)
    c.text(((LEFT + RIGHT) / 2, -0.35), "a rod of about 100 m, cut into 100 bars")
