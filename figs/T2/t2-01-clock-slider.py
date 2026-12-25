"""T2, Chapter 1, fig:stw-clock-slider. Two rulers in powers of ten that belong together: the way and the time of the clock
for sugar. On screen the interactive stw-clock."""

from _t2 import GREY, SUGAR, WATER, words
from _t2_01 import BACK, MARK, clock, page, rect

from chb.figlib import FULL, figure

WAYS = ("1 µm", "10 µm", "0.1 mm", "1 mm", "1 cm", "10 cm", "1 m")
TIMES = (["1 ms"], ["0.1 s", "a blink"], ["10 s", "two breaths"], ["16 min", "a break"], ["27 h", "a day"], ["111 days", "a season"], ["30 years"])
assert [float(f"{clock(10.0 ** (k - 6)):.1g}") for k in range(3)] == [0.001, 0.1, 10] and round(clock(1e-3) / 60) == 16


@figure("t2-01-clock-slider", size=(FULL, 2.35), kind="graph",
        alt="Two rulers under each other. The upper one has ways from 1 micrometre to 1 metre, the lower one the times that belong to "
            "them, from a millisecond to 30 years. A line at 1 millimetre points to 16 minutes.")
def views(c):
    page(c, FULL, 2.35)
    at = lambda k: 1.15 + 1.84 * k                                      # noqa: E731
    rect(c, 0.45, 3.35, 13.0, 4.15, colour=WATER, fill=WATER, k=0.9, width=0.9, layer=BACK)
    rect(c, 0.45, 1.05, 13.0, 2.35, colour=SUGAR, fill=SUGAR, k=0.92, width=0.9, layer=BACK)
    for k in range(7):
        x = at(k)
        hot = k == 3
        c.segment((x, 3.35), (x, 2.35), color="ink" if hot else GREY, width=1.6 if hot else 0.6, dash="solid" if hot else "dashed")
        words(c, x, 3.75, WAYS[k], colour=WATER)
        words(c, x, 1.7, TIMES[k], colour=SUGAR)
    c.circle((at(3), 2.85), 0.15, fill="ink", color="ink", width=0.8, layer=MARK)
    words(c, 0.45, 4.6, "the way that sugar has to go in water", pos="right", colour=WATER)
    words(c, 0.45, 0.6, "the time that it needs: ten times the way is a hundred times the time", pos="right", colour=SUGAR)
