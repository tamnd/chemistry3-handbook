"""P2, Chapter 5, fig:far-three-constants. One tube of brown gas, three equations, three constants."""

import math

from _p2_05 import BACKWARD, K_SPLIT, NO2

from chb.figlib import FULL, figure

ROWS = ((r"\mathrm{N_2O_4 \rightleftharpoons 2\,NO_2}", K_SPLIT, "0.148", "accent"),
        (r"\mathrm{\frac{1}{2}\,N_2O_4 \rightleftharpoons NO_2}", math.sqrt(K_SPLIT), "0.38", NO2),
        (r"\mathrm{2\,NO_2 \rightleftharpoons N_2O_4}", 1 / K_SPLIT, "6.8", BACKWARD))
assert [f"{k:.2g}" for _w, k, _s, _c in ROWS] == ["0.15", "0.38", "6.8"]


@figure("p2-05-three-constants", size=(FULL, 1.9), aspect="auto", kind="graph",
        alt="A scale of K from 0.1 to 10 with factors of ten. Three dots, one for each way to write the equation of the same tube: "
            "0.148 for one N2O4 into two NO2, 0.38 for one half N2O4 into one NO2, and 6.8 for two NO2 into one N2O4. The first "
            "and the last lie equally far from 1, on its two sides.")
def three_constants(c):
    c.view(-1.75, 1.1, -0.7, 3.4)
    for e, w in ((-1, "0.1"), (0, "1"), (1, "10")):
        c.segment((e, 0), (e, 3.2), color="muted", width=0.9 if e == 0 else 0.5)
        c.text((e, 0), w, pos="below", gap=5)
    c.segment((-1, 0), (1, 0), width=0.7)
    c.label((0.5, 0), "K", pos="below", gap=5)
    for y, (words, k, shown, col) in zip((2.7, 1.7, 0.7), ROWS, strict=True):
        x = math.log10(k)
        c.label((-1.08, y), words, pos="left", gap=0, color=col)
        c.segment((0, y), (x, y), color=col, width=1.4)
        c.point((x, y), r=2.8, color=col)
        c.text((x, y), shown, pos="above", gap=5, color=col)
