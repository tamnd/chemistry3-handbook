"""P3, Chapter 1, fig:zer-round-trip. Out on way 1 and home on way 2: what the gas has, and what has crossed the border."""

from itertools import accumulate

from _p3 import HEAT, STOCK, STRUT, WORK, page
from _p3_01 import HEATING, WORK_1, WORK_2

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

W, H = FULL, 3.0
Q = [0, *accumulate((HEATING, -WORK_1, -HEATING, WORK_2))]
WORKS = [0, *accumulate((0, WORK_1, 0, -WORK_2))]
U = [a + b for a, b in zip(Q, WORKS, strict=True)]
assert [round(u) for u in U] == [0, 748, 748, 0, 0] and round(Q[-1]) == 346 and round(WORKS[-1]) == -346
STEPS = ("warm", "grow", "cool", "shrink")


@figure("p3-01-round-trip", size=(W, H), kind="graph",
        alt="Two graphs against the four steps of a round trip: warm, grow, cool, shrink. Left: the energy of the gas goes up by 0.75 kilojoules, stays, falls back to zero and stays there. Right: "
            "the heat that has come in since the start climbs to 2.8 and ends at plus 0.35 kilojoules. The work falls to minus 2.1 and ends at minus 0.35 kilojoules.")
def round_trip(c):
    page(c, W, H)
    left = ph.Frame(c, (0, 4), (-2.5, 3), box=(0.95, 0.75, 5.75, 6.6))
    right = ph.Frame(c, (0, 4), (-2.5, 3), box=(7.45, 0.75, 12.25, 6.6))
    for f in (left, right):
        x0, y0, x1, y1 = f.box
        for k in range(5):
            c.segment(f(k, -2.5), f(k, 3), color="light", width=0.6)
        c.segment(f(0, 0), f(4, 0), color="ink", width=0.8)
        c.segment((x0, y0), (x0, y1), color="ink", width=0.8)
        for v in (-2, -1, 0, 1, 2, 3):
            c.tick(f(0, v), (-1, 0))
            c.text((x0 - 0.12, f(0, v)[1]), f"${v}$", pos="left", gap=1)
        for k, s in enumerate(STEPS):
            c.text((f(k + 0.5, 0)[0], 0.4), STRUT + s, size="footnotesize")
    c.text((0.95, 7.1), STRUT + "what the gas has, kJ", pos="right", gap=0)
    c.text((7.45, 7.1), STRUT + "what has crossed since the start, kJ", pos="right", gap=0)
    c.path([left(k, u / 1000) for k, u in enumerate(U)], color=STOCK, width=1.8)
    c.path([right(k, u / 1000) for k, u in enumerate(Q)], color=HEAT, width=1.8)
    c.path([right(k, u / 1000) for k, u in enumerate(WORKS)], color=WORK, width=1.8, dash="dashed")
    for f, v, colour in ((left, 0, STOCK), (right, Q[-1] / 1000, HEAT), (right, WORKS[-1] / 1000, WORK)):
        c.point(f(4, v), color=colour, r=2.8)
    c.point(left(0, 0), color=STOCK, r=2.8)
    c.point(right(0, 0), color=STOCK, r=2.8)
    c.text(left(1.5, 1.08), STRUT + r"energy $\Delta U$", color=STOCK)
    c.text(left(3.0, -0.35), STRUT + "back at 0", color=STOCK)
    c.text(right(1.62, 2.72), STRUT + "heat $q$", pos="left", gap=0, color=HEAT)
    c.text(right(2.25, -2.36), STRUT + "work $w$", pos="right", gap=0, color=WORK)
    c.text((12.4, right(0, 0.42)[1]), STRUT + "+0.35", pos="right", gap=0, color=HEAT)
    c.text((12.4, right(0, -0.42)[1]), STRUT + "−0.35", pos="right", gap=0, color=WORK)
