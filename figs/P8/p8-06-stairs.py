"""P8, Chapter 6: molecules on molecules, the balance of each layer, the sum of the layers, the strong floor, and what C does."""

from _p8_gas import bet, nitrogen, window
from _p8_seats import (
    FILL,
    FULL,
    GREY,
    INK,
    PRICE,
    PULL,
    SEAT,
    Plot,
    ball,
    card,
    figure,
    lines,
    math,
    np,
    page,
    tint,
    towers,
    way,
    words,
)

EIGHT = (0, 2, 1, 0, 3, 1, 0, 1)


@figure("p8-06-stairs", size=(FULL, 2.55), aspect="auto", kind="particles",
        alt="Two rows of eight seats, each with eight molecules on it. In the upper row every seat has one molecule. In the lower row three seats are empty, "
            "three have one molecule, one has two and one has three.")
def stairs(c):
    """P8, Chapter 6, fig:bet-stairs."""
    page(c, FULL, 2.55)
    first = towers(c, 0.3, 7.9, 4.35, [1] * 8, 0.27)
    lines(c, 8.4, 5.2, ["\\textbf{One layer and no more}", "8 molecules on 8 seats", "no seat is empty"])
    towers(c, 0.3, 7.9, 1.15, EIGHT, 0.27)
    for (x, _), h in zip(first, EIGHT, strict=True):
        words(c, x, 0.1, str(h))
    lines(c, 8.4, 2.35, ["\\textbf{Molecules on molecules}", "8 molecules on 8 seats", "3 seats are empty"])
    words(c, 8.4, 0.1, "molecules on this seat", pos="right", color=GREY)
    for dx, dy in ((0.9, 5.9), (3.7, 6.05), (6.4, 5.85), (2.9, 2.75), (6.5, 2.7)):
        ball(c, dx, dy, 0.27, sits=False)


@figure("p8-06-balance-of-each-layer", size=(FULL, 2.6), aspect="auto", kind="mechanism",
        alt="A seat with no, one, two and three molecules. Between two neighbours one arrow points right for landing and one points left for leaving. Under the first pair "
            "stands s1 is C x times s0, under the later pairs s2 is x times s1 and s3 is x times s2.")
def balance(c):
    """P8, Chapter 6, fig:bet-balance."""
    page(c, FULL, 2.6)
    xs = (1.0, 4.75, 8.5, 12.25)
    for k, x in enumerate(xs):
        towers(c, x - 0.75, x + 0.75, 2.9, [k], 0.33)
        words(c, x, 1.75, f"share $s_{k}$")
        if k:
            m = x - 1.875
            strong = k == 1
            way(c, (m - 0.85, 4.35), (m + 0.85, 4.35), color=SEAT, width=1.5)
            words(c, m, 4.75, "one lands", color=SEAT)
            way(c, (m + 0.85, 3.7), (m - 0.85, 3.7), color=GREY, width=1.5)
            words(c, m, 3.3, "one leaves", color=GREY)
            card(c, m - 1.05, 0.35, m + 1.05, 1.15, color=PRICE if strong else GREY, fill=tint(PRICE if strong else GREY, 0.88))
            words(c, m, 0.75, f"$s_{k} = " + ("C x" if strong else "x") + f"\\,s_{k - 1}$")
    words(c, xs[0] + 1.875, 5.75, "the solid holds it", color=PRICE)
    words(c, (xs[1] + xs[3]) / 2, 5.75, "a molecule of its own kind holds it, as in the liquid", color=GREY)
    c.segment((xs[0] + 0.8, 5.35), (xs[1] - 0.8, 5.35), color=PRICE, width=1.0)
    c.segment((xs[1] + 0.8, 5.35), (xs[3] - 0.8, 5.35), color=GREY, width=1.0)


@figure("p8-06-sum-of-the-row", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A wall of bars. The lowest bar has the length theta 1, and each bar above it is half as long as the one below. The bars together are as long as theta 1 "
            "divided by one minus x.")
def wall(c):
    """P8, Chapter 6, fig:bet-wall."""
    page(c, FULL, 2.7)
    x, w, one, h = 0.5, 5.2, 0.62, 0.62
    names = ("$\\theta_1$", "$x\\,\\theta_1$", "$x^2\\theta_1$", "$x^3\\theta_1$", "$x^4\\theta_1$")
    texts = ("covered by at least one molecule", "covered by at least two", "covered by at least three", "at least four", "at least five, and so on")
    for k in range(5):
        y = 1.95 + k * (h + 0.1)
        b = w * one * 0.5**k * 1.45
        c.polygon([(x + 1.35, y), (x + 1.35 + b, y), (x + 1.35 + b, y + h), (x + 1.35, y + h)], color=INK, fill=tint(SEAT, 0.25 + 0.14 * k), width=0.9, layer=FILL)
        words(c, x + 1.15, y + h / 2, names[k], pos="left")
        words(c, 6.95, y + h / 2, texts[k], pos="right")
    # all bars in one row
    y, u = 0.55, x + 1.35
    for k in range(9):
        b = w * one * 0.5**k * 1.45
        c.polygon([(u, y), (u + b, y), (u + b, y + h), (u, y + h)], color=INK, fill=tint(SEAT, min(0.9, 0.25 + 0.14 * k)), width=0.9 if k < 6 else 0.3, layer=FILL)
        u += b
    words(c, x + 1.15, y + h / 2, "sum", pos="left")
    words(c, u + 0.15, y + h / 2, "$= \\theta_1/(1-x)$", pos="right")


