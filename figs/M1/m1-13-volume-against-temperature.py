"""M1, Chapter 13, fig:hrd-volume-against-temperature. The volume of rubber with and without crystals, after the slopes and changes of Bekkedahl."""

from _m1_13 import COLD, CRYSTAL, HOT, LOOSE, graph, lines, minus, page, words

from chb.figlib import FULL, figure


def soft(t):
    """The volume without crystals, with 1 at 0 degrees Celsius: a slope of 0.00067 above the transition and of 0.00020 below it."""
    return 1 + 0.00067 * t if t > -72 else 1 - 0.00067 * 72 + 0.00020 * (t + 72)


def firm(t):
    """The volume with crystals, 2.65 percent less at 0 degrees, with the slopes 0.00053 and 0.00020. It melts between 6 and 16 degrees."""
    low = 0.9735 + 0.00053 * t if t > -72 else 0.9735 - 0.00053 * 72 + 0.00020 * (t + 72)
    if t <= 6:
        return low
    if t >= 16:
        return soft(t)
    u = (t - 6) / 10
    a, b = 0.9735 + 0.00053 * 6, soft(16)
    return a + (b - a) * (3 * u * u - 2 * u ** 3)


assert round(100 * (soft(0) - firm(0)), 2) == 2.65


@figure("m1-13-volume-against-temperature", size=(FULL, 2.9), kind="graph",
        alt="Volume of rubber against the temperature from minus 120 to 40 degrees Celsius. The upper line has a kink at minus 72 degrees and is flatter below it. The lower line runs beneath it and "
            "jumps up to the upper line between 6 and 16 degrees.")
def volume(c):
    page(c, FULL, 2.9)
    f = graph(c, (-120, 40), (0.91, 1.03), (1.3, 1.3, 13.2, 6.5), [-120, -80, -40, 0, 40], [0.92, 0.96, 1.0], "temperature, °C", "volume, with 1 at 0 °C without crystals",
              xl=[minus(t) for t in (-120, -80, -40, 0, 40)], yl=["0.92", "0.96", "1.00"], down=0.95)
    f.curve(soft, -120, 40, color=LOOSE, width=2.0, n=400)
    f.curve(firm, -120, 16, color=CRYSTAL, width=2.0, n=400)
    c.circle(f(-72, soft(-72)), 0.16, fill=None, color=COLD, width=1.4)
    x, y = f(-72, soft(-72))
    lines(c, x - 0.6, y + 1.15, ["kink at −72 °C:", "glass transition"], COLD)
    x, y = f(11, 0.985)
    lines(c, x + 1.55, y - 0.35, ["jump:", "crystals melt", "6 to 16 °C"], HOT)
    x, y = f(-25, soft(-25))
    words(c, x - 0.1, y + 0.55, "no crystals", LOOSE, "left")
    x, y = f(-25, firm(-25))
    words(c, x + 0.1, y - 0.6, "with crystals", CRYSTAL)
