"""A2, Chapter 5, fig:ifr-three-views-carbonyl. The C=O of propanone: the valley, the two atoms, the formula. The valley is drawn from one value, 1715."""

from _a2_05 import FULL, INFRARED, Curve, invented, pencil, text

from chb.figlib import chem as ch
from chb.figlib import figure

assert round(pencil(1188, 6.856)) == 1715
SIDES = ((6.35, 3.5, 1), (3.35, 2.5, -1))                    # height, half of the length, way of the arrows


@figure("a2-05-three-views-carbonyl", size=(FULL, 2.4), panels=3, kind="three-views",
        alt="Three views of a C=O. What you see: a deep valley at 1715. What the particles do: a carbon and an oxygen atom go apart, and then they come together. What the symbols say: 130.28 times the root of 1188 over 6.856 is 1715.")
def views(see, do, symbols):
    ch.three_views(see, do, symbols, height=9)
    s = Curve(see, (0.8, 9.2, 2.7, 8.3), invented([(1715, 0.85, 26)], 1850, 1600), 1850, 1600, (1800, 1700, 1600), "", scale=(0.1, 1.0), floor=0.2)
    s.under(1715, "1715", gap=2)
    text(see, 5, 0.75, "in cm$^{-1}$")
    for y, half, way in SIDES:
        for d in (-0.17, 0.17):
            do.segment((5 - half + 0.9, y + d), (5 + half - 0.9, y + d), width=1.4)
        for who, x, fill, side in (("C", 5 - half, "#4B5563", -1), ("O", 5 + half, "#BE123C", 1)):
            do.circle((x, y), 0.9, n=60, color="ink", fill=fill, width=0.8)
            do.text((x, y), who, color="white", size="footnotesize", gap=0)
            do.arrow((x - side * way * 0.7, y - 1.35), (x + side * way * 0.7, y - 1.35), color=INFRARED, width=1.4)
    text(do, 5, 8.05, "apart, together")
    text(do, 5, 0.75, "51.4 THz")
    for y, t in ((6.6, r"130.28\sqrt{\dfrac{1188}{6.856}}"), (3.7, "=1715")):
        symbols.label((5, y), t, pos="center", color="ink")
