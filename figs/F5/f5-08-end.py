"""F5, Chapter 8, Section 3: the step that takes its slope from the end."""

from _f5_08 import (
    BAD,
    CHOSEN,
    FILL,
    FINE,
    GOOD,
    LOST,
    ONE,
    RAW,
    THREE,
    Axes,
    card,
    marks,
    math,
    np,
    num,
    page,
    say,
)
from chb.figlib import FULL, figure


@figure("f5-08-slope-at-the-end", size=(FULL, 2.3), kind="graph",
        alt="Two plots of a decay from 1. On the left the step takes the slope at its beginning and lands at minus 0.5, below zero. On the right the step takes the slope of the point where it lands, 0.4, and stays above zero. The right curve is at 0.22 there.")
def slope_end(c):
    page(c, FULL, 2.3)
    for k, (land, words, color) in enumerate(((-0.5, "slope from the beginning", BAD), (0.4, "slope from the end", GOOD))):
        x0 = 1.1 + 6.4 * k
        a = Axes(c, (x0, 1.2, x0 + 5.0, 4.6), (0, 2.1), (-0.7, 1.1), [(1.5, "$h$")], marks((-0.5, 0, 0.5, 1), 1), "time", "")
        p = a(0, 0)
        c.segment(p, (x0 + 5.0, p[1]), color=RAW, width=0.8, dash="dashed")
        t = np.linspace(0, 2.1, 60)
        a.line(t, np.exp(-t), color=RAW, width=1.5)
        c.segment(a(0, 1), a(1.5, land), color=color, width=2.0)
        a.dot(0, 1, color)
        a.dot(1.5, land, color)
        at = 0.0 if k == 0 else 1.5
        y = 1.0 if k == 0 else 0.4
        if k:                                              # the slope at the point where the step lands
            c.segment(a(at - 0.5, y + 0.5 * y), a(at + 0.55, y - 0.55 * y), color=color, width=4.2, layer=FILL)
        else:
            c.segment(a(0, 1), a(0.55, 1 - 0.55), color=color, width=4.2, layer=FILL)
        q = a(1.5, land)
        c.text((q[0] + 0.15, q[1] + (0.02 if k == 0 else 0.3)), "\\strut " + num(land, 1), pos="right", gap=0, color=color)
        c.text((x0 + 2.6, 5.2), "\\strut " + words, color=color)


@figure("f5-08-never-negative", size=(FULL, 2.3), kind="graph",
        alt="What one step leaves of 1, against k times h from 0 to 4. The line of the beginning, 1 minus kh, falls below zero at 1 and below minus 1 at 2. The curve of the end, 1 divided by 1 plus kh, stays above zero, a little above the right curve.")
def never_negative(c):
    page(c, FULL, 2.3)
    a = Axes(c, (1.4, 1.2, 8.8, 4.95), (0, 4), (-2, 1.1), marks(range(5)), marks((-2, -1, 0, 1)), "$kh$", "what is left of 1")
    for v in (0, -1):
        p = a(0, v)
        c.segment(p, (8.8, p[1]), color=RAW, width=0.8, dash="dashed")
    t = np.linspace(0, 4, 80)
    a.line(t, 1 - t, color=BAD, width=2.0)
    a.line(t, 1 / (1 + t), color=GOOD, width=2.0)
    a.line(t, np.exp(-t), color=RAW, width=1.4)
    a.dot(1, 0, BAD)
    a.dot(2, -1, BAD)
    p, q = a(4, 0.2), a(4, math.exp(-4))
    say(c, 9.1, p[1] + 0.2, r"end: $1/(1 + kh)$", color=GOOD, size=FINE)
    say(c, 9.1, q[1] - 0.12, r"right: $\mathrm{e}^{-kh}$", color=RAW, size=FINE)
    p = a(2.7, -1.7)
    say(c, p[0] + 0.25, p[1] + 0.1, r"beginning: $1 - kh$", color=BAD, size=FINE)
    p = a(2, -1)
    say(c, p[0] + 0.2, p[1] + 0.22, "from here on the jumps grow", size=FINE)


@figure("f5-08-equation-in-each-step", size=(FULL, 1.95), kind="drawing",
        alt="Three cards from left to right. The guess 1 is wrong by minus 1, and the better guess is 0.6667. This is wrong by minus 0.1111, and the better guess is 0.6190. This is wrong by minus 0.0023, and the better guess is 0.6180. Then the guess settles.")
