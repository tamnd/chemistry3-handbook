"""P4, Chapter 10, fig:whl-which-end. The four concentrations at the start of series 1, on an axis of powers of ten."""

import math

from _p4_10 import HIDDEN, SERIES, USED, WIDE, frame, page

from chb.figlib import figure

A, B, *_ = SERIES[1]
LITRES, R, T = 22.42, 8.314e-3, 574.45
H2, BR2 = A / LITRES, B / LITRES                       # mol/L
KEQ = 1.8e-14                                          # mol/L, Br2 = 2 Br at 301 °C, from the text of the chapter
BR = math.sqrt(KEQ * BR2)
HAT = 3.3e-15                                          # mol/L, from k2 [Br][H2] = k3 [H][Br2]
assert round(H2, 4) == 0.0251 and round(BR2, 4) == 0.0131 and 1.5e-8 <= BR < 1.6e-8 and 4e6 < BR / HAT < 5e6


@figure("p4-10-why-not-the-other-end", size=(WIDE, 2.0), kind="graph",
        alt="An axis of concentrations in powers of ten, from 10 to the minus 18 to 1 mol/L, one step for a factor of a million. Hydrogen and "
            "bromine molecules are near 0.01, bromine atoms near 10 to the minus 8, hydrogen atoms near 10 to the minus 14.5. The distance "
            "between the two atoms is a factor of more than four million.")
def few(c):
    page(c, WIDE, 2.0)
    f = frame(c, (-18, 0), (0, 1), (0.7, 1.05, 8.9, 4.2))
    f.axes("\\text{mol/L}", "", "", "", xticks=(-18, -12, -6, 0), yticks=(), xticklabels=["10^{-18}", "10^{-12}", "10^{-6}", "1"], over=0.3)
    for v, name, colour, h in ((HAT, "\\mathrm{H}", HIDDEN, 0.55), (BR, "\\mathrm{Br}", HIDDEN, 0.55), (BR2, "\\mathrm{Br_2}", USED, 0.45),
                               (H2, "\\mathrm{H_2}", USED, 0.75)):
        q = f(math.log10(v), h)
        c.segment(f(math.log10(v), 0), q, color=colour, width=1.0)
        c.point(q, color=colour, r=3.0)
        c.label(q, name, pos="above" if name != "\\mathrm{Br_2}" else "left", gap=5, color=colour)
    p, q = f(math.log10(HAT), 0.3), f(math.log10(BR), 0.3)
    c.path([p + (0.08, 0), q - (0.08, 0)], width=0.8, arrow="<->")
    c.text((p + q) / 2, "4 million", pos="above", gap=3)
