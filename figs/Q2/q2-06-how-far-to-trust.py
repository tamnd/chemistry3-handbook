"""Q2, Chapter 6, fig:ens-how-far. The error of the computed entropy for stiff and for floppy molecules, with one shape for each."""

from _q2_06 import FULL, GREY, HYBRID, SMALL, TURN, figure, graph, page, rect, ring, triangle, words
from _q2_06_runs import climb, gas

H = 3.1
STIFF = (("nitrogen", r"N$_2$"), ("carbon-monoxide", "CO"), ("water", r"H$_2$O"), ("ammonia", r"NH$_3$"), ("carbon-dioxide", r"CO$_2$"))
FLOPPY = (("ethane", "ethane"), ("acetone", "acetone"), ("butane-anti", "butane"))
BOTH = []
for s, name in STIFF + FLOPPY:
    x = gas(s, stop="tight") if s == "acetone" else gas(s)
    BOTH.append((name, climb(x)["S"] - x["book"], climb(x, rule="mixed")["S"] - x["book"]))


@figure("q2-06-how-far-to-trust", size=(FULL, H), kind="graph",
        alt="ALT")
def f(c):
    page(c, H)
    g = graph(c, (1.5, 1.7, 12.9, 6.6), (0, 8), (-12, 8), [], [-12, -8, -4, 0, 4, 8], "", "computed minus table, in J/(mol K)")
    a, b = g(0, -1), g(8, 1)
    rect(c, a[0], a[1], b[0], b[1], color=None, fill=GREY, k=0.85, layer=0)
    c.segment(g(0, 0), g(8, 0), width=1.0)
    c.segment(g(5, -12), g(5, 8), color=GREY, width=0.7, dash="dashed")
    for i, (name, spring, mixed) in enumerate(BOTH):
        ring(c, g(i + 0.4, spring), color=HYBRID)
        c.path([(g(i + 0.62, mixed)[0] + 0.1 * dx, g(0, mixed)[1] + 0.1 * dy) for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True, color=TURN, width=1.2, fill="white")
        words(c, g(i + 0.5, 0)[0], 1.3, name, size=SMALL)
        if i > 4:
            words(c, g(i + 0.5, 0)[0], g(0, min(spring, mixed))[1] - 0.38, f"{spring:+.1f}, {mixed:+.1f}".replace("-", "$-$"), size=SMALL)
    words(c, g(2.5, 0)[0], g(0, 6.6)[1], "stiff")
    words(c, g(6.5, 0)[0], g(0, 6.6)[1], "with a twist")
    ring(c, (2.0, 0.85), color=HYBRID)
    words(c, 2.2, 0.85, "all waves as springs", pos="right", size=SMALL, color=HYBRID)
    rect(c, 6.9, 0.75, 7.1, 0.95, color=TURN, width=1.2)
    words(c, 7.3, 0.85, "with the mixing rule", pos="right", size=SMALL, color=TURN)
    words(c, 6.73, 0.35, "298.15 K and 1 bar, one shape for each molecule, B3LYP-D4 and def2-SVP; grey: within 1 J/(mol K)", size=SMALL, color=GREY)
