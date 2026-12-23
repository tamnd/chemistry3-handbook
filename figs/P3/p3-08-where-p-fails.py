"""P3, Chapter 8, fig:fug-p-fails. The chemical potential of carbon dioxide at 320 K against ln p, ideal and real."""

import math

from _p3_08 import COL, R, line, measured, page, physics, words

from chb.figlib import FULL, figure

T = 320


@figure("p3-08-where-p-fails", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Chemical potential against pressure on a scale of powers, from 5 to 100 bar. The dashed line of the ideal gas is straight. The curve of carbon dioxide starts on it and "
            "bends away below it: 0.56 kJ/mol lower at 50 bar and 1.26 kJ/mol lower at 100 bar.")
def fails(c):
    page(c, FULL, 3.1)
    rt = R * T / 10                                      # kJ/mol
    f = physics.Frame(c, (math.log(5), math.log(100)), (4, 13), box=(1.1, 1.1, 10.0, 6.9))
    ts = (5, 10, 20, 50, 100)
    f.axes("", "", "", "", xticks=[math.log(t) for t in ts], xticklabels=[str(t) for t in ts], yticks=(4, 6, 8, 10, 12))
    rows = [(p, ph) for p, _, ph in measured("CO2", T) if p >= 5]
    phis = dict(rows)
    gap = {p: rt * math.log(phis[p]) for p in (50, 100)}
    assert round(gap[50], 2) == -0.56 and round(gap[100], 2) == -1.26, gap
    c.segment(tuple(f(math.log(5), rt * math.log(5))), tuple(f(math.log(100), rt * math.log(100))), color="ink", width=1.2, dash="dashed")
    line(c, f, [(math.log(p), rt * math.log(p * q)) for p, q in rows], COL["CO2"], 2.0)
    words(c, 10.15, f(0, rt * math.log(100))[1], "ideal gas", pos="right")
    words(c, 10.15, f(0, rt * math.log(100 * phis[100]))[1], "carbon dioxide", COL["CO2"], pos="right")
    x = math.log(50)
    a, b = f(x, rt * x), f(x, rt * x + gap[50])
    c.segment(tuple(a), tuple(b), color="accent", width=1.8)
    words(c, a[0] + 0.15, b[1] - 0.35, "0.56 kJ/mol", "accent", pos="right")
    words(c, 0.1, 7.4, r"$\mu - \mu^\circ$ \strut in kJ/mol", "mutedtext", pos="right")
    words(c, 5.5, 0.35, "pressure in bar")
