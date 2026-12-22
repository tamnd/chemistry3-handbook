"""F2, Chapter 7, fig:cry-clear-and-over-full. A syrup cools over its solubility curve and drops back on it at a seed."""

from _f2_07 import PUSH, tint
from _f2_07_curves import SUGAR, SUGAR_COLOUR, at, when

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

S = 100 / 40 * 100                                         # g of sugar for 100 g of water
CROSS = when(SUGAR, S)
assert S == 250 and round(CROSS) == 46 and at(SUGAR, 20) == 203.9


@figure("f2-07-clear-and-over-full", size=(WIDE, 2.7), kind="graph",
        alt="The solubility curve of sugar from 10 to 60 degrees. A horizontal line at 250 grams runs from 50 degrees to the left, crosses the curve at 46 degrees and ends at 20 degrees. "
            "From there an arrow goes straight down to the curve at 204 grams, marked with the word seed.")
def way(c):
    c.view(-1.5, 13.6, -1.35, 8.1)
    f = ph.Frame(c, (10, 60), (180, 290), box=(0, 0, 12.0, 7.0))
    top = [(t, g) for t, g in SUGAR if 10 <= t <= 60]
    c.path([f(t, g) for t, g in top] + [f(60, 290), f(10, 290)], closed=True, color=None, fill=tint(PUSH, 0.9))
    f.axes("", "", xticks=range(10, 61, 10), yticks=(180, 200, 220, 240, 260, 280), grid=False, over=(0.3, 0.3))
    f.curve(([t for t, _ in top], [g for _, g in top]), color=SUGAR_COLOUR)
    c.arrow(f(50, S), f(36, S), color="ink", width=1.6)
    c.segment(f(37, S), f(20, S), color="ink", width=1.6)
    c.arrow(f(20, S), f(20, 205.5), color=PUSH, width=2.2)
    c.circle(f(50, S), 0.14, fill="ink", color=None)
    c.circle(f(CROSS, S), 0.14, fill="white", color="ink", width=1.2)
    c.circle(f(20, S), 0.14, fill=PUSH, color=None)
    c.text(f(50, S), "warm syrup", pos="below right", gap=4)
    c.text(f(31, S), "clear, with too much sugar", pos="above", gap=5)
    c.text(f(20, 228), "seed", pos="left", gap=5, color=PUSH)
    c.text(f(21, 228), "crystals grow", pos="right", gap=3, size="small")
    c.text(f(41, 238), "the water can hold this", pos="below right", gap=5, color=SUGAR_COLOUR, size="small")
    c.text((0.15, 7.7), "g of sugar in 100 g of water", pos="right", gap=0, size="small")
    c.text((12.0, -1.05), "temperature in °C", pos="left", gap=0, size="small")
