"""T3, Chapter 3, fig:cta-four-kinds. One example for each kind of reaction."""

from _t3 import GONE, MASS, page, says, words
from _t3_03 import economy, split

from chb.figlib import figure

ROWS = (("rearrangement", "glucose to fructose", "glucose to fructose"), ("addition", "fumaric acid and water to malic acid", "fumaric acid + water to malic acid"),
        ("elimination", "malic acid to fumaric acid", "malic acid to fumaric acid"), ("substitution", "acetic acid and ethanol to ethyl acetate", "acetic acid + ethanol to ethyl acetate"))


@figure("t3-03-four-kinds-four-shares", size=(5.3, 3.0), kind="graph",
        alt="Four bars of the same length, one for all that goes in. Rearrangement, glucose to fructose: 100 percent stay in the product. Addition, fumaric acid and water to malic acid: 100. Elimination, malic acid to fumaric acid: 86.6. Substitution, acetic acid and ethanol to ethyl acetate: 83.0. The rest is hatched.")
def kinds(c):
    page(c, 5.3, 3.0)
    for i, (kind, key, text) in enumerate(ROWS):
        y = 5.9 - 1.55 * i
        words(c, 0.2, y + 0.3, kind, pos="right")
        words(c, 3.0, y + 0.82, text, pos="right", colour="mutedtext")
        split(c, 3.0, y, 8.6, 0.55, economy(key) / 100)
        words(c, 11.8, y + 0.28, f"{economy(key):.1f}\\%" if economy(key) < 99.99 else "100\\%", pos="right", colour=MASS)
    words(c, 3.0, 0.75, "in the product", pos="right", colour=MASS)
    words(c, 11.6, 0.75, "leaves", pos="left", colour=GONE)
    says(c, 13.2, 0.3, "computed from the formulas")
