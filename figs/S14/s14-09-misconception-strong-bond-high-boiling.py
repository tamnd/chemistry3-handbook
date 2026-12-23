"""S14, Chapter 9, fig:gec-strong-bond. Nitrogen and water: the price inside and the price between."""

from _s14 import page
from _s14_09 import HOLD, NN, OH, WATER, bar, celsius, deg, leave

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

BOTH = (("N2", "nitrogen", NN, leave("nitrogen"), deg(celsius("nitrogen"))), ("H2O", "water", OH, WATER, deg(celsius("water"))))
assert round(NN / OH, 1) == 2.0 and round(WATER / leave("nitrogen")) == 8 and round(NN / leave("nitrogen"), -1) == 170

COLOURS = "real"


@figure("s14-09-misconception-strong-bond-high-boiling", size=(FULL, 2.3), kind="graph",
        alt="Bars for nitrogen and water in two groups. Upper group, inside, the price of one bond: nitrogen 9.80 eV, water 4.80 eV. Lower group, between, the price to leave "
            "the liquid, on a scale twenty times larger: nitrogen 0.058 eV, water 0.456 eV. Nitrogen boils at minus 196 °C, water at 100 °C.")
def two(c):
    page(c, FULL, 2.3)
    x0, long = 3.1, 6.2
    for top, words, scale, col, colour in ((4.35, "inside: one bond", 10.0, 2, "#475569"), (2.05, "between: to leave the liquid", 0.5, 3, HOLD)):
        c.text((x0, top + 0.95), words, pos="right", gap=0, color=colour)
        c.segment((x0, top - 0.95), (x0, top + 0.6), width=0.8)
        for k, row in enumerate(BOTH):
            y = top + 0.25 - 0.8 * k
            bar(c, x0, y, long * row[col] / scale, high=0.5, colour=colour, k=0.4 if col == 2 else 0.0, words=(f"{row[col]:.2f} eV" if col == 2 else f"{row[col]:.3f} eV"))
            c.text((x0 - 0.95, y), row[1], pos="left", gap=0)
            ch.molecule(c, (x0 - 0.5, y), row[0], r=0.2, show="none")
    for k, row in enumerate(BOTH):
        c.text((12.0, 2.3 - 0.8 * k), row[4], color="#B45309")
    c.text((12.0, 3.0), "boils at", size="small", color="#B45309")
    c.text((x0, 0.35), r"The two groups have different scales: 1 cm is 1.6 eV above and 0.08 eV below.", pos="right", gap=0, size="footnotesize", color="mutedtext")
