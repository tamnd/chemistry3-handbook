"""O2, Chapter 4, fig:gri-ylide. Two drawings of one ylide."""

from _o2 import page
from _o2_04 import rec, say

from chb.figlib import FULL, figure, molecules

H = 2.1


@figure("o2-04-ylide-two-drawings", size=(FULL, H), kind="structure",
        alt="Two drawings of methylidenetriphenylphosphane with a double-headed arrow between them. On the left the CH2 group has a lone pair and a minus, and phosphorus has a plus. On the right a double "
            "bond stands between them. Three rings of six carbon atoms sit on phosphorus each time.")
def ylide(c):
    page(c, FULL, H)
    a, b = rec("methylidenetriphenylphosphane-ylide"), rec("methylidenetriphenylphosphane")
    d = molecules.row(c, [a, "<->", b], (0.9, 2.95), gap=0.55, bond=0.72, letters=(1,))
    say(c, (d[0].box[0] + d[0].box[2]) / 2, 0.35, "for the arrows", "mutedtext")
    say(c, (d[1].box[0] + d[1].box[2]) / 2, 0.35, "for the length of the bond", "mutedtext")
