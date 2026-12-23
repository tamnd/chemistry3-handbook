"""P4, Chapter 8, fig:pas-error-pass-in-a-bottle. A ball that rests at the top, a ball on a pass, a ball in a small valley."""

from _p4_08 import BACK, FULL, INK, PASS, SMALL, WAY, land, math, np, page, text

from chb.figlib import figure

H = 2.35


def hill(x):
    return 1.0 + 2.4 * math.exp(-(x / 1.0) ** 2)


def two(x):
    return 1.0 + 2.55 * math.exp(-((abs(x) - 0.85) / 0.55) ** 2) + 0.9 * math.exp(-(x / 0.45) ** 2)


@figure("p4-08-error-pass-in-a-bottle", size=(FULL, H), kind="drawing",
        alt="Three hills with a ball. Left, crossed out: the ball rests on a small flat shelf at the top. Middle: the ball at the round top, with arrows that show how it rolls off to both sides. Right: two tops "
            "with a small valley between them, and the ball lies in the valley.")
def bottle(c):
    page(c, FULL, H)
    xs = np.linspace(-1.95, 1.95, 120)
    for x0, g, words, k in ((2.15, hill, ("the idea:", "it rests"), BACK), (6.73, hill, ("a pass:", "it rolls off"), PASS), (11.3, two, ("an intermediate:", "it rests a while"), WAY)):
        ys = [min(g(x), 3.15) if x0 < 3 else g(x) for x in xs]
        land(c, [(x0 + x, y) for x, y in zip(xs, ys, strict=True)], 0.55)
        y = (3.15 if x0 < 3 else g(0)) + 0.24
        c.circle((x0, y), 0.24, n=40, color=k, fill=k)
        text(c, x0, 5.6, words[0], k)
        text(c, x0, 5.1, words[1], k)
        if x0 < 3:
            c.segment((x0 - 1.5, 1.0), (x0 + 1.5, 4.5), color=BACK, width=1.6)
            c.segment((x0 - 1.5, 4.5), (x0 + 1.5, 1.0), color=BACK, width=1.6)
        elif g is hill:
            for s in (-1, 1):
                c.arrow((x0 + s * 0.45, y - 0.05), (x0 + s * 1.15, y - 1.25), color=k, width=1.4)
    text(c, 6.73, 0.2, "energy upwards, the way from left to right", INK, size=SMALL)
