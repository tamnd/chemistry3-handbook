"""O1, Chapter 5, fig:trn-three-prices. The prices of the three hidden pairs: H and H, CH3 and H, CH3 and CH3."""

import numpy as np
from _o1_05 import CH3, DEAR, HH, MH, MM, PT, H, clock, group, page, price, words

from chb.figlib import WIDE, figure, molecules

COLOURS = "real"
HIGH = 1.75


@figure("o1-05-three-prices", size=(WIDE, HIGH), aspect="auto", kind="drawing",
        alt="Three parts of a Newman circle, each with one hidden pair of groups. H behind H costs 4.2 kilojoules per mole, CH3 "
            "behind H costs 5.9, and CH3 behind CH3 costs 10.7.")
def three_prices(c):
    page(c, WIDE, HIGH)
    for k, (one, two, cost) in enumerate(((H, H, HH), (CH3, H, MH), (CH3, CH3, MM))):
        assert abs(price(one, two) - cost) < 1e-9
        o = np.array([1.75 + 3.6 * k, 1.95])
        c.circle(o, 0.42, color="ink", width=0.9)
        c.circle(o, 0.7 * PT, n=12, color="ink", fill="ink", width=0.2)
        for what, deg, inner, far, col in ((one, -10, 0.0, 1.35, "ink"), (two, 14, 0.42, 1.55, DEAR)):
            d = clock(deg)
            boxes = group(c, o + far * d, what, (-1, 0) if deg < 0 else (1, 0), col)
            c.segment(o + inner * d, o + (far - molecules._leave(o + far * d, o, boxes)) * d, color=col, width=1.0)
        words(c, o[0], 0.95, rf"\textbf{{{cost:.1f}}} kJ/mol", color=DEAR)
        words(c, o[0], 0.4, ("H over H", r"CH\textsubscript{3} over H", r"CH\textsubscript{3} over CH\textsubscript{3}")[k])
