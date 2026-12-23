"""Q1, Chapter 5, fig:hat-pull-to-one-point. Arrows of the pull at two distances: the strength goes with 1/r^2, in one scale."""

from _q1_05 import INK, KINETIC, WALL, WIDE, math, page, proton, text

from chb.figlib import figure

H = 2.9
IN, OUT, LONG = 1.8, 3.1, 1.35


@figure("q1-05-pull-to-one-point", size=(WIDE, H), kind="drawing",
        alt="A nucleus in the middle of two circles. At eight places of each circle an arrow points to the nucleus. The arrows of the inner circle are all equally long, and the arrows of the outer circle are equally long and much "
            "shorter.")
def pull(c):
    page(c, WIDE, H)
    x0, y0 = 3.9, 3.7
    for r, a0 in ((IN, 0), (OUT, 22.5)):
        c.circle((x0, y0), r, n=120, color=WALL, width=0.7, dash="dashed")
        size = LONG * (IN / r) ** 2
        for k in range(8):
            a = math.radians(a0 + 45 * k)
            u = math.cos(a), math.sin(a)
            c.point((x0 + r * u[0], y0 + r * u[1]), color=INK, r=1.8)
            c.arrow((x0 + (r - 0.08) * u[0], y0 + (r - 0.08) * u[1]), (x0 + (r - size) * u[0], y0 + (r - size) * u[1]), color=KINETIC, width=1.7)
    proton(c, x0, y0, r=0.2)
    text(c, 7.2, 5.7, "one circle,", INK, "right", gap=0)
    text(c, 7.2, 5.25, "one strength", INK, "right", gap=0)
    c.segment((7.1, 5.45), (x0 + 0.82 * OUT, y0 + 0.62 * OUT), color=WALL, width=0.5)
    text(c, 7.2, 2.15, "all arrows point", KINETIC, "right", gap=0)
    text(c, 7.2, 1.7, "to the centre", KINETIC, "right", gap=0)