@figure("p8-06-strong-floor-weak-stairs", size=(FULL, 2.6), aspect="auto", kind="energy-profile",
        alt="Steps of energy. The gas is at zero. The first layer lies at about minus 7.5 kilojoules per mole. The second, the third and the fourth layer all lie "
            "at minus 5.6, the value of the liquid.")
def floor(c):
    """P8, Chapter 6, fig:bet-strong-floor."""
    page(c, FULL, 2.6)
    f = Plot(c, (1.4, 0.75, 13.1, 5.6), (0, 10), (-9, 1.2))
    f.axes(yticks=(0, -2, -4, -6, -8), ylabel="energy of a nitrogen molecule on silica, kJ/mol", bottom=False)
    liquid, first = -1.333 * 4.184, -1.333 * 4.184 - 1.95
    f.level(0, 0, 10, color=GREY, width=0.7)
    f.text(9.9, 0.55, "in the gas", pos="left")
    for k, (a, y) in enumerate(((0.7, first), (3.1, liquid), (5.4, liquid), (7.7, liquid))):
        f.c.segment(f.at(a, y), f.at(a + 1.7, y), color=PRICE if k == 0 else INK, width=3.2)
        f.text(a + 0.85, y - 0.75, ("first layer", "second", "third", "fourth")[k], color=PRICE if k == 0 else INK)
        way(c, f.at(a + 0.85, -0.12), f.at(a + 0.85, y + 0.2), color=PULL, width=1.3)
        f.text(a + 1.0, y / 2 + 0.2, ("7.5", "5.6", "5.6", "5.6")[k], pos="right", color=PULL)
    f.text(6.55, -8.4, "all later layers: the value of the liquid")


@figure("p8-06-what-c-does", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Five curves of uptake in full layers against relative pressure for C equal to 1, 5, 20, 100 and 500. With 1 there is no knee. With 500 the curve jumps to one layer "
            "at once and stays flat before it rises. All rise steeply near relative pressure 1. A dot on each curve marks where one layer is held.")
def what_c(c):
    """P8, Chapter 6, fig:bet-what-c."""
    page(c, FULL, 3.1)
    f = Plot(c, (1.1, 1.1, 9.6, 7.0), (0, 0.8), (0, 3))
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8), yticks=(0, 1, 2, 3), xlabel="relative pressure $x$", ylabel="uptake in full layers, $n/n_\\mathrm{m}$")
    f.level(1, 0, 0.8, color=GREY, width=0.7)
    x = np.linspace(0, 0.8, 900)
    looks = ((1, "#94A3B8", "solid"), (5, "#64748B", "dashed"), (20, SEAT, "solid"), (100, PRICE, "dashed"), (500, INK, "solid"))
    for cc, col, dash in looks:
        y = bet(x, 1, cc)
        keep = y <= 3
        f.points(x[keep], y[keep], color=col, width=1.7, dash=dash)
        k = 1 / (1 + math.sqrt(cc))
        c.point(f.at(k, 1), color=col, r=2.2)
    words(c, 10.0, 6.75, "$n = n_\\mathrm{m}$ at the $x$ of", pos="right")
    for k, (cc, col, dash) in enumerate(looks[::-1]):
        y = 6.15 - 0.62 * k
        c.segment((10.0, y), (10.7, y), color=col, width=1.9, dash=dash)
        words(c, 10.85, y, f"$C = {cc}$", pos="right")
        words(c, 13.3, y, f"{1 / (1 + math.sqrt(cc)):.2f}", pos="left")
    lines(c, 10.0, 2.55, ["the dots: the amount", "of one full layer"], color=GREY)


@figure("p8-06-equation-and-silica", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Measured points of nitrogen on silica and the curve of the BET equation. Up to a relative pressure of 0.35 the curve goes through the points. After that it rises "
            "above them, and at 0.8 it is almost twice as high.")
def silica(c):
    """P8, Chapter 6, fig:bet-equation-and-silica."""
    page(c, FULL, 2.9)
    x, n = nitrogen("silica")
    w = window(x, n, 0.05, 0.30)
    f = Plot(c, (1.1, 1.1, 9.4, 6.5), (0, 0.9), (0, 12))
    f.room(0.05, 0.30, color=SEAT, k=0.88)
    f.axes(xticks=(0, 0.2, 0.4, 0.6, 0.8), yticks=(0, 3, 6, 9, 12), xlabel="relative pressure $x$", ylabel="uptake $n$, mmol/g")
    u = np.linspace(0, 0.9, 900)
    v = bet(u, w["layer"], w["c"])
    f.points(u[v <= 12], v[v <= 12], color=PRICE, width=1.6)
    keep = x <= 0.9
    f.dots(x[keep], n[keep], r=1.7)
    f.text(0.62, 10.2, "the equation", color=PRICE, pos="left")
    f.text(0.885, 4.5, "measured", pos="left")
    lines(c, 9.8, 5.9, ["pale stripe: the points", "that made the curve", "", "$n_\\mathrm{m} = 2.22$ mmol/g", "$C = 21$"])

