"""P8, Chapter 8: the wrong idea that soap cuts the molecules of fat, and a drop of fat with a coat of soap."""

from _p8_08 import FILL, FULL, HEAD, OIL, OILEDGE, RIGHT, WATER, WRONG, chain, coat, cross, figure, hook, page, panel, singles, tint
from _p8_ball import BACK, MAIN


def fat(c, p, k=1.0, cuts=()):
    """A molecule of fat: a short back of three carbons and three long chains. cuts names the chains that the wrong idea breaks."""
    x, y = p
    c.path([(x, y + 0.27 * k), (x + 0.05, y), (x, y - 0.27 * k)], color=HEAD, width=2.0, layer=MAIN)
    for j in range(3):
        q = (x, y + 0.27 * k * (1 - j))
        if j in cuts:
            a = chain(q, 0, 0.42 * k, 5, 0.04)
            b = chain((q[0] + 0.72 * k, q[1] + (0.14 if j == 0 else -0.12)), 18 if j == 0 else -16, 0.5 * k, 5, 0.04)
            c.path(a, color=OILEDGE, width=1.5, layer=MAIN)
            c.path(b, color=OILEDGE, width=1.5, layer=MAIN)
            c.segment((x + 0.52 * k, q[1] + 0.13), (x + 0.6 * k, q[1] - 0.13), color=WRONG, width=1.3)
        else:
            c.path(chain(q, 0, 1.05 * k, 10, 0.04), color=OILEDGE, width=1.5, layer=MAIN)


@figure("p8-08-error-fat-destroyed", size=(FULL, 2.9), kind="particles",
        alt="Left, crossed out: a patch of fat in which the long chains of four fat molecules are cut into pieces. Right: a drop of fat with a "
            "coat of soap, heads in the water. Inside are four fat molecules, each whole, with three long chains.")
def destroyed(c):
    page(c, FULL, 2.9)
    panel(c, 0.15, 0.15, 6.6, 7.2, "soap cuts the fat to pieces", WRONG)
    panel(c, 6.85, 0.15, 13.3, 7.2, "soap gives the fat a coat", RIGHT)
    a, b = (3.38, 3.35), (10.08, 3.35)
    for m in (a, b):
        c.circle(m, 2.55, fill=tint(WATER, 0.82), color=None, layer=BACK)
    c.circle(a, 1.65, fill=tint(OIL, 0.45), color=OILEDGE, width=1.1, dash="dashed", layer=FILL)
    coat(c, b, 1.65, 24, length=0.45, r=0.15)
    for n, (dx, dy) in enumerate(((-0.92, 0.42), (0.1, 0.5), (-0.92, -0.42), (0.1, -0.5))):
        fat(c, (a[0] + 1.25 * dx, a[1] + 1.35 * dy), 0.8, ((0, 2), (0, 1), (1, 2), (0, 2))[n])
        fat(c, (b[0] + dx, b[1] + dy), 0.68)
    singles(c, [(1.65, 4.55, 160), (5.05, 2.05, 340)], length=0.5, r=0.13)
    cross(c, 5.95, 0.85, 0.3, width=3)
    hook(c, 12.65, 0.85, 0.33, width=3)
