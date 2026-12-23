"""S14, Chapter 9, fig:gec-solution-pairs. The four pairs of the problem with their boiling points."""

from _s14 import page
from _s14_09 import PAIRS, celsius, deg, four_pairs

from chb.figlib import FULL, figure

WHY = ("size: many more electrons", "shape: the chain boils higher", "ends: the polar one boils higher", "size wins against the ends")
assert all(celsius(a[0]) < celsius(b[0]) for k, (a, b) in enumerate(PAIRS) if k != 1) and celsius("hexane") > celsius("2,2-dimethylbutane")


@figure("s14-09-solution-who-boils-first", size=(FULL, 3.6), kind="molecule-3d",
        alt="The same four frames with boiling points. (a) Methane -161, tetrachloromethane 77 °C: size. (b) Hexane 69, 2,2-dimethylbutane 50 °C: shape. (c) Propane -42, "
            "chloromethane -24 °C: ends. (d) HCl -85, chlorine -34 °C: size wins against the ends.")
def solution(c):
    page(c, FULL, 3.6)

    def words(two):
        first = min(two, key=lambda m: celsius(m[0]))
        return [(deg(celsius(m[0])), "boils first" if m is first else "") for m in two], WHY[PAIRS.index(two)]
    four_pairs(c, words)
