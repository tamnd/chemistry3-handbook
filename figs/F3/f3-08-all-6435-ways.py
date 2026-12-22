"""F3, Chapter 8, fig:two-all-6435-ways. The gap for every way to deal the fifteen fillings, as a histogram."""

from _f3_08 import COMPOUNDS, FROM_AIR, GAP, GLOBE_GAP, deals, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GAPS = deals(COMPOUNDS, FROM_AIR)
assert len(GAPS) == 6435 and sum(abs(g) >= GLOBE_GAP - 1e-9 for g in GAPS) == 1
assert f"{min(GAPS):.4f}" == "-0.0099"
assert 0.66 < sum(abs(g) <= 0.0029 for g in GAPS) / 6435 < 0.675 and sum(abs(g) >= 0.0080 for g in GAPS) == 23
STEP = 0.5
COUNT = {}
for g in GAPS:
    k = int((1000 * g + 20) // STEP)
    COUNT[k] = COUNT.get(k, 0) + 1
assert sum(COUNT.values()) == 6435


@figure("f3-08-all-6435-ways", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A histogram of 6435 gaps between minus 12 and plus 12 milligrams. Most lie between minus 5 and plus 5, in several "
            "heaps, and the bars get lower to both sides. The real gap of 10.6 milligrams is one single deal far to the right.")
def all_6435_ways(c):
    f = ph.Frame(c, (-12.6, 12.6), (0, 1450))
    for k, n in COUNT.items():
        x = k * STEP - 20
        c.polygon([f(x, 0), f(x + STEP, 0), f(x + STEP, n), f(x, n)], fill=tint(GAP, 0.45), color=GAP, width=0.4)
    c.path([f(-12, 0), f(12, 0)], width=0.8)
    for x in range(-12, 13, 4):
        c.tick(f(x, 0))
        c.text(f(x, 0), str(x).replace("-", "\u2212"), pos="below", gap=3)
    for n in (0, 500, 1000):
        c.path([f(-12.2, n), f(-12, n)], width=0.7)
        c.text(f(-12.2, n), str(n), pos="left", gap=3)
    c.path([f(-12, 0), f(-12, 1350)], width=0.8)
    c.text(f(-11.7, 1330), "ways", pos="right", gap=0)
    c.text(f(0, -330), "gap, mg", pos="center")
    c.arrow(f(1000 * GLOBE_GAP, 480), f(1000 * GLOBE_GAP, 45), width=1.3, color=GAP)
    c.text(f(1000 * GLOBE_GAP, 720), "the list,", pos="center", color=GAP)
    c.text(f(1000 * GLOBE_GAP, 580), "one way", pos="center", color=GAP)
