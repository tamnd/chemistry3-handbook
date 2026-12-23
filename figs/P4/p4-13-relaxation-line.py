"""P4, Chapter 13, fig:jum-relaxation-line. 1/tau against the sum at rest, with the three points of the example."""

from _p4_13 import BACK, FORWARD, FULL, frame, page, rate_home, rings

from chb.figlib import figure

SUM, TAU = (0.10, 0.30, 1.0), (909, 769, 500)          # mmol/L and µs, ex:jum-two-constants
RATE = [1e6 / t for t in TAU]
assert [round(r, -2) for r in RATE] == [1100, 1300, 2000] == [round(rate_home(s / 1000)) for s in SUM]


@figure("p4-13-relaxation-line", size=(FULL, 2.85), kind="graph",
        alt="A straight line of one over tau against the sum of A and B from zero to 1.2 millimoles in a litre. It starts at 1000 per second and goes through three open rings at 1100, 1300 and "
            "2000 per second. A step under the line shows the slope.")
def line(c):
    page(c, FULL, 2.85)
    f = frame(c, (0, 1.2), (0, 2500), (1.5, 1.05, 9.3, 6.2))
    f.axes("[\\mathrm{A}] + [\\mathrm{B}]", "1/\\tau", "mmol/L", "1/s", xticks=(0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2), yticks=(0, 500, 1000, 1500, 2000, 2500),
           yticklabels=["0", "500", "1{,}000", "1{,}500", "2{,}000", "2{,}500"], over=0.3)
    f.curve(lambda s: rate_home(s / 1000), 0, 1.2, color=FORWARD, width=2.0)
    rings(c, f, SUM, RATE, "ink", 2.4)
    c.path([tuple(f(0.5, 1500)), tuple(f(0.9, 1500)), tuple(f(0.9, 1900))], color=FORWARD, width=1.0, dash="dashed")
    c.text(f(0.72, 1330), "slope: $k_1$, the way forward", pos="center", color=FORWARD)
    c.path([tuple(f(0.35, 520)), tuple(f(0.015, 960))], color=BACK, width=1.0, arrow="->")
    c.text(f(0.37, 480), "start: $k_{-1}$, the way back", pos="right", gap=0, color=BACK)
    c.text(f(0.2, 2250), "three invented points", pos="right", gap=0, color="muted")
