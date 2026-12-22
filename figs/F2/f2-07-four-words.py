"""F2, Chapter 7, fig:cry-four-words. Hot, little, slow and cold on the solubility curve of benzoic acid."""

from _f2_07 import GOOD, PUSH, tint
from _f2_07_curves import BENZOIC, BENZOIC_COLOUR, at, when

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

START = 2.00 / 50 * 100                                     # g for 100 g of water
CROSS = when(BENZOIC, START)
assert START == 4.0 and 88 < CROSS < 92


@figure("f2-07-four-words", size=(WIDE, 2.9), kind="graph",
        alt="The solubility curve of benzoic acid from 0 to 100 degrees, flat in the cold and steep in the heat. A way begins at 100 degrees and 4 grams, goes left to the curve and then down "
            "along it to 0 degrees. Hot stands at the right end, little at the height of the start, slow along the way down and cold at the left end.")
def words(c):
    c.view(-1.2, 13.4, -1.3, 8.2)
    f = ph.Frame(c, (0, 100), (0, 6.5), box=(0, 0, 12.0, 7.0))
    c.path([f(t, g) for t, g in BENZOIC] + [f(100, 0), f(0, 0)], closed=True, color=None, fill=tint(BENZOIC_COLOUR, 0.88))
    f.axes("", "", xticks=range(0, 101, 20), yticks=range(0, 7), grid=False, over=(0.3, 0.3))
    f.curve(([t for t, _ in BENZOIC], [g for _, g in BENZOIC]), color=BENZOIC_COLOUR)
    c.arrow(f(100, START), f(CROSS + 1, START), color="ink", width=1.8)
    lift = 0.30
    way = [(t, at(BENZOIC, t) + lift) for t in range(86, 5, -4)]
    c.path([f(t, g) for t, g in way], color="ink", width=1.8, smooth=True)
    c.arrow(f(9, at(BENZOIC, 9) + lift), f(2, at(BENZOIC, 2) + lift), color="ink", width=1.8)
    c.circle(f(100, START), 0.15, fill="ink", color=None)
    c.segment(f(0, START), f(CROSS - 1, START), color=GOOD, width=0.9, dash="dashed")
    c.text(f(100, 3.75), "hot", pos="below left", gap=4, color=PUSH, size="large")
    c.text(f(28, START), "little water: the way begins high up", pos="above", gap=3, color=GOOD)
    c.text(f(60, at(BENZOIC, 60) + 0.6), "slow", pos="above left", gap=3, color="ink", size="large")
    c.text(f(11, 0.72), "cold", pos="above", gap=2, color="#3B78A8", size="large")
    c.text((0.15, 7.7), "g of benzoic acid in 100 g of water", pos="right", gap=0, size="small")
    c.text((12.0, -1.05), "temperature in °C", pos="left", gap=0, size="small")
