"""P2, Chapter 6, fig:fas-one-rate-three-slopes. Three substances have three slopes, and the reaction has one rate."""

import math

from _p2_06 import K26, N2O5, NO2, O2

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

C0 = 10.0          # mmol/L, a chosen start; k is the constant of run 26
AT = 5.0           # min, the place of the three slopes


@figure("p2-06-one-rate-three-slopes", size=(FULL, 2.6), panels=2, ratios=(3, 2), aspect="auto", share=False, kind="graph",
        alt="Left, a graph of three concentrations against time: N2O5 falls, NO2 rises twice as fast and O2 rises half "
            "as fast, with a short tangent on each curve at 5 minutes. Right, bars with the three slopes and, after "
            "division by minus 2, 4 and 1, three bars of the same length. The bar of N2O5 goes to the left "
            "of zero before the division, because its slope is negative.")
def one_rate(a, b):
    left = C0 * math.exp(-K26 * AT)
    rate = K26 * left / 2                              # 2 N2O5 -> 4 NO2 + O2
    pl.plot_frame(a, 0, 20, 0, 20, x="t", y="c", xunit="min", yunit="mmol/L", xticks=range(0, 21, 5),
                  yticks=range(0, 21, 5))
    gone = lambda t: C0 * (1 - math.exp(-K26 * t))     # noqa: E731
    series = (("N_2O_5", N2O5, lambda t: C0 - gone(t), -2, 1.4, "above right"),
              ("NO_2", NO2, lambda t: 2 * gone(t), 4, 15, "above left"),
              ("O_2", O2, lambda t: gone(t) / 2, 1, 16, "above"))
    for name, colour, f, nu, at, pos in series:
        a.curve([(t / 5, f(t / 5)) for t in range(101)], color=colour, width=1.0)
        a.segment((AT - 2.6, f(AT) - 2.6 * nu * rate), (AT + 2.6, f(AT) + 2.6 * nu * rate), color="ink", width=1.0)
        a.point((AT, f(AT)), color="ink")
        a.label((at, f(at)), rf"\mathrm{{{name}}}", pos=pos, color=colour, gap=4)
    a.helper((AT, 0), (AT, 12.5))

    b.view(-1.15, 1.75, 0, 8.6)
    for y, words in ((8.1, "slope at 5 min"), (3.9, r"divided by $-2$, $4$, $1$")):
        b.text((-1.15, y), words, pos="right", gap=0)
        b.path([(0, y - 3.45), (0, y - 0.5)], width=0.5)
        for i, (name, colour, _, nu, *_) in enumerate(series):
            value = nu * rate if y > 5 else rate
            top = y - 0.65 - 0.95 * i
            b.path([(0, top), (value, top), (value, top - 0.7), (0, top - 0.7)], color=colour, width=0.8,
                   closed=True, fill=colour)
            b.label((max(value, 0), top - 0.35), f"{value:+.2f}" if y > 5 else f"{value:.2f}", pos="right", tick=True)
            b.label((-0.66, top - 0.35), rf"\mathrm{{{name}}}", pos="left", color=colour)
    a.caption, b.caption = "", "$\\mathrm{mmol/(L\\,min)}$"
