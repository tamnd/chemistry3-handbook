"""S15, Chapter 4, fig:kar-check-unknown-gas. Hydrogen and an unknown gas in equal bottles, with a ratio of 16."""

from _s15 import page, pocket_scale
from _s15_04 import HYDROGEN, RHO, bottle, words

from chb.figlib import FULL, figure

assert round(1.30 / 0.0813, 1) == 16.0 and abs(RHO["O2"] - 1.30) < 0.01


@figure("s15-04-check-unknown-gas", size=(0.85 * FULL, 1.95), kind="drawing",
        alt="Two equal bottles of one litre on two scales. Hydrogen: 0.0813 g. The other bottle has a question mark: 1.30 g.")
def unknown(c):
    page(c, 0.85 * FULL, 1.95)
    for x, t, name in ((3.3, "0.0813 g", "1 L of hydrogen"), (8.1, "1.30 g", "1 L of an unknown gas")):
        top = pocket_scale(c, x, 0.9, t)
        bottle(c, x, top, 1.9, 2.9, colour=HYDROGEN)
        words(c, x, 0.45, name)
    c.text((8.1, 2.75), "?", size="Large")
