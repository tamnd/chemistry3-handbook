"""P3, Chapter 6, fig:gib-tangent-legendre. Two tangents of the curve U(S) of argon and their feet on the axis."""

from _p3_06 import FREE, GREY, HEAT, argon, argon_u, dot, page, ph, say

from chb.figlib import FULL, figure

H = 3.2
assert [round(argon(t)[2]) for t in (300, 500)] == [-369, -3800]


@figure("p3-06-tangent-legendre", size=(FULL, H), kind="graph",
        alt="The curve of the energy of argon against the entropy, with two tangents. The one at 300 kelvin meets the energy axis at minus 0.37 kilojoules, the steeper one at 500 kelvin at minus 3.80 kilojoules. "
            "The two feet are marked with A.")
def two_feet(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 23), (-4.4, 7), box=(2.3, 0.3, 10.4, 7.4))
    f.axes("S", "U", "J/K", "kJ", xticks=(5, 10, 15, 20), yticks=(-4, -2, 2, 4, 6), over=0.25, grid=False, xat=0)
    f.curve(lambda s: argon_u(s) / 1000, 0, argon(515)[1], color="ink")
    for t, k in ((300, "solid"), (500, "solid")):
        u, s, a = argon(t)
        f.curve(lambda x, a=a, t=t: (a + t * x) / 1000, 0, min(22.5, (6900 - a) / t), color=HEAT, dash=k)
        dot(c, f(s, u / 1000), HEAT, 0.11)
        say(c, *f(s, u / 1000), f"${t}$ K", HEAT, "below right", gap=5)
        dot(c, f(0, a / 1000), FREE, 0.12)
        say(c, *f(0, a / 1000), f"$A = {a / 1000:.2f}$", FREE, "left" if t == 300 else "right", gap=14 if t == 300 else 6)
    u, s, a = argon(300)
    c.segment(f(0, u / 1000), f(s, u / 1000), color=GREY, width=0.6, dash="dashed")
    say(c, *f(3.4, u / 1000), "$U$", GREY, "above", gap=2)
    say(c, 10.9, 6.3, "the slope is $T$", HEAT, "right", gap=0)
    say(c, 10.9, 5.6, "the foot is $A$", FREE, "right", gap=0)
