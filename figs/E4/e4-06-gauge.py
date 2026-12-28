"""E4, Chapter 6: three anorthite become garnet, kyanite and quartz, and the pressure that follows. Tables from data/E4/mineral-energies."""

from _e4_gba import (
    FULL,
    GARNET,
    GREY,
    INK,
    KY,
    PALE,
    PLAG,
    QUARTZ,
    VOLUME,
    WATER,
    Plot,
    W,
    bold,
    figure,
    gauge,
    lines,
    page,
    rect,
    table,
    tint,
    way,
    words,
)

RECIPES = (1.0, 0.2, 0.1, 0.05, 0.02)


@figure("e4-06-three-become-four", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Bars to scale. Three moles of anorthite take 302 cubic centimetres. One grossular of 125, two kyanite of 44 and one quartz of 23 take 236 together. The gap of 66 is what the pressure saves.")
def three_become_four(c):
    """E4, Chapter 6, fig:gba-three-become-four."""
    page(c, FULL, 2.3)
    k, x0 = 13.0 / 302.37, 0.2
    before = [("anorthite", PLAG, VOLUME["anorthite"])] * 3
    after = [("grossular", GARNET, VOLUME["grossular"]), ("kyanite", KY, VOLUME["kyanite"]), ("kyanite", KY, VOLUME["kyanite"]), ("quartz", QUARTZ, VOLUME["quartz"])]
    for y, row in ((3.6, before), (1.35, after)):
        x = x0
        for name, color, v in row:
            rect(c, x, y, x + k * v, y + 1.2, color=INK, fill=tint(color, 0.5), width=1.0)
            words(c, x + k * v / 2, y + 0.82, name, size="footnotesize")
            words(c, x + k * v / 2, y + 0.35, f"{v:.0f}" if name != "quartz" else "23")
            x += k * v
        if row is after:
            rect(c, x, y, x0 + 13.0, y + 1.2, color=GREY, fill="white", width=1.0, dash="dashed")
            bold(c, (x + x0 + 13.0) / 2, y + 0.6, "66 saved", color=GARNET)
    words(c, x0, 5.3, "before: 302 cm³", pos="right")
    words(c, x0, 3.05, "after: 236 cm³", pos="right")
    way(c, (W / 2, 3.45), (W / 2, 2.75), width=1.8)
    words(c, W / 2 + 0.3, 3.1, "pressure helps this way", pos="right", color=GREY)
    words(c, x0, 0.65, "cm³ for the moles in the equation, at 25 °C and 1 bar", pos="right", color=GREY)


def frame(c, high, ylabel="pressure, GPa", xs=(500, 800), ys=(0, 1.6)):
    p = Plot(c, (1.5, 1.25, 9.2, high), xs, ys)
    p.axes((500, 550, 600, 650, 700, 750, 800), (0, 0.4, 0.8, 1.2, 1.6), "temperature, °C", ylabel)
    return p


@figure("e4-06-line-of-the-pure-minerals", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="A line that rises from 0.99 GPa at 500 °C to 1.57 GPa at 800 °C. Three open rings: 1.14 at 577 °C, 1.28 at 650 °C, 1.43 at 727 °C. Above the line garnet, kyanite and quartz are stable, below it anorthite.")
def line_of_the_pure_minerals(c):
    """E4, Chapter 6, fig:gba-line-of-the-pure-minerals."""
    page(c, FULL, 2.7)
    p = frame(c, 6.1)
    ts = list(range(500, 801, 10))
    p.points(ts, [gauge(t) for t in ts], color=GARNET, width=2.0)
    for t, dx in ((577, 0), (650, 0), (727, 0)):
        p.ring(t, gauge(t), color=GARNET)
        u, v = p.at(t, gauge(t))
        words(c, u + 0.15 + dx, v - 0.42, f"{gauge(t):.2f}", pos="right")
    p.text(580, 1.42, "garnet, kyanite, quartz", color=GARNET)
    p.text(680, 0.55, "anorthite", color="#3F7196")
    lines(c, 9.7, 5.7, ["pure minerals,", "a model"], color=GREY, step=0.5)


@figure("e4-06-check-read-a-pressure", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The line of the pure minerals on a grid with lines at each 0.1 GPa. A dashed line stands at 700 °C. The pressure where it meets the line is not written.")
def check_read_a_pressure(c):
    """E4, Chapter 6, fig:gba-check-read-a-pressure."""
    page(c, FULL, 2.7)
    p = Plot(c, (1.5, 1.25, 9.2, 6.1), (600, 800), (1.0, 1.7))
    for k in range(1, 8):
        p.line((600, 1 + 0.1 * k), (800, 1 + 0.1 * k), color=PALE, width=0.7)
    for t in (650, 700, 750, 800):
        p.line((t, 1), (t, 1.7), color=PALE, width=0.7)
    p.axes((600, 650, 700, 750, 800), (1.0, 1.1, 1.2, 1.3, 1.4, 1.5, 1.6, 1.7), "temperature, °C", "pressure, GPa", fy="{:.1f}")
    ts = list(range(600, 801, 10))
    p.points(ts, [gauge(t) for t in ts], color=GARNET, width=2.0)
    p.line((700, 1), (700, 1.7), color=WATER, width=1.4, dash="dashed")
    lines(c, 9.7, 5.7, ["What is the", "pressure at", "700 °C?"], step=0.5)


@figure("e4-06-the-line-slides-down", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Five lines for five recipes of garnet beside a feldspar with the activity 0.3. Share of calcium in the garnet 1, 0.2, 0.1, 0.05 and 0.02. The less calcium, the lower the line. At 650 °C they give 1.70, 1.14, 0.90, 0.65 and 0.33 GPa.")
def the_line_slides_down(c):
    """E4, Chapter 6, fig:gba-the-line-slides-down."""
    page(c, FULL, 3.0)
    p = Plot(c, (1.5, 1.25, 9.2, 6.8), (500, 800), (0, 2.2))
    p.axes((500, 550, 600, 650, 700, 750, 800), (0, 0.5, 1.0, 1.5, 2.0), "temperature, °C", "pressure, GPa")
    p.line((650, 0), (650, 2.2), color=GREY, width=0.9, dash="dashed")
    ts = list(range(500, 801, 10))
    for i, x in enumerate(RECIPES):
        p.points(ts, [gauge(t, x, 0.3) for t in ts], color=GARNET, width=2.6 if x == 0.1 else 1.4)
        p.ring(650, gauge(650, x, 0.3), color=GARNET)
        v = p.at(800, gauge(800, x, 0.3))[1]
        words(c, 9.4, v, ("pure grossular", "0.20", "0.10, our rock", "0.05", "0.02")[i], pos="right")
    lines(c, 11.2, 5.55, ["share of", "calcium in", "the garnet"], color=GREY, step=0.45)


@figure("e4-06-third-power", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="The share of calcium from 0 to 0.3 against its third power. The curve stays flat near zero: 0.1 gives 0.001 and 0.2 gives 0.008. At 0.3 it is 0.027.")
def third_power(c):
    """E4, Chapter 6, fig:gba-third-power."""
    page(c, FULL, 2.5)
    p = Plot(c, (1.7, 1.25, 8.2, 5.6), (0, 0.3), (0, 0.03))
    p.axes((0, 0.1, 0.2, 0.3), (0, 0.01, 0.02, 0.03), "share $X$ of the large seats with calcium", "activity $X^3$")
    xs = [0.005 * k for k in range(61)]
    p.points(xs, [x ** 3 for x in xs], color=GARNET, width=2.0)
    for x, t in ((0.1, "0.001"), (0.2, "0.008"), (0.3, "0.027")):
        p.ring(x, x ** 3, color=GARNET)
        u, v = p.at(x, x ** 3)
        words(c, u - 0.2, v + 0.35, t, pos="left")
    lines(c, 8.8, 5.2, ["Three seats of", "one formula must", "all hold calcium."], step=0.5)
    lines(c, 8.8, 3.2, ["Two times the share,", "eight times the", "activity."], step=0.5, color=GREY)


@figure("e4-06-check-more-calcium", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="Two invented rocks at the same temperature of 650 °C. S: share of calcium in the garnet 0.06, activity of anorthite 0.30. T: 0.15 and 0.30.")
def check_more_calcium(c):
    """E4, Chapter 6, fig:gba-check-more-calcium."""
    page(c, FULL, 1.6)
    table(c, 0.4, 3.75, (1.8, 3.2, 3.9, 3.7), [
        ["rock", "temperature", "calcium in the garnet", "activity of anorthite"], ["S", "650 °C", "0.06", "0.30"], ["T", "650 °C", "0.15", "0.30"]], step=0.8)
    words(c, 0.55, 0.6, "Both rocks have kyanite and quartz. Invented.", pos="right", color=GREY)


@figure("e4-06-problem-one-more-garnet", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Pressure at 650 °C against the share of calcium in the garnet, from 0.02 to 0.2, for two feldspars with the activities 0.25 and 0.40. Both curves rise fast at first and then slowly. The curve for 0.25 lies above.")
def one_more_garnet(c):
    """E4, Chapter 6, fig:gba-problem-one-more-garnet."""
    page(c, FULL, 2.6)
    p = Plot(c, (1.5, 1.25, 9.2, 5.85), (0, 0.2), (0, 1.4))
    for k in range(1, 8):
        p.line((0, 0.2 * k), (0.2, 0.2 * k), color=PALE, width=0.7)
    p.axes((0, 0.05, 0.1, 0.15, 0.2), (0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4), "share of calcium in the garnet", "pressure at 650 °C, GPa")
    xs = [0.02 + 0.004 * k for k in range(46)]
    for an, color, y, t in ((0.25, GARNET, 0, "0.25"), (0.40, WATER, 0, "0.40")):
        p.points(xs, [gauge(650, x, an) for x in xs], color=color, width=1.9)
        words(c, 9.4, p.at(0.2, gauge(650, 0.2, an))[1], t, pos="right", color=color)
    lines(c, 10.3, 4.6, ["activity of", "anorthite"], color=GREY, step=0.45)