def equation(c):
    page(c, FULL, 1.95)
    x, k = 1.0, 0
    for k in range(3):
        wrong = 1 - x - x * x
        better = x + wrong / (1 + 2 * x)
        x0 = 0.1 + 4.45 * k
        card(c, x0, 0.75, x0 + 3.7, 4.1, color=CHOSEN)
        for m, (a, b, color) in enumerate((("guess", num(x, 0 if k == 0 else 4), "ink"), ("wrong by", num(wrong, 0 if k == 0 else 4), BAD), ("better", num(better, 4), GOOD))):
            y = 3.5 - 1.05 * m
            say(c, x0 + 0.25, y, a, size=FINE, color=RAW)
            c.text((x0 + 3.45, y), "\\strut " + b, pos="left", gap=0, color=color)
        if k < 2:
            c.arrow((x0 + 3.75, 2.45), (x0 + 4.4, 2.45), width=1.6)
        x = better
    c.text((6.6, 4.6), r"\strut the step asks for the $x$ with $x = 1 - x^2$", size=FINE)
    c.text((6.6, 0.3), "\\strut the next guess is 0.618034 again: done", size=FINE, color=GOOD)


@figure("f5-08-two-methods", size=(FULL, 2.2), kind="graph",
        alt="Ten steps of two methods on the same decay, with kh equal to 2.2. The steps from the beginning jump from plus to minus and reach 6. The steps from the end fall calmly to zero.")
def two_methods(c):
    page(c, FULL, 2.2)
    a = Axes(c, (1.2, 1.2, 9.2, 4.9), (0, 10.4), (-6.2, 6.6), marks(range(0, 11, 2)), marks((-6, -3, 0, 3, 6)), "number of the step", "amount")
    p = a(0, 0)
    c.segment(p, (9.2, p[1]), color=RAW, width=0.8, dash="dashed")
    for f, color in ((-1.2, BAD), (1 / 3.2, GOOD)):
        y = [f**m for m in range(11)]
        c.path([a(m, v) for m, v in enumerate(y)], color=color, width=1.6)
        for m, v in enumerate(y):
            a.dot(m, v, color)
    say(c, 9.5, a(0, 5.6)[1], "beginning", color=BAD)
    say(c, 9.5, a(0, 4.4)[1], r"times $-1.2$ each time", color=BAD, size=FINE)
    say(c, 9.5, a(0, 0.6)[1], "end", color=GOOD)
    say(c, 9.5, a(0, -0.6)[1], "divided by 3.2 each time", color=GOOD, size=FINE)


@figure("f5-08-calm-is-not-exact", size=(FULL, 2.2), kind="graph",
        alt="The error of A in thousandths against time from 0 to 40 seconds. With steps of 1 second it climbs to 6.6 thousandths and falls to 3.4. With steps of 0.1 seconds it stays below 1 and falls to 0.35. Neither curve shakes.")
def calm(c):
    page(c, FULL, 2.2)
    a = Axes(c, (1.4, 1.2, 9.6, 4.9), (0, 40), (0, 8), marks(range(0, 41, 10)), marks((0, 2, 4, 6, 8)), "time in s", "error of A, in thousandths")
    for h, color in ((1.0, LOST), (0.1, CHOSEN)):
        n = round(40 / h)
        ends = np.arange(1, n + 1) * h
        right = THREE.run(ONE, np.concatenate([[0], np.geomspace(1e-6, h * 0.999, 40), ends]))[-n:, 0]
        y, out = ONE, []
        for _ in range(n):
            y = THREE.end(y, h)
            out.append(y[0])
        miss = 1000 * (np.array(out) - right)
        a.line(np.concatenate([[0], ends]), np.concatenate([[0], miss]), color=color, width=2.0)
        p = a(40, miss[-1])
        say(c, p[0] + 0.25, p[1] + 0.2, f"{n} steps of {h:g} s", color=color, size=FINE)
        say(c, p[0] + 0.25, p[1] - 0.25, f"at 40 s: {miss[-1]:.2f}", color=color, size=FINE)


@figure("f5-08-check-implicit", size=(FULL, 2.0), kind="graph",
        alt="For the check. Two runs of one decay with the same step. The points of P are 1, minus 0.4, 0.16, minus 0.064. The points of Q are 1, 0.417, 0.174, 0.072.")
def check_implicit(c):
    page(c, FULL, 2.0)
    a = Axes(c, (3.0, 1.0, 10.0, 4.5), (0, 4.4), (-0.75, 1.1), marks(range(5)), marks((-0.5, 0, 0.5, 1), 1), "number of the step", "amount")
    p = a(0, 0)
    c.segment(p, (10.0, p[1]), color=RAW, width=0.8, dash="dashed")
    for f, name, color, dash in ((-0.4, "P", CHOSEN, "solid"), (1 / 2.4, "Q", LOST, "dashed")):
        y = [f**m for m in range(5)]
        c.path([a(m, v) for m, v in enumerate(y)], color=color, width=1.6, dash=dash)
        for m, v in enumerate(y):
            a.dot(m, v, color)
        q = a(1, f)
        c.text((q[0] + (0.85 if name == "P" else 0.65), q[1] + (-0.12 if name == "P" else 0.25)), "\\strut " + name + ": " + num(f, 3 if name == "Q" else 1), color=color, size=FINE)
