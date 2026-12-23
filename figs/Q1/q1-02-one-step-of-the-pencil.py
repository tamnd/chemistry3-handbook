"""Q1, Chapter 2, fig:box-one-step-of-the-pencil. Two heights and one bend give the next height. The bend is drawn larger than in the table."""

from _q1_02 import INK, KINETIC, MOST, PLUS, WALL, math, np, page, text

from chb.figlib import figure

H = 2.7
S, X, Y0 = 3.0, (2.2, 5.2, 8.2), 0.95


def y(x):
    return Y0 + 4.6 * math.cos((x - 1.2) / 6.6)


@figure("q1-02-one-step-of-the-pencil", size=(MOST, H), kind="drawing",
        alt="A curve that bends down over an axis with three places, each one step s apart. A dashed straight line goes through the first two dots and on. At the third place an arrow goes down from the dashed line to the "
            "curve: the bend times s squared.")
def step(c):
    page(c, MOST, H)
    c.path([(x, y(x)) for x in np.linspace(1.4, 9.0, 80)], color=PLUS, width=1.8)
    c.arrow((0.9, Y0), (10.0, Y0), color=INK, width=0.6)
    text(c, 10.0, Y0, "$x$", INK, "right", gap=3)
    a, b, z = (y(x) for x in X)
    straight = b + (b - a)
    c.path([(X[0], a), (X[2] + 0.75, straight + 0.25 * (b - a))], color=INK, width=0.9, dash="dashed")
    for x, h in zip(X, (a, b, z)):
        c.segment((x, Y0), (x, h), color=WALL, width=0.6, dash="dotted")
        c.point((x, h), color=INK, r=2.8, hollow=x == X[2])
    c.arrow((X[2], straight), (X[2], z + 0.1), color=KINETIC, width=1.6)
    text(c, X[2], (straight + z) / 2, r"bend $\times\, s^2$", KINETIC, "right", gap=5)
    for x, t in zip(X, (r"\strut one before", r"\strut now", r"\strut the next one")):
        text(c, x, Y0, t, INK, "below", gap=4)
    for l, r in zip(X, X[1:]):
        c.arrow((l + 1.2, Y0 + 0.35), (l + 0.08, Y0 + 0.35), color=WALL, width=0.7)
        c.arrow((l + 1.8, Y0 + 0.35), (r - 0.08, Y0 + 0.35), color=WALL, width=0.7)
        text(c, l + 1.5, Y0 + 0.35, "$s$", INK)
    text(c, X[2] + 0.4, straight - 0.13 * (a - b), "straight on", INK, "above", gap=5)
    assert S == X[1] - X[0] == round(X[2] - X[1], 9)
