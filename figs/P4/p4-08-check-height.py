"""P4, Chapter 8, fig:pas-check-height. The half-life at 25 °C against the height, on a logarithmic scale."""

from _p4_08 import FULL, WAY, constant, frame, math, page, text

from chb.figlib import figure

W, H = 0.85 * FULL, 2.9
TICKS = ((1, "1 s"), (10, "10 s"), (60, "1 min"), (600, "10 min"), (3600, "1 h"), (36000, "10 h"))


def half(g):
    return math.log10(math.log(2) / constant(g, 298.15))


@figure("p4-08-check-height", size=(W, H), kind="graph",
        alt="The half-life at 25 degrees Celsius on a logarithmic scale against the height from 70 to 100 kilojoules per mole. A straight rising line. The scale has marks at 1 second, "
            "10 seconds, 1 minute, 10 minutes, 1 hour and 10 hours.")
def check(c):
    page(c, W, H)
    f = frame(c, (70, 100), (-0.6, 4.9), (1.35, 0.95, 9.0, 6.3))
    f.axes(r"\Delta G^\ddagger", "", r"\mathrm{kJ/mol}", "", xticks=range(70, 101, 5), yticks=[math.log10(t) for t, _ in TICKS], yticklabels=[rf"\text{{{n}}}" for _, n in TICKS], over=0.25)
    text(c, 1.45, 6.75, "half-life", "ink", "right", gap=3)
    a = next(g / 100 for g in range(7000, 10000) if half(g / 100) > -0.6)
    f.curve(half, a, 100, color=WAY, width=1.8)
