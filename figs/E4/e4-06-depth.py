"""E4, Chapter 6: from a pressure to a depth, and how much of it we may believe. Tables from data/E4/mineral-energies."""

from _e4_gba import (
    BACK,
    FILL,
    FULL,
    GARNET,
    GREY,
    INK,
    KY,
    MARK,
    MELT,
    WATER,
    Fields,
    Plot,
    bold,
    depth,
    figure,
    gauge,
    lines,
    page,
    rect,
    ring,
    tint,
    words,
)


@figure("e4-06-kilometres-and-gigapascal", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Pressure against depth from 0 to 60 km for two densities. At 2.7 g/cm³ the line reaches 1.59 GPa at 60 km, at 3.3 g/cm³ it reaches 1.94 GPa. A ring marks 0.90 GPa on a middle line for 2.9 g/cm³ at 31 km.")
def kilometres_and_gigapascal(c):
    """E4, Chapter 6, fig:gba-kilometres-and-gigapascal."""
    page(c, FULL, 2.7)
    p = Plot(c, (1.5, 1.25, 9.4, 6.1), (0, 60), (0, 2))
    p.field([(0, 0), (60, 60 / depth(1, 3.3)), (60, 60 / depth(1, 2.7))], tint(GARNET, 0.85))
    p.axes((0, 10, 20, 30, 40, 50, 60), (0, 0.5, 1.0, 1.5, 2.0), "depth, km", "pressure, GPa")
    for rho, color in ((2.7, WATER), (2.9, INK), (3.3, GARNET)):
        p.line((0, 0), (60, 60 / depth(1, rho)), color=color, width=1.7)
        words(c, 9.6, p.at(60, 60 / depth(1, rho))[1] + {2.7: -0.14, 2.9: 0.08}.get(rho, 0), f"{rho} g/cm³", pos="right", color=color)
    g = gauge(650, 0.1, 0.3)
    p.line((0, g), (depth(g), g), color=GREY, width=1.0, dash="dashed")
    p.line((depth(g), g), (depth(g), 0), color=GREY, width=1.0, dash="dashed")
    p.ring(depth(g), g)
    words(c, *p.at(depth(g) + 1.5, 0.3), "31 km", pos="right")
    words(c, *p.at(2, 1.0), "0.90 GPa", pos="right")
    words(c, 9.6, 1.7, "below continents:", pos="right", color=GREY)
    words(c, 9.6, 1.25, "about 2.7 to 2.9", pos="right", color=GREY)


@figure("e4-06-warm-and-cold-places", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The map of kyanite, andalusite and sillimanite with three straight ways from the surface down. Beside a body of melt the temperature rises 80 °C for each kilometre and the way runs through andalusite. In the crust of a mountain chain it rises 20 °C, through kyanite. In a cold plate that sinks it rises 8 °C, all in kyanite.")
def warm_and_cold_places(c):
    """E4, Chapter 6, fig:gba-warm-and-cold-places."""
    page(c, FULL, 3.0)
    p = Fields(c, (1.5, 1.25, 9.4, 6.8), xs=(400, 800), ys=(0, 1.6))
    p.field([(400, 1), (800, 1), (800, 1.6), (400, 1.6)], tint(KY, 0.8))
    p.sheet(yt=(0, 0.4, 0.8, 1.2, 1.6))
    p.names(ky=(700, 1.15), an=(500, 0.06), si=(755, 0.42))
    per = 1 / depth(1)                                       # GPa for a kilometre
    for rate, color, text, u in ((80, MELT, ["beside a melt:", "80 °C for each km"], 1.6), (20, GARNET, ["a mountain chain:", "20 °C for each km"], 4.6), (8, WATER, ["a cold plate that sinks:", "8 °C for each km"], 6.3)):
        end = min(800, 15 + 1.6 / per * rate)
        p.line((400, 385 / rate * per), (end, (end - 15) / rate * per), color=color, width=2.2, layer=MARK)
        lines(c, 9.75, u, text, color=color)
    lines(c, 9.75, 3.3, ["15 °C at the surface,", "2.9 g/cm³"], color=GREY)


@figure("e4-06-doubt-as-a-box", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The map of kyanite and sillimanite with the result for our rock, 650 °C and 0.90 GPa, as a ring in a grey box. The box is 75 °C wide on each side and 0.17 GPa high on each side. It lies between 0.72 and 1.07 GPa and touches the field of sillimanite in one corner.")
def doubt_as_a_box(c):
    """E4, Chapter 6, fig:gba-doubt-as-a-box."""
    page(c, FULL, 3.0)
    p = Fields(c, (1.5, 1.25, 9.4, 6.8), xs=(400, 800), ys=(0, 1.3))
    p.field([(400, 1), (800, 1), (800, 1.3), (400, 1.3)], tint(KY, 0.8))
    p.sheet(yt=(0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2))
    p.names(ky=(480, 0.8))
    g = gauge(650, 0.1, 0.3)
    a, b = p.at(575, g - 0.17), p.at(725, g + 0.17)
    rect(c, a[0], a[1], b[0], b[1], color=GREY, fill="#C9CDD4", width=1.4, layer=FILL)
    ts = range(575, 726, 15)
    p.points(ts, [gauge(t, 0.1, 0.3) for t in ts], color=GARNET, width=1.6, dash="dashed")
    ring(c, p.at(650, g))
    lines(c, 9.75, 6.4, ["650 °C, give or", "take 75 °C"])
    lines(c, 9.75, 5.1, ["0.90 GPa, give or", "take 0.17 GPa"])
    lines(c, 9.75, 3.8, ["31 km, give or", "take 6 km"], color=GARNET)


@figure("e4-06-check-how-deep", size=(FULL, 1.7), aspect="auto", kind="drawing",
        alt="A column of rock with an arrow down. At the foot stands 1.2 GPa. The density of the rock is 2.8 grams per cubic centimetre. The depth is a question mark.")
def check_how_deep(c):
    """E4, Chapter 6, fig:gba-check-how-deep."""
    page(c, FULL, 1.7)
    for k in range(4):
        rect(c, 2.6, 0.5 + 0.8 * k, 5.6, 1.3 + 0.8 * k, color=GREY, fill=("#C9CDD4", "#DCDFE4")[k % 2], width=0.7, layer=BACK)
    c.arrow((6.1, 3.7), (6.1, 0.5), color=GARNET, width=2.0)
    bold(c, 6.45, 2.1, "? km", pos="right", color=GARNET)
    words(c, 6.45, 0.5, "1.2 GPa", pos="right")
    words(c, 6.45, 3.7, "surface", pos="right", color=GREY)
    words(c, 9.0, 2.1, "density 2.8 g/cm³", pos="right")
    c.segment((1.6, 3.7), (6.9 - 0.8, 3.7), color=INK, width=1.4)
