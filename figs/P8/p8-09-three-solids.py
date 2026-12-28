"""P8, Chapter 9: a cone, a flatter cone and a tube, and what many of them make."""

from _p8_09 import BACK, FULL, HEAD, OIL, OILEDGE, bilayer, cone, cut, figure, math, page, panel, polar, tint, words

Q = 0.95


def solid_rod(c, x, y):
    """A rod that goes to the back: its cut end in front and its side with rows of heads behind."""
    dx, dy = 1.75, 1.05
    a = math.degrees(math.atan2(dy, dx)) + 90
    c.path([polar((x, y), a, Q), polar((x + dx, y + dy), a, Q), *[polar((x + dx, y + dy), a - k * 10, Q) for k in range(19)], polar((x, y), a + 180, Q)],
           closed=True, color=HEAD, width=1.0, fill=tint(HEAD, 0.72), layer=BACK)
    for row in range(9):
        b = a - 5 - 20 * row
        for k in range(1, 7):
            p = polar((x, y), b, Q * 0.97)
            c.circle((p[0] + dx * k / 6, p[1] + dy * k / 6), 0.115, fill=HEAD, color="white", width=0.4)
    c.circle((x, y), Q, color=None, fill=tint(OIL, 0.85))
    cut(c, (x, y), 16, length=0.68, r=0.12, core=0.06, bend=16)


@figure("p8-09-three-solids", size=(FULL, 3.0), kind="drawing",
        alt="Three panels. A pointed cone, and below it a ball of molecules cut open. A cone with a cut point, and below it a long rod with its "
            "round end cut. A tube, and below it a piece of a flat sheet of two layers. The packing numbers below are up to a third, "
            "a third to a half, and a half to one.")
def solids(c):
    page(c, FULL, 3.0)
    for k, (t, w, small, wide) in enumerate((("ball", r"$p$ up to $\tfrac13$", 0.0, 1.05), ("rod", r"$p$ from $\tfrac13$ to $\tfrac12$", 0.22, 0.85),
                                            ("sheet", r"$p$ from $\tfrac12$ to $1$", 0.5, 0.58))):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.8, x + 4.25, 7.45, t)
        cone(c, (x + 1.35, 6.2), 0, 1.45, small, wide, r=0.17)
        words(c, x + 2.12, 0.38, w)
    c.circle((2.27, 2.95), 1.5, color=None, fill=tint(OIL, 0.88), layer=BACK)
    cut(c, (2.27, 2.95), 20, length=1.2, r=0.15, core=0.08)
    solid_rod(c, 5.78, 2.4)
    h = 0.74
    x0, x1, y, dx, dy = 9.35, 12.25, 2.2, 0.85, 1.0
    q = h + 0.12
    c.path([(x0, y + q), (x1, y + q), (x1 + dx, y + q + dy), (x0 + dx, y + q + dy)], closed=True, color=HEAD, width=0.8, fill=tint(HEAD, 0.72), layer=BACK)
    c.path([(x1, y - q), (x1 + dx, y - q + dy), (x1 + dx, y + q + dy), (x1, y + q)], closed=True, color=OILEDGE, width=0.8, fill=tint(OIL, 0.7), layer=BACK)
    for j in range(1, 5):
        for i in range(11):
            c.circle((x0 + 0.13 + (x1 - x0) * i / 11 + dx * j / 4.4, y + q + dy * j / 4.4), 0.115, fill=HEAD, color="white", width=0.4)
    bilayer(c, x0, x1, y, 11, tall=0.68, r=0.12)
