"""T2, Chapter 4, fig:mfx-opening-two-drops. Two drops under a leaf at five times, with a clock beside each picture. The sizes follow from the life of a cold drop at 50 percent."""

from _t2 import FILL, GREY, page, tint, words
from _t2_04 import cold, drop, math

from chb.figlib import FULL, figure

COLOURS = "real"
LEAF = "#3F7D3A"
RATE = cold(0.5)[1]


def width(d0, minutes):
    """The width in mm after a time."""
    s = (d0 / 1000) ** 2 - RATE * 60 * minutes
    return 1000 * math.sqrt(s) if s > 0 else 0.0


assert width(1, 30) == 0 and 0.74 < width(2, 30) ** 2 / 4 < 0.76


@figure("t2-04-opening-two-drops", size=(FULL, 2.7), kind="drawing",
        alt="Five pictures of a leaf with two hanging drops, one twice as wide as the other, at 6:00, 6:15, 6:30, 7:00 and 7:45. "
            "The small drop is gone at 6:30. The large one gets smaller slowly, then fast, and is small at 7:45.")
def views(c):
    page(c, FULL, 2.7)
    for k, minutes in enumerate((0, 15, 30, 60, 105)):
        x = 0.25 + 2.62 * k
        # the leaf: an upper edge, a lower edge on which the drops hang, and a rib
        top = [(x + 2.42 * i / 20, 5.35 + 0.42 * math.sin(math.pi * i / 20)) for i in range(21)]
        low = [(x + 2.42 * i / 20, 5.35 - 0.12 * math.sin(math.pi * i / 20)) for i in range(20, -1, -1)]
        c.path([*top, *low], closed=True, color=LEAF, width=1.0, fill=tint(LEAF, 0.35), layer=FILL)
        c.path([(x + 2.42 * i / 20, 5.35 + 0.16 * math.sin(math.pi * i / 20)) for i in range(21)], color=tint(LEAF, 0.75), width=0.8)
        for d0, at in ((1, 0.42), (2, 1.68)):
            r = 0.36 * width(d0, minutes)
            if r:
                drop(c, x + at, 5.27 - r, r)
        # the clock
        m = (x + 1.21, 1.95)
        c.circle(m, 0.72, color=GREY, width=1.3, fill="#FFFFFF", layer=FILL)
        for h in range(12):
            a = math.pi / 6 * h
            c.segment((m[0] + 0.6 * math.sin(a), m[1] + 0.6 * math.cos(a)), (m[0] + 0.68 * math.sin(a), m[1] + 0.68 * math.cos(a)), color=GREY, width=0.7)
        long, short = 2 * math.pi * (minutes % 60) / 60, 2 * math.pi * (6 + minutes / 60) / 12
        c.segment(m, (m[0] + 0.52 * math.sin(long), m[1] + 0.52 * math.cos(long)), color="ink", width=1.1)
        c.segment(m, (m[0] + 0.34 * math.sin(short), m[1] + 0.34 * math.cos(short)), color="ink", width=2.0)
        words(c, m[0], 0.8, f"{6 + minutes // 60}:{minutes % 60:02d}")
    words(c, 0.25, 6.4, "1 mm and 2 mm", pos="right")
    words(c, 13.2, 6.4, "still air, 20 °C, 50 percent of the moisture", pos="left", colour="mutedtext")
