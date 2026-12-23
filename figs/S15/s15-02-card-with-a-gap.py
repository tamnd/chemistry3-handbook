"""S15, Chapter 2, fig:doz-card-with-a-gap. "1 mol of" with a gap, and three ways to fill it."""

from _s15 import MARK, page

from chb.figlib import chem as ch
from chb.figlib import figure, tint

SIZE = (4.3, 2.0)
O = 16.00


@figure("s15-02-card-with-a-gap", size=SIZE, kind="drawing",
        alt="At the top a card with the words 1 mol of, and an empty gap with a dashed border. Three arrows lead down to three cards that fit the gap: O atoms, 16.0 g; "
            "O2 molecules, 32.0 g; O3 molecules, 48.0 g.")
def gap(c):
    page(c, *SIZE)
    m = 2.54 * SIZE[0] / 2
    c.rounded_rect(m - 3.0, 3.75, m + 3.0, 4.9, 0.12, width=1.0, fill="white")
    c.label((m - 1.7, 4.32), r"1\ \text{mol of}", pos="center", size="large")
    c.rounded_rect(m - 0.3, 3.95, m + 2.75, 4.7, 0.06, color=MARK, width=1.2, dash="dashed")
    for k, (what, n) in enumerate(((r"\mathrm{O}\ \text{atoms}", 1), (r"\mathrm{O_2}\ \text{molecules}", 2), (r"\mathrm{O_3}\ \text{molecules}", 3))):
        x = 1.8 + 3.66 * k
        c.rounded_rect(x - 1.65, 0.15, x + 1.65, 2.6, 0.1, width=0.8, fill=tint(MARK, 0.93))
        ch.molecule(c, (x, 2.0), ("O", "O2", "O3")[k], r=0.24)
        c.label((x, 1.25), what, pos="center")
        c.label((x, 0.55), rf"{n * O:.1f}\ \mathrm{{g}}", pos="center")
        c.arrow((x, 2.7), (m + 1.2 + 0.5 * (k - 1), 3.65), color=MARK, width=0.8)
