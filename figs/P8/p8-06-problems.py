"""P8, Chapter 6: the graphs of the problems. The points are invented, except those of the carbon."""

from _p8_gas import bet, nitrogen, window
from _p8_seats import (
    FULL,
    GREY,
    INK,
    PRICE,
    PULL,
    PUSH,
    SEAT,
    Plot,
    figure,
    lines,
    np,
    page,
)


@figure("p8-06-problem-three-knees", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Three curves of uptake against relative pressure. Curve 1 jumps to 2 and bends sharply. Curve 3 bends near 3. Curve 2 climbs slowly, bends softly near 4 and is the highest from 0.25 on.")
def three_knees(c):
    """P8, Chapter 6, fig:bet-problem-three."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.0, 1.1, 9.8, 5.8), (0, 0.5), (0, 6))
    f.axes(xticks=(0, 0.1, 0.2, 0.3, 0.4, 0.5), yticks=(0, 1, 2, 3, 4, 5, 6), xlabel="relative pressure $x$", ylabel="uptake $n$, mmol/g")
    for v in range(1, 7):
        f.level(v, color="#E5E7EB", width=0.6, dash="solid")
    for no, m, k, ink, dash, end in ((1, 2, 300, SEAT, "solid", 0.5), (2, 4, 8, PUSH, "dashed", 0.427), (3, 3, 60, PULL, "dotted", 0.488)):
        f.curve(lambda u, m=m, k=k: bet(u, m, k), 0, end, color=ink, width=1.8, dash=dash)
        x, y = {1: (0.38, 2.85), 2: (0.035, 0.42), 3: (0.075, 3.12)}[no]
        f.text(x, y, str(no), color=ink)
    lines(c, 10.3, 4.4, ["nitrogen, 77 K,", "three solids"], color=GREY)


@figure("p8-06-problem-line", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Five points on a straight line, x over n times one minus x against x. The line begins just above zero, at 0.005, and passes 0.089 at x equal to 0.30.")
def line5(c):
    """P8, Chapter 6, fig:bet-problem-line."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.4, 1.1, 9.8, 6.0), (0, 0.32), (0, 0.1))
    f.axes(xticks=(0, 0.1, 0.2, 0.3), yticks=(0, 0.02, 0.04, 0.06, 0.08, 0.1), xlabel="relative pressure $x$", ylabel="$x/[n(1-x)]$, g/mmol")
    for v in np.arange(0.01, 0.101, 0.01):
        f.level(v, color="#E5E7EB", width=0.6, dash="solid")
    for v in np.arange(0.02, 0.33, 0.02):
        f.upright(v, color="#E5E7EB", width=0.6, dash="solid")
    f.curve(lambda u: 0.00476 + 0.281 * u, color=PRICE, width=1.4)
    u = np.array([0.06, 0.12, 0.18, 0.24, 0.30])
    f.dots(u, 0.00476 + 0.281 * u, r=2.3, color=INK)
    lines(c, 10.2, 4.6, ["nitrogen, 77 K", "(invented points)"], color=GREY)


@figure("p8-06-problem-product", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="n times one minus x against x for nine points. It climbs from 4.2 to a top of 5.55 at 0.11 and falls to 4.6 at 0.30. Three bars below mark window P from 0.01 to 0.11, Q from 0.05 to 0.24 and "
            "R from 0.14 to 0.30.")
def product(c):
    """P8, Chapter 6, fig:bet-problem-product."""
    page(c, FULL, 2.7)
    f = Plot(c, (1.1, 1.1, 12.8, 6.0), (0, 0.32), (3.4, 6))
    f.axes(xticks=(0, 0.05, 0.1, 0.15, 0.2, 0.25, 0.3), yticks=(3.5, 4, 4.5, 5, 5.5, 6), xlabel="relative pressure $x$", ylabel="$n(1-x)$, mmol/g")
    for v in (4, 4.5, 5, 5.5, 6):
        f.level(v, color="#E5E7EB", width=0.6, dash="solid")
    x = np.array([0.01, 0.03, 0.05, 0.08, 0.11, 0.14, 0.18, 0.24, 0.30])
    y = np.array([4.20, 4.85, 5.15, 5.42, 5.55, 5.53, 5.40, 5.05, 4.62])
    f.points(x, y, color=GREY, width=0.9)
    f.dots(x, y, r=2.3, color=INK)
    for name, a, b, v, ink in (("P", 0.01, 0.11, 4.16, SEAT), ("Q", 0.05, 0.24, 3.9, PULL), ("R", 0.14, 0.30, 3.64, PUSH)):
        c.segment(f.at(a, v), f.at(b, v), color=ink, width=3.2)
        f.text(b + 0.004, v, name, color=ink, pos="right")


@figure("p8-06-problem-two-labs", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The carbon in the straight form up to 0.12. The line of laboratory L goes through the points up to 0.02 and then runs above the points. The line of laboratory M goes through all points up to 0.093.")
def two_labs(c):
    """P8, Chapter 6, fig:bet-problem-two-labs."""
    page(c, FULL, 2.9)
    x, n = nitrogen("carbon")
    f = Plot(c, (1.6, 1.1, 9.8, 6.5), (0, 0.13), (0, 0.0125))
    f.axes(xticks=(0, 0.02, 0.04, 0.06, 0.08, 0.1, 0.12), yticks=(0, 0.004, 0.008, 0.012), xlabel="relative pressure $x$", ylabel="$x/[n(1-x)]$, g/mmol", fx=lambda v: f"{v:g}")
    for name, a, b, ink, dash, y in (("L", 0.002, 0.02, PUSH, "dashed", 0.0115), ("M", 0.01, 0.0935, SEAT, "solid", 0.0108)):
        w = window(x, n, a, b)
        f.curve(lambda u, w=w: w["cut"] + w["slope"] * u, 0, 0.125, color=ink, width=1.4, dash=dash)
        c.segment(f.at(a, y), f.at(b, y), color=ink, width=3.2)
        f.text(b + 0.002, y, name, color=ink, pos="right")
    k = (x > 0.0015) & (x < 0.125)
    f.dots(x[k][::2], (x / (n * (1 - x)))[k][::2], r=1.8, color=INK)
    lines(c, 10.2, 5.4, ["L: 0.002 to 0.02", "1007 m²/g"], color=PUSH)
    lines(c, 10.2, 3.9, ["M: 0.01 to 0.093", "1111 m²/g"], color=SEAT)
