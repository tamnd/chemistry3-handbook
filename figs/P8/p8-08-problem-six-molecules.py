"""P8, Chapter 8: six molecules for a problem, with their tails upwards."""

from _p8_08 import FULL, GREY, HEAD, TAIL, chain, figure, head, page, sign, sodium, words

LINK = 0.215


def up(c, x, y, n, bend=0):
    """A chain of n carbons from the place (x, y) upwards."""
    pts = chain((x, y), 90, LINK * n, n, 0.075, bend)
    c.path(pts, color=TAIL, width=1.7)
    for p in pts[1:]:
        c.circle(p, 0.05, fill=TAIL, color=TAIL, width=0.3)


@figure("p8-08-problem-six-molecules", size=(FULL, 2.95), kind="structure",
        alt="Six molecules in a row. Sodium dodecanoate: a chain of eleven carbons, a red head with a minus and a sodium ion. Hexadecyl "
            "trimethylammonium chloride: a chain of sixteen, a red head with a plus and a chloride ion. A chain of twelve on a red zigzag of "
            "six oxygen units, with no charge. Cocamidopropyl betaine: a chain of eleven, a head with a plus and a minus. Dodecane: a chain "
            "of twelve and no head. Sodium acetate: one carbon, a red head with a minus and a sodium ion.")
def six(c):
    page(c, FULL, 2.95)
    y = 3.05
    xs = [1.1 + 2.25 * k for k in range(6)]
    for x, n in zip(xs, (11, 16, 12, 11, 12, 1), strict=True):
        up(c, x, y + (0.15 if n != 12 or x > 6 else 0.0), n)
    head(c, (xs[0], y), 0.24, -1)
    sodium(c, (xs[0] + 0.55, y - 0.25), 0.16)
    head(c, (xs[1], y), 0.27, 1)
    c.circle((xs[1] + 0.6, y - 0.25), 0.19, fill="white", color=GREY, width=0.9)
    sign(c, (xs[1] + 0.6, y - 0.25), 0.1, -1, GREY)
    pts = chain((xs[2], y), 270, 1.05, 6, 0.13)
    c.path(pts, color=HEAD, width=2.0)
    for p in pts[1:]:
        c.circle(p, 0.09, fill=HEAD, color=HEAD, width=0.3)
    head(c, (xs[3], y), 0.27, "both")
    head(c, (xs[5], y), 0.24, -1)
    sodium(c, (xs[5] + 0.55, y - 0.25), 0.16)
    for x, say in zip(xs, (["sodium", "dodecanoate"], ["hexadecyl", "trimethyl-", "ammonium", "chloride"], ["12 carbons,", "six oxygen", "units"],
                           ["cocamido-", "propyl", "betaine"], ["dodecane"], ["sodium", "acetate"]), strict=True):
        words(c, x, 1.6 - 0.19 * (len(say) - 1), say, line=0.38)
