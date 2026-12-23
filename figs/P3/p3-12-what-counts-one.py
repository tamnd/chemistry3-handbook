"""P3, Chapter 12, fig:ext-what-counts-one. The activity of eight things."""

from _p3_12 import BAD, GIBBS, page, tint, words

from chb.figlib import FULL, figure

COLOURS = "real"
CASES = (("copper", "pure solid", "1", 0), ("ice", "pure solid", "1", 0), ("liquid water", "pure liquid", "1", 0),
         ("water, thin solution", "nearly pure", "0.998", 1), ("water in sea water", "nearly pure", "0.98", 1),
         ("copper in bronze", "a mixture", "not 1", 2), ("a gas", "in bar", "$p/p^\\circ$", 2), ("a dissolved substance", "in mol/L", "$c/c^\\circ$", 2))


@figure("p3-12-what-counts-one", size=(FULL, 2.5), kind="drawing",
        alt="Eight cards in two rows. Copper, ice and liquid water count as 1. The water in a thin solution counts as 0.998, and the water in sea water "
            "as 0.98. Copper in bronze is not 1. A gas counts as its pressure over 1 bar, and a dissolved substance as its concentration "
            "over 1 mol/L.")
def counts(c):
    page(c, FULL, 2.5)
    wide, high = 3.1, 2.75
    for k, (name, why, value, kind) in enumerate(CASES):
        x, y = 0.25 + (wide + 0.18) * (k % 4), 3.3 - 3.0 * (k // 4)
        colour = (GIBBS, GIBBS, "muted")[kind]
        c.rounded_rect(x, y, x + wide, y + high, 0.12, color=colour, width=0.9, fill=tint(GIBBS, (0.8, 0.93)[kind]) if kind < 2 else "white")
        words(c, (x + wide / 2, y + 2.25), name)
        c.text((x + wide / 2, y + 1.3), value, size="Large", color=BAD if value == "not 1" else GIBBS)
        words(c, (x + wide / 2, y + 0.45), why, color="mutedtext")
