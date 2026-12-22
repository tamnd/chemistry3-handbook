"""F3, Chapter 1, fig:val-lab-stairs. The same 60 simulated drops on a scale with steps of 1 g and on one with steps of 0.1 g."""

from _f3_01 import LATER, MEAN, READ
from _f3_01_lab import COARSE, DROPS, FINE, MASS, START, shown

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

assert COARSE == [4, 25, 46] and (FINE[0], FINE[-1], len(FINE)) == (1, 59, 29)
assert f"{2 / (46 - 4):.4f}" == "0.0476" and f"{28 * 0.1 / 58:.4f}" == "0.0483"
assert (shown(START, 1), shown(MASS[-1], 1)) == (142, 145) and f"{shown(START, 0.1):.1f} {shown(MASS[-1], 0.1):.1f}" == "142.3 145.2"


@figure("f3-01-lab-stairs", size=(FULL, 2.5), panels=2, cols=2, aspect="auto", kind="graph",
        alt="Two graphs of the display against the number of drops, from 0 to 60. Left, steps of 1 gram: the display stays at 142, jumps to 143 at "
            "drop 4, to 144 at drop 25 and to 145 at drop 46. Right, steps of 0.1 gram: a fine stair climbs from 142.3 to 145.2 grams. A thin "
            "line in both is the mass on the pan.")
def lab_stairs(cs):
    for c, step, words in ((cs[0], 1, "a scale with steps of 1 g"), (cs[1], 0.1, "a scale with steps of 0.1 g")):
        f = ph.Frame(c, (0, 60), (141.6, 145.8))
        f.axes("", "", xticks=range(0, 61, 10), yticks=range(142, 146), over=(0, 0))
        c.path(f.pts(list(range(DROPS + 1)), MASS), color=LATER, width=0.9)
        stair = []
        for k, m in enumerate(MASS):
            r = shown(m, step)
            stair += [f(k, stair_r) for stair_r in ([shown(MASS[k - 1], step)] if k else [])] + [f(k, r)]
        c.path(stair, color=READ, width=1.6)
        if step == 1:
            for k in COARSE:
                c.text(f(k + 0.8, shown(MASS[k], 1) - 0.62), f"drop {k}", pos="right", gap=0, color=MEAN)
        c.text(f(0, 146.15), "Display (g)", pos="center", gap=0)
        c.text(f(60, 140.75), "Drops", pos="left", gap=0)
        c.caption = words
