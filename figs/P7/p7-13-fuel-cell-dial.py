"""P7, Chapter 13, fig:pwr-fuel-cell-dial. The curve of the fuel cell, and one change at a time. The twin with sliders is interactive/fuel-cell-losses."""

from _p7_13 import CEILING, MARK, STEP, THREE, WALK, WAY, curve, graph, page, say

from chb.figlib import FULL, figure

U1, B, R = THREE
KINDS = (("a ten times faster step", (U1 + B, B, R), CEILING, STEP, "solid"), ("half the resistance", (U1, B, R / 2), CEILING, WALK, "dashed"), ("a ceiling of 1.6 A/cm²", (U1, B, R), 1.6, WAY, "solid"))


def pts(f, numbers, top, low=0.45):
    out, j = [], 0.012
    while j < min(top, 2.4) and curve(j, numbers, top) > low:
        out.append(f(j, curve(j, numbers, top)))
        j += 0.004
    return out


@figure("p7-13-fuel-cell-dial", size=(FULL, 3.0), kind="graph",
        alt="Voltage from 0.4 to 1.0 volts against current density from 0 to 2.4 amperes for each square centimetre. A thick line falls from 0.9 to 0.56 at 2.2. A line of the same shape lies 0.08 volts above it all the way. "
            "A dashed line leaves the thick one slowly and lies 0.04 above it at the end. A fourth line leaves it at about 1 and plunges near 1.6.")
def dial(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 2.4), (0.4, 1.0), (1.3, 1.25, 9.4, 6.7), (0, 0.5, 1, 1.5, 2), (0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0), "current density, A/cm²", "voltage of one cell, V", yl=["0.4", "0.5", "0.6", "0.7", "0.8", "0.9", "1.0"])
    for _, numbers, top, colour, dash in KINDS:
        c.curve(pts(f, numbers, top), color=colour, width=1.4, dash=dash)
    c.curve(pts(f, THREE, CEILING), color="ink", width=2.4)
    say(c, f(1.56, 0.5), KINDS[2][0], pos="left", gap=3, color=WAY)
    for (words, numbers, top, colour, _), j, at in zip(KINDS[:2], (1.7, 2.1), ((9.7, 5.4), (9.7, 3.75)), strict=True):
        c.segment(f(j, curve(j, numbers, top)), (at[0] - 0.05, at[1]), color="muted", width=0.5, layer=MARK)
        one, two = words.rsplit(" ", 1) if "half" in words else ("a ten times", "faster step")
        say(c, (at[0], at[1] + 0.22), one, gap=2, color=colour)
        say(c, (at[0], at[1] - 0.24), two, gap=2, color=colour)
