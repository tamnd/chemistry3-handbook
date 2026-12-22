"""P1, Chapter 13, fig:gas-window-of-1662. Pressure times volume, over its value at the start: Boyle's air beside real gases."""

from _p1_13 import AIR, MEAN, MERCURY, PUSH, PV, P
from _p1_13_real import VOLUME

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

BAR = 0.0338639                                          # bar for one inch of mercury at 0 °C
# L/mol at 300 K and 2 bar: NIST Chemistry WebBook, read on 2026-12-22
USED = {"N2": (1, 2, 50, 100, 200, 400), "CO2": (1, 2, 10, 20, 40, 60)}
TWO = {"N2": 12.4673, "CO2": 12.3497}
ROOM = {g: {p: TWO[g] if p == 2 else VOLUME[g][p] for p in USED[g]} for g in USED}
SHARE = {g: {p: p * v / ROOM[g][1] for p, v in sorted(ROOM[g].items())} for g in ROOM}
assert [round(100 * (SHARE["CO2"][p] - 1), 1) for p in (2, 10, 20, 40)] == [-0.5, -4.6, -10.0, -22.9]
assert [round(100 * (SHARE["N2"][p] - 1), 1) for p in (50, 100, 200, 400)] == [-0.3, 0.5, 5.7, 24.9]
FALL = SHARE["CO2"][2] - 1
assert round(300 * FALL, 1) == -1.5


@figure("p1-13-window-of-1662", size=(FULL, 2.6), panels=2, kind="graph",
        alt="Two graphs of pressure times volume over its value at the start. In (a), up to 5 bar, the 25 points of 1662 "
            "scatter by less than 1 percent around 1, nitrogen lies on 1, and carbon dioxide falls to 0.995 at 2 bar. "
            "In (b), up to 400 bar, nitrogen stays at 1 up to 100 bar and rises to 1.25, and carbon dioxide falls to 0.58 "
            "at 60 bar.")
def window(a, b):
    f = ph.Frame(a, (0, 5), (0.96, 1.04), box=(0, 0, 7.2, 5.4))
    f.axes("p", "", "bar", "", [0, 1, 2, 3, 4, 5], [0.96, 0.98, 1, 1.02, 1.04], grid=False,
           yticklabels=["0.96", "0.98", "1.00", "1.02", "1.04"])
    g = ph.Frame(b, (0, 400), (0, 1.4), box=(0, 0, 7.2, 5.4))
    g.axes("p", "", "bar", "", [0, 100, 200, 300, 400], [0, 0.25, 0.5, 0.75, 1, 1.25], grid=False)
    a.segment(f(0, 1), f(5, 1), width=0.8, dash="dashed")
    b.segment(g(0, 1), g(400, 1), width=0.8, dash="dashed")
    a.points(list(f.pts(P * BAR, PV / MEAN)), color=MERCURY, r=1.7)
    a.curve([f(1, 1), f(4.2, 1 + 3.2 * FALL)], color=PUSH, width=0.8, dash="dotted")
    for gas, colour in (("N2", AIR), ("CO2", PUSH)):
        for p in (1, 2):
            a.point(f(p, SHARE[gas][p]), color=colour, r=2.7)
        data = list(SHARE[gas].items())
        b.curve([g(*q) for q in data], color=colour, width=0.7, dash="dotted")
        for q in data:
            b.point(g(*q), color=colour, r=2.7)
    a.label(f(3.1, 0.982), r"\mathrm{CO_2}", color=PUSH, pos="center")
    a.label(f(2.0, 1.013), r"\mathrm{N_2}", color=AIR, pos="center")
    a.text(f(3.4, 1.015), "air, 1662", color=MERCURY)
    b.label(g(105, 0.62), r"\mathrm{CO_2}", color=PUSH, pos="center")
    b.label(g(265, 1.21), r"\mathrm{N_2}", color=AIR, pos="center")
    for h, c in ((f, a), (g, b)):
        c.text((0, 6.1), "$pV$ over its value at the start", pos="right", size="footnotesize")
