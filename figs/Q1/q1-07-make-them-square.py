"""Q1, Chapter 7, fig:gue-square-steps. Two leaning arrows become a square pair in four steps, and two bells go the same way."""

from _q1_07 import FULL, GAIN, GREY, INK, KINETIC, MINUS, PLUS, bell, frame, math, np, page, text

from chb.figlib import figure

H = 3.4
S = (2 * math.sqrt(0.2 * 1.3) / 1.5) ** 1.5
UP = math.sqrt(1 - S * S)
ONE, TWO = bell(0.2), bell(1.3)
LEFT = lambda r: TWO(r) - S * ONE(r)
NEW = lambda r: LEFT(r) / UP
RS = np.linspace(0, 12, 6001)
NORM = float(np.trapezoid([4 * math.pi * r * r * ONE(r) * NEW(r) for r in RS], RS))
assert abs(NORM) < 1e-6 and round(S, 3) == 0.561


@figure("q1-07-make-them-square", size=(FULL, H), kind="graph",
        alt="Four steps. Above, arrows: the leaning pair, the shadow of the second arrow on the first, the shadow taken away so that a shorter arrow stands upright, and this arrow stretched to the length one. Below, the bells: "
            "a wide and a narrow bell, the shadow as a small wide bell, the narrow bell without it, which is negative outside, and the same a little larger.")
def square(c):
    page(c, FULL, H)
    names = ("1. two arrows", "2. the shadow", "3. take it away", "4. stretch")
    for i, name in enumerate(names):
        x0 = 0.35 + i * 3.3
        o, r = np.array([x0 + 0.35, 4.95]), 2.1
        tip, foot, e = o + r * np.array([S, UP]), o + (r * S, 0), np.array([1.0, 0])
        c.arrow(o, o + r * e, color=PLUS, width=1.6)
        text(c, x0 + 1.45, 8.2, name, INK)
        pale = i >= 2
        c.arrow(o, tip, color=GREY if pale else MINUS, width=0.9 if pale else 1.6, dash="dotted" if pale else "solid")
        if i == 1:
            c.segment(tip, foot, color=GREY, width=0.9, dash="dashed")
            c.segment(o - (0, 0.12), foot - (0, 0.12), color=KINETIC, width=2.4)
        if i == 2:
            c.arrow(tip, o + (0, r * UP), color=KINETIC, width=1.0, dash="dashed")
            c.arrow(o, o + (0, r * UP), color=GAIN, width=1.7)
        if i == 3:
            c.arrow(o, o + (0, r), color=GAIN, width=1.9)
            c.right_angle(o, o + e, o + (0, 1))
        f = frame(c, (0, 4.2), (-0.12, 1.0), (x0 + 0.1, 0.75, x0 + 2.9, 4.0))
        c.segment(f(0, 0), f(4.2, 0), color=INK, width=0.6)
        c.segment(f(0, -0.12), f(0, 1), color=INK, width=0.6)
        rs = np.linspace(0, 4.2, 169)
        c.path([f(r_, ONE(r_)) for r_ in rs], color=PLUS, width=1.4)
        if i < 2:
            c.path([f(r_, TWO(r_)) for r_ in rs], color=MINUS, width=1.5)
        if i == 1:
            c.path([f(r_, S * ONE(r_)) for r_ in rs], color=KINETIC, width=1.5, dash="dashed")
        if i >= 2:
            c.path([f(r_, (LEFT if i == 2 else NEW)(r_)) for r_ in rs], color=GAIN, width=1.7)
        text(c, x0 + 1.5, 0.35, "distance", INK)
