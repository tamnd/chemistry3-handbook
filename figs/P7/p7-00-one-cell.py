"""P7, Preface, fig:p7-one-cell. A cell at rest as a staircase, and a fuel cell at work with the volts that are missing."""

from _p7_02 import STAIRS
from _p7_13 import DOTS, REST, graph, measured, page, say, tint

from chb.figlib import BACK, FULL, figure

assert round(REST, 2) == 1.18 and round(DOTS[-1][1], 3) == 0.617 and round(DOTS[-1][0], 1) == 1.8
AT_REST = 0.955                                                       # data/P7/fuel-cell-curve: the stack with no current


@figure("p7-00-one-cell", size=(FULL, 2.7), kind="graph",
        alt="Two graphs. Left, at rest: the potential through wire, zinc, water and copper is flat in each part and jumps at three borders, and a double arrow marks 1.10 volts between the ends. "
            "Right, at work: the voltage of a fuel cell against the current density. A level line at 1.18 volts, an open square at 0.955 volts with no current, and fifteen dots that fall from 0.87 to 0.62 volts at 1.8 amperes for each square "
            "centimetre. The space between the line and the dots is tinted and has the words: where are these volts?")
def one(c):
    page(c, FULL, 2.7)
    # at rest
    x, base, k = (0.35, 1.45, 2.75, 4.25, 5.3), 1.55, 3.0
    c.text((2.8, 6.35), "at rest", color="accent")
    for i, (a, b, name) in enumerate(zip(x, x[1:], ("wire", "zinc", "water", "copper"), strict=False)):
        y = base + k * STAIRS[i]
        if i % 2:
            c.path([(a, 1.1), (b, 1.1), (b, 5.9), (a, 5.9)], closed=True, color=None, fill=tint("#6B7280", 0.9), layer=BACK)
        c.segment((a, y), (b, y), color="accent", width=1.9)
        if i:
            c.segment((a, base + k * STAIRS[i - 1]), (a, y), color="accent", width=1.9)
        c.text(((a + b) / 2, 0.75), r"\strut " + name, size="small")
    top = base + k * STAIRS[3]
    c.segment((2.0, base), (5.6, base), color="muted", width=0.5, dash="dashed")
    c.arrow((4.8, base), (4.8, top), width=0.9, both=True)
    say(c, (4.72, base + 0.9), "1.10 V", pos="left")
    # at work
    f = graph(c, (0, 2), (0, 1.3), (7.2, 1.25, 12.9, 5.9), (0, 1, 2), (0, 0.5, 1), "current density, A/cm²", "", yl=["0", "0.5", "1.0"], grid=False)
    say(c, (7.0, 6.35), "voltage, V", gap=0, pos="center")
    c.text((11.0, 6.35), "at work", color="accent")
    c.path([f(0, REST), f(DOTS[-1][0], REST)] + [f(j, u) for j, u in reversed(DOTS)] + [f(0, AT_REST)], closed=True, color=None, fill=tint("accent", 0.8), layer=BACK)
    c.segment(f(0, REST), f(2, REST), width=1.0)
    measured(c, [f(j, u) for j, u in DOTS], r=0.07)
    a, b = f(0, AT_REST)
    c.path([(a - 0.08, b - 0.08), (a + 0.08, b - 0.08), (a + 0.08, b + 0.08), (a - 0.08, b + 0.08)], closed=True, width=0.9, fill="white")
    say(c, f(1.96, REST), "the table says 1.18", pos="above left", gap=3)
    say(c, f(1.12, 0.955), "where are these?", pos="center")
    say(c, f(1.8, 0.48), "0.617 left", pos="center")
