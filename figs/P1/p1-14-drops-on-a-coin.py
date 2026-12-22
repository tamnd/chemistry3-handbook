"""P1, Chapter 14, fig:sti-drops-on-a-coin. The home lab: a coin in a lid under a syringe, and two domes to scale."""

from _p1_14 import COLD, HOT
from _p1_14_lab import RIM, dome, volume

from chb.figlib import FILL, FULL, figure, tint

CREEPS = (0.02215, 786.0)                               # methanol at 25 °C, as a liquid with a cheap surface


def coin(c, x, y, big=1.0):
    wide, deep = big * RIM, big * 2
    c.polygon([(x - wide, y), (x + wide, y), (x + wide, y - deep), (x - wide, y - deep)], fill=tint("muted", 0.6), width=0.9)


def span(c, p, q, color="ink"):
    """An arrow with a head at each end."""
    middle = ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)
    c.arrow(middle, p, width=0.8, color=color)
    c.arrow(middle, q, width=0.8, color=color)


def drawn(c, x, y, line, colour):
    right = line[::8] + [(line[-1][0], 0.0)]
    ring = [(x - r, y + z) for r, z in reversed(right)] + [(x + r, y + z) for r, z in right]
    c.path(ring, closed=True, color=None, fill=tint(colour, 0.8), layer=FILL)
    c.path(ring, width=1.2, color=colour)


@figure("p1-14-drops-on-a-coin", size=(FULL, 3.1), panels=2, ratios=(1.0, 1.05), kind="apparatus",
        alt="Left: a coin lies in a flat lid. A syringe with no needle stands upright above it, and a drop falls from its tip "
            "onto the dome of water on the coin. An eye looks from the side. "
            "Right: two domes on a coin 24 millimetres wide, seen from the side. Water with an upright edge "
            "is 4.1 millimetres high. A liquid that creeps is about 0.9 millimetres high.")
def drops_on_a_coin(a, b):
    a.view(-26, 48, -11, 52)
    a.segment((-26, -4), (48, -4), width=1.4, color="muted")
    a.path([(-20, 0.5), (-20, -3.4), (20, -3.4), (20, 0.5)], width=1.2)
    coin(a, 0, -1.2)
    drawn(a, 0, -1.2, dome(75), COLD)
    y = 14                                              # the tip, about one centimetre above the coin
    a.polygon([(-2, y), (2, y), (2, y + 5), (-2, y + 5)], fill="white", width=0.9)
    a.polygon([(-7, y + 5), (7, y + 5), (7, y + 31), (-7, y + 31)], fill="white", width=0.9)
    a.polygon([(-6.7, y + 5.3), (6.7, y + 5.3), (6.7, y + 17), (-6.7, y + 17)], fill=tint(COLD, 0.8), color=None)
    a.polygon([(-6.7, y + 17), (6.7, y + 17), (6.7, y + 19.5), (-6.7, y + 19.5)], fill="muted", width=0.6)
    a.segment((0, y + 19.5), (0, y + 35), width=2.0, color="muted")
    a.segment((-5, y + 35), (5, y + 35), width=1.8)
    a.circle((0, 9.0), 1.7, color=COLD, fill=tint(COLD, 0.6))
    a.text((9, y + 22), "syringe, no needle", pos="right", size="footnotesize")
    span(a, (-10, y), (-10, 3.0))
    a.text((-11, 9.0), "1 cm", pos="left", size="footnotesize")
    e = 40                                              # the eye at the side
    a.path([(e - 4, 1), (e, 3.4), (e + 4, 1), (e, -1.4)], closed=True, smooth=True, width=1.0, fill="white")
    a.circle((e - 0.8, 1), 1.2, color=COLD, fill=COLD)
    a.segment((e - 5, 1), (14, 1), color=COLD, width=0.8, dash="dashed")
    a.text((e - 1, 7), "look from the side", pos="center", size="footnotesize", color=COLD)
    a.text((0, -7.4), "coin in a flat lid", pos="center", size="footnotesize")
    a.caption = "one hand, one coin, one liquid"

    b.view(-32, 46, -13, 50)                            # both panels have one scale, so the domes are drawn twice as large
    high, low = dome(90), dome(30, CREEPS)
    assert abs(high[0][1] - 4.1) < 0.05 and abs(low[0][1] - 0.94) < 0.01 and abs(volume(high) - 1.37) < 0.01
    big = 2.2
    for y, line, colour, words in ((26, high, COLD, "water, edge upright"), (0, low, HOT, "a liquid that creeps")):
        coin(b, 0, y, big)
        drawn(b, 0, y, [(big * r, big * z) for r, z in line], colour)
        b.text((0, y + big * line[0][1] + 3.5), words, pos="center", size="footnotesize", color=colour)
    for y, line, colour, words in ((26, high, COLD, "4.1 mm"), (0, low, HOT, "0.9 mm")):
        top = y + big * line[0][1]
        b.segment((0, top), (31, top), width=0.5, color="muted", dash="dotted")
        b.segment((big * RIM, y), (31, y), width=0.5, color="muted", dash="dotted")
        b.segment((30, y), (30, top), width=1.6, color=colour)
        b.text((32, (y + top) / 2), words, pos="right", size="footnotesize", color=colour)
    span(b, (-big * RIM, -7.5), (big * RIM, -7.5))
    b.text((0, -10.8), "24 mm", pos="center", size="footnotesize")
    b.caption = "two domes, computed"
