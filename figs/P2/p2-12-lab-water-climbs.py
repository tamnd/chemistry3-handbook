"""P2, Chapter 12, fig:cor-lab-water-climbs. Simulated readings of the steel-wool lab. No person has done the lab yet.

The model: the rate goes with the oxygen that is left, so h = END (1 - exp(-k t)). We chose the constant k of the bare wool
and of the wool with oil. They are not measured. Each reading has a random error of 1 mm, and each piece of wool its own k.
"""

import math
import random

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TIMES = (0, 10, 20, 30, 45, 60, 90, 120)                                     # minutes
H, VOLUME, TEMP, P, VAPOUR = 120.0, 300e-6, 295.15, 101325.0, 2645.0         # mm, m3, K, Pa, Pa of water at 22 C
END = 25.0                                                                   # mm, 0.208 of H
K = {"B": 0.025, "F": 0.005}                                                 # 1/min, our choice
READ, SPREAD = 1.0, 0.15                                                     # mm; the part by which one wool differs from the next
F, R = 96485.33212, 8.314462618


def _numbers():
    """The numbers of the text."""
    n = 0.2095 * (P - VAPOUR) * VOLUME / (R * TEMP)                          # mol of O2 under one glass
    assert round(n * 1000, 1) == 2.5 and round(n * 4 / 3 * 55.845, 2) == 0.19
    mm = (P - VAPOUR) * VOLUME / H / (R * TEMP)                              # mol of gas for each mm of climb
    assert round(mm * 1000, 2) == 0.10 and round(4 * F * mm) == 39 and round(4 * F * n, -1) == 980
    assert round(4 * F * n * K["B"] / 60, 1) == 0.4                          # A at the start
    assert round(math.log(2) / K["B"]) == 28 and round(math.log(2) / K["F"]) == 139
    # the pressure of the water that has climbed (h is 5 mm above the dish at the end) changes END by little
    lo, hi = 0.0, 60.0
    for _ in range(60):
        h = (lo + hi) / 2
        if (H - h) * (P - VAPOUR - 9.8 * (h - 20)) > 0.7905 * H * (P - VAPOUR + 9.8 * 20):
            lo = h
        else:
            hi = h
    assert round(lo) == END


def one(rnd, k):
    k *= math.exp(rnd.gauss(0, SPREAD))
    h = [max(0.0, END * (1 - math.exp(-k * t)) + rnd.gauss(0, READ)) if t else 0.0 for t in TIMES]
    return [round(x) for x in h], round(END + rnd.gauss(0, READ))


def slope(h, end):
    """The constant from a line through zero, with the readings below 0.8 of the end height."""
    pts = [(t, math.log(1 - x / end)) for t, x in zip(TIMES, h) if t and x < 0.8 * end]
    return -sum(t * y for t, y in pts) / sum(t * t for t, _ in pts)


SET = random.Random(12)
B, C, OIL = one(SET, K["B"]), one(SET, K["B"]), one(SET, K["F"])


def many(n=2000):
    rnd = random.Random(1)
    out = []
    for _ in range(n):
        a, b, f = (slope(*one(rnd, K[x])) for x in "BBF")
        out.append((a / b, a / f))
    return out


def _test():
    _numbers()
    assert B == ([0, 5, 8, 11, 16, 18, 21, 25], 25) and C == ([0, 3, 8, 12, 16, 19, 23, 25], 26)
    assert OIL == ([0, 2, 2, 5, 6, 8, 13, 14], 25)                           # the table of the lab
    assert [round(slope(*x), 4) for x in (B, C, OIL)] == [0.0213, 0.0212, 0.0071]
    pairs = many()
    same, oil = sorted(a for a, _ in pairs), sorted(b for _, b in pairs)
    assert round(same[1949], 1) == 1.6 and round(1 / same[50], 1) in (1.6, 1.7)  # two bare wools, 95 of 100 sets
    assert sum(b > 1.7 for b in oil) == len(oil) and round(oil[1000]) == 5


_test()
STYLE = ((B, "accent", False, "B"), (C, "accent", True, "C"), (OIL, "#8A6A00", False, "F"))


@figure("p2-12-lab-water-climbs", size=(FULL, 2.7), kind="graph",
        alt="Two graphs of simulated readings. Left: the height of the water in millimetres against the time from 0 to 120 "
            "minutes. The two bare wools B and C climb fast at first and reach 25 millimetres. The wool with oil, F, climbs "
            "slowly and is at 14 millimetres after 120 minutes. A dashed line marks the end height of 25 millimetres. Right: "
            "the logarithm of the part that is left against the time. The points of B and C lie near one steep line, and "
            "those of F near a flat one.")
def climbs(c):
    f = ph.Frame(c, (0, 125), (0, 30), box=(0, 0, 5.4, 4.6))
    g = ph.Frame(c, (0, 125), (-2.0, 0), box=(7.6, 0, 13.0, 4.6))
    for fr, x0, ticks, low in ((f, 0, (0, 10, 20, 30), 0), (g, 7.6, (-2, -1.5, -1, -0.5, 0), -2)):
        c.arrow((x0, 0), (x0, 5.0), width=0.9)
        c.arrow((x0, 0), (x0 + 5.8, 0), width=0.9)
        for v in ticks:
            y = fr(0, v)[1]
            c.segment((x0 - 0.08, y), (x0, y), width=0.8)
            c.text((x0 - 0.18, y), (f"{v}" if fr is f else f"{v:.1f}").replace("-", "\u2212"), pos="left", gap=0, size="footnotesize")
        for t in (0, 30, 60, 90, 120):
            x = fr(t, low)[0]
            c.segment((x, 0), (x, -0.08), width=0.8)
            c.text((x, -0.3), str(t), size="footnotesize")
        c.text((x0 + 2.7, -0.8), "time in min")
    c.text((0, 5.3), "$h$ in mm", pos="right", gap=0)
    c.text((7.6, 5.3), "$\\ln(1 - h/h_\\mathrm{e})$", pos="right", gap=0)
    c.segment(f(0, END), f(125, END), color="muted", width=0.9, dash="dashed")
    c.text((0.15, f(0, END)[1] + 0.25), "the end height, $h_\\mathrm{e}$", pos="right", gap=0, color="muted")
    for (h, end), colour, hollow, name in STYLE:
        k = slope(h, end)
        if name != "C":
            c.path([f(t, end * (1 - math.exp(-k * t))) for t in range(0, 124, 2)], color=colour, width=1.1)
            t1 = min(123, 1.75 / k)
            c.path([g(0, 0), g(t1, -k * t1)], color=colour, width=1.1)
        for t, x in zip(TIMES, h):
            c.circle(tuple(f(t, x)), 0.09, n=24, width=1.0, color=colour, fill="white" if hollow else colour)
            if x < 0.8 * end:
                c.circle(tuple(g(t, math.log(1 - x / end))), 0.09, n=24, width=1.0, color=colour, fill="white" if hollow else colour)
    c.text(f(62, 16.2), "B, C: bare", pos="right", gap=0, color="accent")
    c.text(f(72, 6.8), "F: with oil", pos="right", gap=0, color="#8A6A00")
    c.text(g(48, -1.45), "B, C: bare", pos="left", gap=0, color="accent")
    c.text(g(78, -0.4), "F: with oil", pos="right", gap=0, color="#8A6A00")
