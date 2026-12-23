"""Q1, Chapter 7, fig:gue-problem-two-rooms. The old function in the long box, and the first two states of the long box."""

from _q1_07 import GREY, INK, NEAR, PLUS, frame, math, np, page, psi, signs, text, walls

from chb.figlib import figure

H = 3.3
OLD = lambda x: psi(1, x) if x < 1 else 0.0
LONG = [lambda x, j=j: math.sin(j * math.pi * x / 2) for j in (1, 2)]
_x = np.linspace(0, 2, 40001)
OVER = [float(np.trapezoid([OLD(x) * g(x) for x in _x], _x)) for g in LONG]
assert abs(OVER[0] - 8 / (3 * math.pi * math.sqrt(2))) < 1e-6 and abs(OVER[1] - 1 / math.sqrt(2)) < 1e-6


@figure("q1-07-problem-two-rooms", size=(NEAR, H), kind="graph",
        alt="Three strips of the same long box. Top: the old function, one hill in the left half and zero in the right half. Middle: the lowest state, one wide hill over the whole length. Bottom: the second state, a positive "
            "hill in the left half and a negative one in the right half.")
def rooms(c):
    page(c, NEAR, H)
    x0, x1 = 0.6, 8.6
    c.segment((4.6, 0.5), (4.6, 7.9), color=GREY, width=0.8, dash="dashed")
    for name, g, base, top, low in (("the old function", OLD, 5.9, 1.9, 0.0), ("long box, state 1", LONG[0], 3.65, 1.9, 0.0), ("long box, state 2", LONG[1], 1.65, 1.6, -1.15)):
        f = frame(c, (0, 2), (0, 1.5), (x0, base, x1, base + top))
        signs(c, f, g, 0, 2, n=401)
        walls(c, x0, x1, base + low, base + top, floor=False)
        c.segment((x0, base), (x1, base), color=INK, width=0.6)
        text(c, 9.0, base + 0.6, name, INK, "right", gap=0)
