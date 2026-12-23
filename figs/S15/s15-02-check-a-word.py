"""S15, Chapter 2, fig:doz-check-a-word. Four sentences, of which two use the mole as a number."""

from _s15 import page

from chb.figlib import figure, tint

SIZE = (5.0, 1.75)
SAID = (("a", "In this glass there is a mole of water molecules."), ("b", "A mole is 18 grams."), ("c", "A mole always fills a small spoon."),
        ("d", "Two moles of atoms are 12 × 10²³ atoms."))
assert round(2 * 6.022) == 12


@figure("s15-02-check-a-word", size=SIZE, kind="drawing",
        alt="Four cards. (a) In this glass there is a mole of water molecules. (b) A mole is 18 grams. (c) A mole always fills a small spoon. (d) Two moles of atoms are 12 times ten "
            "to the 23 atoms.")
def cards(c):
    page(c, *SIZE)
    for k, (a, t) in enumerate(SAID):
        y = 3.85 - 1.07 * k
        c.rounded_rect(0.1, y - 0.42, 12.6, y + 0.42, 0.1, color="muted", width=0.8, fill="white")
        c.circle((0.65, y), 0.27, width=0.7, fill=tint("#0F6868", 0.85))
        c.text((0.65, y), a, pos="center")
        c.text((1.25, y), r"\strut " + t, pos="right", gap=0)
