"""O2, Chapter 4, fig:gri-check-rich. Five bonds to mark."""

from _o2 import page
from _o2_04 import say, tag

from chb.figlib import FULL, elements, figure

H = 1.05
BONDS = (("F", 3.98), ("Zn", 1.65), ("N", 3.04), ("Li", 0.98), ("S", 2.58))


@figure("o2-04-check-rich-or-poor", size=(FULL, H), kind="drawing",
        alt="Five bonds with the electronegativity under each atom. A: carbon 2.55 and fluorine 3.98. B: carbon and zinc 1.65. C: carbon and nitrogen 3.04. D: carbon and lithium "
            "0.98. E: carbon and sulfur 2.58.")
def check(c):
    page(c, FULL, H)
    for k, (partner, value) in enumerate(BONDS):
        x, y = 0.62 + 2.66 * k, 1.35
        tag(c, "ABCDE"[k], x - 0.35, 2.25)
        c.segment((x + 0.24, y), (x + 1.16, y), color="ink", width=1.1)
        c.label((x, y), r"\mathrm{C}", pos="center", color="ink")
        c.label((x + 1.42, y), rf"\mathrm{{{partner}}}", pos="center", color=elements.word_colour(partner))
        say(c, x, 0.7, "2.55", "mutedtext")
        say(c, x + 1.42, 0.7, f"{value:.2f}", "mutedtext")
