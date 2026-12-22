"""P2, Chapter 9, fig:buf-pressure-to-gas. From the pressure of the carbon dioxide to the dissolved carbon dioxide, at the temperature of the body."""

from _p2_09 import S_KPA

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

CASES = ((1.77, "Everest"), (5.33, "at rest"), (8.00, "a sick lung"))
assert round(S_KPA, 3) == 0.230 and [round(S_KPA * p, 2) for p, _ in CASES] == [0.41, 1.23, 1.84]


@figure("p2-09-pressure-to-gas", size=(FULL, 2.4), kind="graph",
        alt="A straight line through zero: the dissolved carbon dioxide in mmol/L against its pressure from 0 to 10 kPa. Three points are marked with "
            "dashed lines to both axes: 1.77 kPa and 0.41 on Everest, 5.33 and 1.23 at rest, 8.00 and 1.84 with a sick lung.")
def pressure_to_gas(c):
    f = pl.Frame(c, (0, 10), (0, 2.5), box=(0, 0, 12.0, 6.6))
    f.axes(r"p(\mathrm{CO_2})", r"[\mathrm{CO_2}]", r"kPa", r"mmol/L", xticks=(0, 2, 4, 6, 8, 10), yticks=(0, 0.5, 1, 1.5, 2),
           yticklabels=["0", "0.5", "1.0", "1.5", "2.0"], over=0.25)
    c.segment(f(0, 0), f(10, 10 * S_KPA), color="accent", width=1.8)
    for p, name in CASES:
        s = S_KPA * p
        c.path([f(p, 0), f(p, s), f(0, s)], width=0.8, dash="dashed", color="muted")
        c.points([f(p, s)], color="ink", r=3.2)
        c.text(f(p, s), f"{name}, {s:.2f}", pos="below right", gap=7)
    c.view(-1.4, 17.0, -1.2, 7.4)
