"""P7, Chapter 13, fig:pwr-opening-where-is-the-rest. Kilometres for one kilogram: the pair on paper and the thing in the shop."""

import math

from _p7_13 import STRUT, names, page, tint

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

USE = 160                                              # Wh for one kilometre
PAIRS = (("lead", 171, 37.5, "car battery"), ("zinc", 336, 2600 / 24, "AA cell"), ("lithium-ion", 370, 75000 / 480, "pack of a car"), ("hydrogen, oxygen", 3657, None, ""))
KM = [(a / USE, None if b is None else b / USE) for _, a, b, _ in PAIRS]
assert [round(a, 1) for a, _ in KM] == [1.1, 2.1, 2.3, 22.9] and [round(b, 2) for _, b in KM[:3]] == [0.23, 0.68, 0.98]


@figure("p7-13-opening-where-is-the-rest", size=(FULL, 2.7), kind="graph",
        alt="Level bars on a scale of kilometres in powers of ten, from 0.1 to 100. On paper: lead 1.1, zinc 2.1, lithium-ion 2.3, hydrogen with oxygen 23. In the shop: car battery 0.23, "
            "AA cell 0.68, pack of a car nearly 1. The fourth pair has no second bar, only a question mark.")
def opening(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (-1, 2), (0, 4), box=(3.4, 1.15, 12.6, 6.3))
    f.axes("", "", "", "", xticks=(-1, 0, 1, 2), xticklabels=("0.1", "1", "10", "100"), yticks=(), over=0.15)
    names(c, f, "kilometres for one kilogram", "", down=0.8)
    for k, ((name, _, _, shop), (a, b)) in enumerate(zip(PAIRS, KM, strict=True)):
        y = 3.5 - k
        for km, top, low, fill in ((a, 0.36, 0.02, "white"), (b, -0.02, -0.36, tint("accent", 0.35))):
            if km is None:
                c.text(f(-0.97, y - 0.19), STRUT + "in the shop: ?", pos="right", gap=2)
                continue
            c.path([f(-1, y + low), f(math.log10(km), y + low), f(math.log10(km), y + top), f(-1, y + top)], closed=True, color="accent", width=0.9, fill=fill, layer=MARK)
            words = f"{km:.0f}" if km > 10 else f"{km:.1f}" if top > 0 or km > 0.9 else f"{km:.2f}"
            c.text(f(math.log10(km), y + (top + low) / 2), STRUT + words + (f", {shop}" if top < 0.1 else ""), pos="right", gap=3)
        c.text(f(-1, y), STRUT + name, pos="left", gap=4)
