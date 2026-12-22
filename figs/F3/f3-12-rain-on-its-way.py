"""F3, Chapter 12, fig:awt-rain-on-its-way. A cloud from the sea to the mountains, and four rains. Each rain takes a fifth of the water
that is left; the model and its numbers are in _f3_12_rivers.py, with the factor from refs/usgsranges2002.yaml, page 5."""

from _f3_12 import HEAVY, LIGHT, tint
from _f3_12_rivers import cloud

from chb.figlib import FULL, figure

COLOURS = "real"
GROUND = ((3.1, 0.0), (5.0, 0.18), (8.0, 0.5), (10.4, 0.75), (12.4, 1.5), (13.9, 2.1), (15.4, 1.2))


def land(x):
    for (a, p), (b, q) in zip(GROUND, GROUND[1:], strict=False):
        if a <= x <= b:
            return p + (q - p) * (x - a) / (b - a)
    return 0.0


def puff(c, x, y, s):
    """A cloud of three round heaps on a flat base; s is its size."""
    for dx, dy, r in ((-0.62, 0.32, 0.42), (0.05, 0.55, 0.62), (0.7, 0.32, 0.4)):
        c.circle((x + s * dx, y + s * dy), s * r, fill=tint("muted", 0.72), color=None)
    c.polygon([(x - s * 0.62, y - s * 0.1), (x + s * 0.7, y - s * 0.1), (x + s * 0.7, y + s * 0.4), (x - s * 0.62, y + s * 0.4)],
              fill=tint("muted", 0.72), color=None)


@figure("f3-12-rain-on-its-way", size=(FULL, 2.7), kind="drawing",
        alt="A cloud moves from the sea over the land to a mountain, drawn five times and smaller each time. Its delta falls from "
            "minus 100 to minus 120, minus 139, minus 157 and minus 176. The water that is left is 80, 64, 51 and 41 percent. The four rains "
            "have the deltas minus 22, minus 43, minus 64 and minus 84.")
def rain_on_its_way(c):
    c.polygon([(0, -0.7), (3.4, -0.7), (3.1, 0), (0, 0)], fill="#A9C6D9", color=None)
    c.polygon([(3.1, 0), *GROUND[1:], (15.4, -0.7), (3.4, -0.7)], fill="#C9BE9F", color=None)
    c.text((1.4, -0.35), "sea, 0 ‰")
    y = 3.7
    for n, x in enumerate((1.4, 4.7, 7.7, 10.6, 13.5)):
        left, inside, rain = cloud(n)
        s = 1.25 * left ** (1 / 3)
        puff(c, x, y, s)
        c.text((x, y + 0.4 * s), f"\\textminus{-inside:.0f}")
        c.text((x, y + 1.62), f"{100 * left:.0f}\\%", color="ink")
        if n:
            for k in range(-2, 3):
                a = x + 0.2 * k * s
                c.segment((a, y - 0.3), (a - 0.1, y - 0.85), color=LIGHT, width=0.9)
            c.text((x, y - 1.2 if n < 4 else y - 1.15), f"\\textminus{-rain:.0f}", color=HEAVY)
        else:
            for k in (-1, 0, 1):
                c.arrow((x + 0.45 * k, 0.2), (x + 0.45 * k, 1.5), color="muted", width=0.8)
