"""O2, Chapter 7, fig:ald-cut-aldol. An aldol, cut between alpha and beta into its two partners."""

from _o2_07 import FULL, GIVE, TAKE, backward, chain, cutline, figure, page, roles, say

H = 1.95


@figure("o2-07-cut-the-aldol", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, 3-hydroxypentanal with the letters alpha and beta at the two carbon atoms next to CHO; a dashed line cuts the bond between them. The side with the OH is blue and the side with CHO is orange. Right of an open double arrow stand propanal in blue, the taker, and ethanal in orange, the giver.")
def draw(c):
    page(c, FULL, H)
    roles(c, 0.3, 4.65)
    _, at = chain(c, "C C C(O) | C C(=O)", 2.75, 2.5, 0.86)
    cutline(c, at, 3, 4, 0.75)
    say(c, at(3)[0], at(3)[1] - 0.48, r"$\beta$", TAKE)
    say(c, at(4)[0], at(4)[1] - 0.45, r"$\alpha$", GIVE)
    say(c, 2.75, 0.4, "3-hydroxypentanal")
    backward(c, (5.65, 2.5), 0.9)
    chain(c, "C C C(=O)", 8.5, 2.5, 0.86, "taker")
    say(c, 8.5, 0.4, "propanal")
    say(c, 10.3, 2.4, "+")
    chain(c, "C C(=O)", 11.8, 2.5, 0.86, "giver")
    say(c, 11.8, 0.4, "ethanal")
