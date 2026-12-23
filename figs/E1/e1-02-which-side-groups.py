"""E1, Chapter 2, fig:hai-side-groups. The three side groups of keratin that this chapter needs, each on its piece of chain."""

from _e1 import MINUS, PLUS, page
from _e1_02 import STRUT, SULFUR, tint

from chb.figlib import FILL, FULL, figure


@figure("e1-02-which-side-groups", size=(FULL, 1.6), kind="structure",
        alt="Three cards. A plus group: the end of lysine, NH3 with a plus. A minus group: the end of glutamic acid, COO with a minus, 12 to 15 of 100. "
            "A sulfur group: SH of cysteine, 14 to 18 of 100.")
def side_groups(c):
    page(c, FULL, 1.6)
    for k, (name, formula, colour, one, two) in enumerate((("lysine", r"\mathrm{-(CH_2)_4-NH_3^+}", PLUS, "a plus", "no number given"),
                                                          ("glutamic acid", r"\mathrm{-(CH_2)_2-COO^-}", MINUS, "a minus", "12 to 15 of 100"),
                                                          ("cysteine", r"\mathrm{-CH_2-SH}", SULFUR, "sulfur, no charge", "14 to 18 of 100"))):
        x = 0.1 + 4.45 * k
        c.rounded_rect(x, 0.15, x + 4.2, 3.85, 0.15, color=colour, width=1.1, fill=tint(colour, 0.93), layer=FILL)
        c.text((x + 2.1, 3.4), STRUT + name, color=colour)
        c.label((x + 2.1, 2.45), formula, pos="center")
        c.text((x + 2.1, 1.35), STRUT + one)
        c.text((x + 2.1, 0.7), STRUT + two, color="mutedtext")
