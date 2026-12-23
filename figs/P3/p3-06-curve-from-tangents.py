"""P3, Chapter 6, fig:gib-curve-from-tangents. Nine lines with the slope T and the foot A, and no curve."""

from _p3_06 import FREE, HEAT, argon, argon_u, dot, page, ph, say

from chb.figlib import WIDE, figure

H = 2.9
TS = range(100, 501, 50)
FEET = {t: argon(t)[2] for t in TS}
assert len(FEET) == 9
# at each entropy the highest of all such lines is the curve
assert all(abs(max(argon(t)[2] + t * s for t in range(100, 501)) - argon_u(s)) < 0.5 for s in (1, 6, 11, 16, 19))


@figure("p3-06-curve-from-tangents", size=(WIDE, H), kind="graph",
        alt="Nine straight lines that start on the energy axis, the steeper ones lower down. Above them stays an empty region, and its lower edge looks like a curve that bends upward. No curve is drawn.")
def wrapped(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 21.5), (-4.4, 7), box=(1.2, 0.3, 9.6, 6.7))
    f.axes("S", "U", "J/K", "kJ", xticks=(5, 10, 15, 20), yticks=(-4, -2, 2, 4, 6), over=0.25, grid=False, xat=0)
    for t, a in FEET.items():
        f.curve(lambda s, a=a, t=t: (a + t * s) / 1000, 0, min(21.3, (6900 - a) / t), color=HEAT, width=0.8)
        dot(c, f(0, a / 1000), FREE, 0.075)
    say(c, *f(6.5, 5.4), "no line comes here", "mutedtext")
