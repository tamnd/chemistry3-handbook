"""F2, Chapter 6, fig:bat-open-to-the-air. The same apparatus open at the top and with a stopper, and the pressure in both against the time.

The curve for the closed flask is the vapour pressure of water plus the pressure of the warmed air, from the Antoine
equation of water (1 to 100 °C: 8.07131, 1730.63, 233.426, in mmHg), while the liquid gets warmer by 10 K a minute."""

from _f2_06 import COLD, HOT, condenser, cross, frame, good, hung

from chb.figlib import FULL, figure

COLOURS = "real"


def vapour(t):
    """Vapour pressure of water in bar at t °C."""
    return 10 ** (8.07131 - 1730.63 / (t + 233.426)) * 1.333224e-3


def closed(t):
    """Pressure in the closed flask in bar: closed at 20 °C and 1.013 bar."""
    return (1.013 - vapour(20)) * (t + 273.15) / 293.15 + vapour(t)


assert abs(vapour(100) - 1.013) < 0.01 and round(closed(100), 1) == 2.3


@figure("f2-06-open-to-the-air", size=(FULL, 3.3), panels=3, kind="drawing",
        alt="Two flasks with condensers and a graph. The first condenser is open at the top. The second has a stopper. In the graph the pressure in the open one stays at 1 bar while the liquid is "
            "heated, and in the closed one it climbs to more than 2 bar when the water is at 100 °C.")
def opened(a, b, g):
    for c, cap in ((a, "open"), (b, "closed")):
        c.view(-7, 7, -0.6, 28.6)
        c.caption = cap
        p = hung(c, (0, 0), 250, 100, neck=3.0, vapour=HOT)
        k = condenser(c, (0, float(p.port("mouth")[1])), length=13.0, height=0.27, side=1)
        x, y = k["top"]
        if c is b:
            c.path([(x - 0.95, y + 1.0), (x + 0.95, y + 1.0), (x + 0.5, y - 0.9), (x - 0.5, y - 0.9)], closed=True, fill="#8A5A3C", width=0.8)
            for u, v in ((0, 1), (-0.8, 0.6), (0.8, 0.6), (-0.95, -0.3), (0.95, -0.3)):
                c.path([(2.0 * u, 4.6 + 2.0 * v), (3.0 * u, 4.6 + 3.0 * v)] if v < 0.9 else [(0, 6.2), (0, 8.2)], arrow="->", width=1.4, color=HOT)
        else:
            c.path([(x, y + 0.2), (x, y + 2.0)], arrow="->", width=1.2, color=COLD)
            c.path([(x + 1.6, y + 2.0), (x + 1.6, y + 0.2)], arrow="->", width=1.2, color=COLD)
    good(a, (-5.4, 26.4), 0.9)
    cross(b, (-5.4, 26.4), 0.9)
    q = frame(g, (20, 100), (0, 2.6), (20, 60, 100), (0, 1, 2), "", "bar", size=(14.0, 29.2), at=(2.4, 9.6), k=1.9)
    g.path([q(t, 1.013) for t in (20, 100)], color=COLD, width=1.8)
    g.path([q(t, closed(t)) for t in range(20, 101, 2)], color=HOT, width=1.8, smooth=True)
    g.text(q(96, 0.86), "open", pos="left", gap=0, size="small", color=COLD)
    g.text(q(80, 1.98), "closed", pos="left", gap=0, size="small", color=HOT)
    g.text((8.0, 7.2), "liquid, °C", gap=0, size="small")
    g.caption = "the pressure"
