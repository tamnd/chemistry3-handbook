"""P7, Chapter 3, fig:com-four-formulas. How far three formulas, and one with a fitted size, are from the table of hydrochloric acid."""

import math

from _p7 import GREY, STRUT, page, tint
from _p7_03 import davies, gamma, names, salt

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

ACID = [(m, g) for m, g in salt("hcl") if m <= 0.5]
RULES = ((lambda i: gamma(i, 0), "solid", "limiting law"), (lambda i: gamma(i, 0.5), "dashed", "0.50 nm for all"),
         (lambda i: davies(i), "dash dot", "Davies"), (lambda i: gamma(i, 0.6), "dotted", "0.60 nm, fitted"))
assert round(100 * (gamma(0.1, 0) / dict(ACID)[0.1] - 1), 1) == -13.4


@figure("p7-03-four-formulas", size=(FULL, 3.0), kind="graph",
        alt="Errors in percent against the molality from 0.001 to 0.5, powers of ten. A grey band goes from -1 to 1. The limiting law leaves it at 0.005 "
            "and reaches -13 at 0.1. Davies leaves it at 0.035, the size of 0.50 nm at 0.06 and the fitted size of 0.60 nm at 0.15.")
def errors(c):
    page(c, FULL, 3.0)
    f = ph.Frame(c, (-3, -0.3), (-12, 4), box=(1.6, 1.35, 10.0, 6.5))
    ticks = (0.001, 0.01, 0.1, 0.5)
    c.path([f(-3, -1), f(-0.3, -1), f(-0.3, 1), f(-3, 1)], closed=True, color=None, fill=tint(GREY, 0.75), layer=BACK)
    f.axes("", "", "", "", xticks=[math.log10(t) for t in ticks], xticklabels=[f"{t:g}" for t in ticks], yticks=(-12, -8, -4, 0, 4), over=0.15)
    names(c, f, "molality, mol/kg", "error, percent", down=0.85, up=0.25)
    for rule, dash, words in RULES:
        pts = [(math.log10(m), 100 * (rule(m) / g - 1)) for m, g in ACID]
        keep = [pts[0]]
        for p, q in zip(pts, pts[1:]):
            if q[1] < -12:
                t = (-12 - p[1]) / (q[1] - p[1])
                keep.append((p[0] + t * (q[0] - p[0]), -12))
                break
            keep.append(q)
        c.path([f(*p) for p in keep], color="accent" if dash == "solid" else "ink", dash=dash, width=1.4)
        if keep[-1][1] > -12:
            c.text(f(-0.28, keep[-1][1]), STRUT + words, pos="right", gap=3)
    c.text(f(-1.28, -10.5), STRUT + "limiting law", pos="left", color="accent", gap=2)
    c.text(f(-2.95, -1.7), STRUT + "1 percent", pos="right", gap=0, color="muted")
