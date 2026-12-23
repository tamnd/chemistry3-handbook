"""P3, Chapter 4, fig:one-carnot-square. The best round in the plane of p and V, and in the plane of T and S."""

import math

from _p3_04 import COLD, GREY, HEAT, R, ROUND, S_ROUND, TC, TH, V1, V2, V3, V4, WORK, adiabat, area, bar_of, page, ph, say

from chb.figlib import FULL, figure

H = 2.9


def path(n=60):
    """The four strokes as lists of (volume in L, temperature in K)."""
    go = lambda a, b: [a * (b / a) ** (k / n) for k in range(n + 1)]
    return ([(v, TH) for v in go(V1, V2)], [(v, adiabat(TH, V2, v)) for v in go(V2, V3)], [(v, TC) for v in go(V3, V4)],
            [(v, adiabat(TC, V4, v)) for v in go(V4, V1)])


PARTS = path()
RING = [p for part in PARTS for p in part]
AREA = sum((bar_of(ta, va) + bar_of(tb, vb)) / 2 * (vb - va) * 100 for (va, ta), (vb, tb) in zip(RING, RING[1:] + RING[:1], strict=True))
assert abs(AREA - ROUND) < 3 and abs((TH - TC) * S_ROUND - ROUND) < 1e-9 and abs(S_ROUND - R * math.log(2)) < 1e-9


@figure("p3-04-carnot-square", size=(FULL, H), kind="graph",
        alt="(a) Pressure against volume: a narrow bent loop of four curves from 10 litres and 4.2 bar over 20 and 72 litres to 36 litres and back. (b) Temperature "
            "against entropy: a rectangle between 300 and 500 kelvin, 5.76 joules per kelvin wide.")
def square(c):
    page(c, FULL, H)
    a = ph.Frame(c, (0, 78), (0, 4.6), box=(0.9, 0.85, 6.1, 6.2))
    a.axes("V", "p", "L", "bar", xticks=(0, 20, 40, 60), yticks=(0, 1, 2, 3, 4), over=0.2, grid=False)
    area(c, a, [(v, bar_of(t, v)) for v, t in RING], WORK, 0.78)
    for part, col in zip(PARTS, (HEAT, GREY, COLD, GREY), strict=True):
        c.path([a(v, bar_of(t, v)) for v, t in part], color=col, width=1.8)
    for k, (v, t, pos) in enumerate(((V1, TH, "right"), (V2, TH, 40), (V3, TC, "above"), (V4, TC, "below")), 1):
        c.circle(a(v, bar_of(t, v)), 0.08, color=None, fill="ink")
        c.label(a(v, bar_of(t, v)), f"V_{k}", pos=pos)
    say(c, *a(31, 2.7), "500 K", HEAT)
    c.segment(a(26.5, 2.62), a(15.5, bar_of(TH, 15.5) + 0.05), color=HEAT, width=0.5)
    say(c, *a(56, 0.18), "300 K", COLD, "center")
    say(c, *a(51, 1.5), "1153 J", WORK)
    c.segment(a(45, 1.4), a(27, 1.05), color=WORK, width=0.5)
    say(c, 0, 6.95, "(a)", pos="right", gap=0)
    b = ph.Frame(c, (0, 8), (0, 600), box=(8.2, 0.85, 12.6, 6.2))
    b.axes("S", "T", "J/K", "K", xticks=(1, 1 + S_ROUND), xticklabels=("S_1", "S_1 + 5.76"), yticks=(0, 100, 200, 300, 400, 500), over=0.2, grid=False)
    s0, s1 = 1, 1 + S_ROUND
    area(c, b, [(s0, TC), (s1, TC), (s1, TH), (s0, TH)], WORK, 0.78)
    for p, q, col in (((s0, TH), (s1, TH), HEAT), ((s1, TH), (s1, TC), GREY), ((s1, TC), (s0, TC), COLD), ((s0, TC), (s0, TH), GREY)):
        c.arrow(b(*p), b(*q), color=col, width=1.8)
    say(c, *b((s0 + s1) / 2, 400), "1153 J", WORK)
    say(c, *b((s0 + s1) / 2, 535), "hot bath", HEAT)
    say(c, *b((s0 + s1) / 2, 265), "cold bath", COLD)
    say(c, 7.3, 6.95, "(b)", pos="right", gap=0)
