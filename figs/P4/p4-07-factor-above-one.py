"""P4, Chapter 7, fig:hit-above-one. A ball that misses, and an ion that pulls a polar molecule from far away."""

from _p4_07 import FULL, INK, ONE, OTHER, SHAPE, WARM, ball, label, math, np, page, tint

from chb.figlib import figure

H = 2.75
SMALLEST, CAUGHT = 0.60, 4.9
assert round(CAUGHT / SMALLEST) == 8
def way(x0, y0, b, n=400, pull=1.15):
    """A model way in the plane: a pull with 1/r^3 toward (x0, y0), from the left, at the height b, until the touch."""
    p, v, out = np.array([-3.0, b]), np.array([1.0, 0.0]), []
    for _ in range(n * 40):
        r = math.hypot(*p)
        v = v - pull * p / r ** 4 * 0.004
        p = p + v * 0.004
        out.append((x0 + p[0], y0 + p[1]))
        if r < 0.86:
            break
    return [*out[::25], out[-1]]


@figure("p4-07-factor-above-one", size=(FULL, H), kind="drawing",
        alt="On the left a molecule flies past a ball on a straight way and misses it. On the right a molecule with a minus and a plus side flies past an "
            "ion at the same distance. It turns its minus side to the ion, its way bends, and it is caught. Two discs show the areas: 0.60 and 4.9 square "
            "nanometres.")
def factor_above_one(c):
    page(c, FULL, H)
    y, b, r1, r2 = 3.0, 1.35, 0.5, 0.34
    label(c, 3.2, 6.5, "balls", INK, "center", size="")
    label(c, 10.1, 6.5, "an ion and a polar molecule", INK, "center", size="")
    c.segment((6.65, 0.6), (6.65, 6.4), color="muted", width=0.5)
    for x, k in ((3.4, 0), (10.2, 1)):
        rad = r1 + r2
        big = rad * math.sqrt(CAUGHT / SMALLEST)
        if k:
            c.circle((x, y), big, n=80, color=SHAPE, width=1.0, dash="dashed", fill=tint(SHAPE, 0.92))
        c.circle((x, y), rad, n=60, color=OTHER, width=0.8, dash="dashed", fill=tint(OTHER, 0.85))
        ball(c, x, y, r1, WARM if k else OTHER, 0.55)
        if k:
            label(c, x, y, "+", WARM, "center", size="Large")
    c.segment((0.4, y + b), (3.4, y + b), color=ONE, width=1.2)
    c.arrow((3.4, y + b), (6.2, y + b), color=ONE, width=1.2)
    ball(c, 1.1, y + b, r2, ONE, 0.55)
    path = way(10.2, y, b)
    c.path(path, color=ONE, width=1.3)
    for i in (0.13, 1.0):
        px, py = path[min(int(i * len(path)), len(path) - 1)]
        d = np.array([10.2 - px, y - py]) / math.hypot(10.2 - px, y - py)
        ball(c, px, py, r2, ONE, 0.75)
        label(c, px + 0.17 * d[0], py + 0.17 * d[1], r"$-$", ONE, "center")
        label(c, px - 0.17 * d[0], py - 0.17 * d[1], r"$+$", WARM, "center")
    label(c, 3.4, 1.55, r"0.60 nm$^2$", OTHER, "center")
    label(c, 3.4, 0.3, "missed", INK, "center")
    label(c, 10.2, 1.4, r"4.9 nm$^2$", SHAPE, "center")
    label(c, 10.2, 0.3, "caught", INK, "center")
