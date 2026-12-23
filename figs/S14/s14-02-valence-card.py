"""S14, Chapter 2, fig:giv-valence-card. Magnesium chloride with charges and with valences."""

from _s14_02 import MARK, MINUS, PLUS, STRUT, page, tint

from chb.figlib import figure


@figure("s14-02-valence-card", size=(4.75, 1.7), kind="drawing",
        alt="Two cards. The card with charges has the ions magnesium 2 plus and chloride minus, and the sum 1 times plus 2 and 2 times minus 1 is zero. "
            "The card with valences has the formula MgCl2 with II over Mg and I over Cl, and 1 times 2 is 2 times 1.")
def valence_card(c):
    page(c, 4.75, 1.7)
    for x, colour, words in ((0.1, "#0F6868", "with charges"), (6.15, "#6B7280", "with valences")):
        c.rounded_rect(x, 0.15, x + 5.8, 4.15, 0.12, color=colour, width=1.1, fill=tint(colour, 0.94))
        c.text((x + 2.9, 3.68), STRUT + words, color=MARK)
    c.label((1.9, 2.4), r"\mathrm{Mg^{2+}}", pos="center", size="Large", color=PLUS)
    c.label((4.2, 2.4), r"\mathrm{Cl^{-}}", pos="center", size="Large", color=MINUS)
    c.label((3.0, 0.85), r"1\times(+2)+2\times(-1)=0", pos="center")
    c.label((9.05, 2.15), r"\overset{\mathrm{II}}{\mathrm{Mg}}\,\overset{\mathrm{I}}{\mathrm{Cl}}{}_{2}", pos="center", size="Large")
    c.label((9.05, 0.85), r"1\times 2=2\times 1", pos="center")
