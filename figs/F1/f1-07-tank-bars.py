"""F1, Chapter 7, fig:req-tank-bars. In, out and used, at the start, after 10 minutes and at rest."""

import math

from _f1_07 import A, B, C

from chb.figlib import FULL, figure, tint

V, FLOW, CIN, K = 100.0, 5.0, 0.50, 0.050                # L, L/min, mol/L, 1/min: the numbers of the example
END = CIN / (1 + K * V / FLOW)


def conc(t):
    return END * (1 - math.exp(-(FLOW / V + K) * t))


assert END == 0.25 and round(conc(math.log(2) / 0.10), 3) == 0.125 and round(conc(10), 3) == 0.158


@figure("f1-07-tank-bars", size=(FULL, 2.7), kind="graph",
        alt="Three groups of bars in moles per minute. In each group 2.5 comes in. At the start nothing goes out or is used and 2.5 stays in the tank. After 10 "
            "minutes 0.79 goes out, 0.79 is used and 0.92 stays. At rest 1.25 goes out, 1.25 is used and nothing stays.")
def tank_bars(c):
    h = 2.05
    for i, (words, at) in enumerate((("at the start", 0.0), ("after 10 min", conc(10)), ("at rest", END))):
        x0 = 7.0 * i
        out, used = FLOW * at, K * at * V
        stays = FLOW * CIN - out - used
        assert (round(out, 2), round(used, 2), round(stays, 2)) == ((0, 0, 2.5), (0.79, 0.79, 0.92), (1.25, 1.25, 0))[i]
        c.path([(x0, 0), (x0 + 5.6, 0)], width=0.8)
        c.polygon([(x0 + 0.5, 0), (x0 + 2.0, 0), (x0 + 2.0, 2.5 * h), (x0 + 0.5, 2.5 * h)], fill=tint(A, 0.45), color=A, width=0.8)
        c.text((x0 + 1.25, 1.25 * h), "2.50")
        y = 0.0
        for value, colour, name in ((out, B, "out"), (used, C, "used"), (stays, "#6B7177", "stays")):
            if value < 0.005:
                continue
            c.polygon([(x0 + 2.6, y), (x0 + 4.1, y), (x0 + 4.1, y + value * h), (x0 + 2.6, y + value * h)], fill=tint(colour, 0.5), color=colour, width=0.8)
            c.text((x0 + 3.35, y + value * h / 2), f"{value:.2f}")
            c.text((x0 + 4.3, y + value * h / 2), name, pos="right", gap=0, color=colour)
            y += value * h
        c.text((x0 + 1.25, -0.45), "in", color=A)
        c.text((x0 + 2.6, 5.9), words)
    c.view(-0.2, 20.4, -0.9, 6.4)
