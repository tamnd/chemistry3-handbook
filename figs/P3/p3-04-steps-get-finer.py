"""P3, Chapter 4, fig:one-steps-get-finer. The work out and the work in, for more and more steps."""

from _p3_04 import HEAT, RT, SLOW, STOCK, WORK, area, page, ph, say, steps, tint

from chb.figlib import FULL, figure

H = 2.9
N = 4
P = [2 - k / N for k in range(N + 1)]
V = [RT / 100 / p for p in P]
OUT, BACK_ = steps(N)
assert round(BACK_ - OUT) == 310 and [round(x) for x in (OUT, BACK_)] == [1573, 1883]
assert [round(x, 1) for x in steps(1000)] == [1717.7, 1718.9]


@figure("p3-04-steps-get-finer", size=(FULL, H), kind="graph",
        alt="(a) Pressure against volume for one mole at 25 degrees Celsius. Four light rectangles lie under the curve, and a darker rim on top of each goes over it. "
            "(b) Work against the number of steps from 1 to 50. The work out rises from 1239 joules and the work in falls from 2479 joules, both to the line at "
            "1718 joules.")
def finer(c):
    page(c, FULL, H)
    a = ph.Frame(c, (10, 27), (0, 2.2), box=(0.95, 0.85, 5.95, 6.3))
    a.axes("V", "p", "L", "bar", xticks=(12.4, 24.8), yticks=(0, 0.5, 1, 1.5, 2), over=0.2, grid=False)
    for k in range(N):
        v0, v1 = V[k], V[k + 1]
        area(c, a, [(v0, 0), (v1, 0), (v1, P[k + 1]), (v0, P[k + 1])], WORK, 0.82)
        area(c, a, [(v0, P[k + 1]), (v1, P[k + 1]), (v1, P[k]), (v0, P[k])], HEAT, 0.55)
        c.path([a(v0, 0), a(v0, P[k])], color=tint(STOCK, 0.4), width=0.5)
        c.path([a(v0, P[k]), a(v1, P[k])], color=HEAT, width=0.9)
        c.path([a(v0, P[k + 1]), a(v1, P[k + 1])], color=WORK, width=0.9)
    c.path([a(V[-1], 0), a(V[-1], P[-2])], color=tint(STOCK, 0.4), width=0.5)
    a.curve(lambda v: RT / 100 / v, 11.3, 26.8, color="ink")
    say(c, *a(18.6, 0.55), "work out", WORK)
    say(c, *a(17.6, 1.8), "more for the way in", HEAT, "right", gap=0)
    say(c, 0.0, 7.05, "(a)", pos="right", gap=0)
    b = ph.Frame(c, (0, 52), (1100, 2600), box=(8.35, 0.85, 12.75, 6.3))
    b.axes("N", "\\mathrm{work}", "", "J", xticks=(0, 10, 20, 30, 40, 50), yticks=(1240, 1718, 2479), over=0.2, grid=False)
    c.segment(b(0, SLOW), b(52, SLOW), color="ink", width=0.8, dash="dashed")
    for n in (1, 2, 3, 4, 5, 7, 10, 15, 20, 30, 40, 50):
        o, i = steps(n)
        c.circle(b(n, o), 0.075, color=None, fill=WORK)
        c.circle(b(n, i), 0.075, color=HEAT, fill="white", width=1.0)
    say(c, *b(12, 2050), "in", HEAT)
    say(c, *b(12, 1450), "out", WORK)
    say(c, 7.1, 7.05, "(b)", pos="right", gap=0)
