"""S13, Chapter 6, fig:tea-four-atoms-four-fences. The first six prices of Na, Mg, Al and Si: the fence moves by one each time."""

from _s13 import page
from _s13_06 import PRICES, bars, fence, fence_after

from chb.figlib import FULL, figure

FOUR = ("Na", "Mg", "Al", "Si")
AT = [fence_after(PRICES[s][:6]) for s in FOUR]
assert [k for k, _ in AT] == [1, 2, 3, 4] and [f"{r:.1f}" for _, r in AT] == ["9.2", "5.3", "4.2", "3.7"]


@figure("s13-06-four-atoms-four-fences", size=(FULL, 2.7), kind="graph",
        alt="Four small graphs with the first six prices of sodium, magnesium, aluminium and silicon, all on the same scale. The fence "
            "stands after 1 bar in sodium, after 2 in magnesium, after 3 in aluminium and after 4 in silicon. The price grows there "
            "9.2, 5.3, 4.2 and 3.7 times.")
def four(c):
    page(c, FULL, 2.7)
    for j, s in enumerate(FOUR):
        x0 = 0.25 + 3.35 * j
        k, r = AT[j]
        bars(c, (x0, 1.35, x0 + 2.95, 5.2), PRICES[s][:6], 210, groups=(k, 6 - k))
        fence(c, x0 + k * 2.95 / 6, 1.35, 5.2, f"{r:.1f} times", half=0.12)
        c.label((x0 + 1.47, 6.4), rf"\smash{{\mathrm{{{s}}}}}\vphantom{{\mathrm{{H}}}}", pos="center", size="large")
        c.text((x0 + 1.47, 0.75), f"{k} outer electron" + ("s" if k > 1 else ""))
