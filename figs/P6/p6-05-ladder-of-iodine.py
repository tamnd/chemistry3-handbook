"""P6, Chapter 5, fig:stp-iodine. A thousand molecules on the ladders of iodine, chlorine and nitrogen at 25 degrees Celsius."""

from _p6_05 import ENERGY, FULL, GREY, MARK, ROOM, SMALL, TEX, THETA_V, WAY, exp, page, words

from chb.figlib import figure

SEEN = {"I2": (643, 230, 82, 29, 10, 4, 1, 0), "Cl2": (931, 64, 4, 0), "N2": (1000, 0)}


@figure("p6-05-ladder-of-iodine", size=(FULL, 3.4), kind="energy-profile",
        alt="Three ladders with one scale. Iodine has close rungs, with 643, 230, 82, 29, 10, 4 and 1 of a thousand molecules. "
            "Chlorine has 931, 64 and 4. The first rung of nitrogen is far up, and all 1000 are on the lowest one.")
def f(c):
    page(c, FULL, 3.4)
    y0, k = 0.95, 6.0 / 3400
    for x, g in ((1.1, "I2"), (5.5, "Cl2"), (9.9, "N2")):
        words(c, x + 1.35, 8.1, TEX[g])
        words(c, x + 1.35, 0.4, r"$\theta_\mathrm{v}$ = " + f"{THETA_V[g]:.0f} K", size=SMALL, color=ENERGY)
        a = exp(-THETA_V[g] / ROOM)
        v = 0
        while v * THETA_V[g] < 3400:
            y = y0 + k * v * THETA_V[g]
            n = 1000 * (1 - a) * a**v
            if v < len(SEEN[g]):
                assert round(n) == SEEN[g][v]
            c.segment((x, y), (x + 2.7, y), width=1.0 if n >= 0.5 else 0.7, color="ink" if n >= 0.5 else GREY)
            for i in range(round(n / 10)):
                c.circle((x + 0.1 + 0.104 * (i % 25), y + 0.075 + 0.1 * (i // 25)), 0.034, color=WAY, fill=WAY, width=0.3, layer=MARK)
            words(c, x + 2.82, y + 0.03, str(round(n)), pos="right", size=SMALL, color="ink" if n >= 0.5 else GREY)
            v += 1
    c.segment((0.6, y0), (0.6, y0 + k * ROOM), color=GREY, width=0.8, arrow="<->")
    words(c, 0.48, y0 + k * ROOM / 2, "$kT$", pos="left", size=SMALL, color=GREY)
