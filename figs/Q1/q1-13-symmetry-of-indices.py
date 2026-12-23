"""Q1, Chapter 13, fig:scf-symmetry-of-indices. Three exchanges that leave a push as it is."""
from _q1_13 import FULL, GAIN, KINETIC, ONE, card, lines, page, tint

from chb.figlib import figure


@figure("q1-13-symmetry-of-indices", size=(FULL, 2.3), kind="drawing",
        alt="The four names of one push at the corners of a rectangle: one two bar one one, two one bar one one, one one bar one two, one one bar two one. "
            "Blue arrows on the upper side exchange the two letters before the bar, green arrows on the lower side those behind it, and red arrows at the sides exchange the two pairs.")
def names(c):
    page(c, FULL, 2.3)
    at = {"(12|11)": (3.6, 4.6), "(21|11)": (9.85, 4.6), "(11|12)": (3.6, 1.25), "(11|21)": (9.85, 1.25)}
    for name, (x, y) in at.items():
        card(c, x - 1.0, y - 0.45, x + 1.0, y + 0.45, color="ink", fill=tint("#0F6868", 0.9))
        c.label((x, y), name, pos="center", size="normalsize")
    for y, words, colour in ((4.6, "inside the left pair", ONE), (1.25, "inside the right pair", GAIN)):
        c.path([(4.75, y), (8.7, y)], color=colour, width=1.4, arrow="<->")
        c.text((6.72, y), words, pos="above", color=colour, gap=3)
    for x in (3.6, 9.85):
        c.path([(x, 4.0), (x, 1.85)], color=KINETIC, width=1.4, arrow="<->")
    lines(c, 6.72, 3.1, "the two pairs", "as a whole", color=KINETIC)
    c.path([(5.35, 2.9), (3.8, 2.9)], color=KINETIC, width=0.7)
    c.path([(8.1, 2.9), (9.65, 2.9)], color=KINETIC, width=0.7)
