"""P1, Chapter 2, fig:mol-gram-bridge. On a log ruler the step from one atom to a mole is equally long for each atom.
The still twin of the moving figure interactive/gram-bridge."""

import math

from _p1_02 import ATOM, MARK, NA, U

from chb.figlib import FULL, figure, tint

ROWS = (("H", "hydrogen"), ("C", "carbon"), ("Cu", "copper"))
GRAM = math.log10(1 / U)                          # the place of 1 g on the ruler in u
LOW, END = -4 + GRAM, 29.2                        # 0.0001 g, and the end of the ruler


@figure("p1-02-gram-bridge", size=(FULL, 2.5), kind="graph",
        alt="A ruler of masses from 1 u to a thousand grams, where each step to the right is a factor of ten. Three "
            "arrows start at the mass of one atom: hydrogen 1.008 u, carbon 12.011 u, copper 63.546 u. All three are "
            "equally long, a factor of 6.022 times ten to the 23, and end at 1.008 g, 12.011 g and 63.546 g.")
def gram_bridge(c):
    top, bottom = 6.6, -1.0
    c.polygon([(LOW, bottom), (END, bottom), (END, top), (LOW, top)], fill=tint(MARK, 0.88), color="white", width=0)
    c.text(((LOW + END) / 2, top - 0.55), "a balance can feel it", color="mutedtext")
    for x, y in ((0, top), (GRAM, top - 1.1)):
        c.segment((x, bottom), (x, y), color="muted", width=0.6, dash="dashed")
    for k, (symbol, name) in enumerate(ROWS):
        y, x = 4.4 - 2.05 * k, math.log10(ATOM[symbol])
        end = x + math.log10(NA)
        assert f"{ATOM[symbol] * U * NA:.3f}" == f"{ATOM[symbol]:.3f}"
        c.arrow((x, y), (end, y), color=MARK, width=1.4)
        c.point((x, y), color=MARK)
        c.text((x + 0.25, y + 0.62), f"one {name} atom, {ATOM[symbol]:.3f} u", pos="right", gap=0)
        c.text((end + 0.25, y), f"{ATOM[symbol]:.3f} g", pos="right", gap=0)
    c.label((14.4, 5.05), "\\times\\, 6.022 \\times 10^{23}", pos="center", color=MARK)
    for y, zero, words, side in ((top, 0.0, "u", 1), (bottom, GRAM, "g", -1)):
        c.segment((-1, y), (END, y), width=0.8)
        for e in range(-24, 28, 3):
            x = e + zero
            if -1 <= x <= END:
                c.segment((x, y), (x, y + 0.25 * side), width=0.7)
                c.label((x, y + 0.85 * side), "1" if e == 0 else f"10^{{{e}}}", pos="center", tick=True)
        c.text((END + 0.3, y), words, pos="right", gap=0)
