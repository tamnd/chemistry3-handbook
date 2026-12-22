"""F3, Chapter 8, fig:two-gap-in-two-lights. The same gap with little scatter and with much."""

from _f3_08 import AIR, GAP, MADE, deviation, mean

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

# Made-up errors in mg: eight for each group, with the mean zero. The left panel has a tenth of them.
ONE = [-13, -9, -6, -2, 1, 5, 10, 14]
TWO = [-18, -8, -4, -1, 3, 6, 9, 13]
assert sum(ONE) == sum(TWO) == 0 and max(deviation(ONE), deviation(TWO)) < 11
LEFT, RIGHT = 95.0, 105.0
WIDE = [[LEFT + e for e in ONE], [RIGHT + e for e in TWO]]
NARROW = [[LEFT + e / 10 for e in ONE], [RIGHT + e / 10 for e in TWO]]
for _p in (WIDE, NARROW):
    assert abs(mean(_p[1]) - mean(_p[0]) - 10) < 1e-9
assert max(max(g) - min(g) for g in NARROW) < 3.2 and 36 <= max(WIDE[1]) - min(WIDE[0])


@figure("f3-08-gap-in-two-lights", size=(FULL, 1.75), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two pictures with the same axis from 80 to 120 milligrams. Left: two tight groups of dots at 95 and at 105 "
            "milligrams, far apart from each other. Right: two groups with the same means, but the dots are spread so "
            "widely that the groups run into each other.")
def gap_in_two_lights(cs):
    for c, groups, words in zip(cs, (NARROW, WIDE), ("little scatter", "much scatter"), strict=True):
        f = ph.Frame(c, (79, 121), (0, 5))
        c.path([f(80, 0), f(120, 0)], width=0.8)
        for t in (80, 90, 100, 110, 120):
            c.tick(f(t, 0))
            c.text(f(t, 0), f"{t}", pos="below", gap=3)
        c.text(f(100, -1.45), "mass, mg", pos="center")
        for g, colour, y in zip(groups, (MADE, AIR), (1.0, 2.2), strict=True):
            for v in g:
                c.point(f(v, y), color=colour, r=2.0)
            c.path([f(mean(g), y - 0.45), f(mean(g), y + 0.45)], color=colour, width=1.5)
        c.path([f(95, 1.45), f(95, 3.5)], color=GAP, width=0.4, dash="dashed")
        c.path([f(105, 2.65), f(105, 3.5)], color=GAP, width=0.4, dash="dashed")
        c.arrow(f(95, 3.4), f(105, 3.4), color=GAP, width=1.1, both=True)
        c.text(f(100, 3.4), "10 mg", pos="above", color=GAP)
        c.caption = words
