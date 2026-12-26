"""O2, Chapter 7, fig:ald-answer-cinnamon. Cinnamaldehyde, cut through its C=C."""

from _o2_07 import FULL, GIVE, TAKE, backward, band, chain, cutline, figure, page, phenyl, roles, say

H = 1.95


@figure("o2-07-answer-smell-of-cinnamon", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, cinnamaldehyde with a dashed line through its C=C bond. The benzene ring and the carbon atom next to it, beta, are blue; the other two carbon atoms, alpha and CHO, are orange. Right of an open double arrow stand benzaldehyde in blue, the taker, and ethanal in orange, the giver.")
def draw(c):
    page(c, FULL, H)
    roles(c, 0.3, 4.65)
    _, at = phenyl(c, 1.35, 2.2, 0.8, 3, TAKE)
    band(c, [at(8), at(9)], GIVE, 0.25)
    cutline(c, at, 7, 8, 0.7)
    say(c, at(7)[0], at(7)[1] + 0.45, r"$\beta$", TAKE)
    say(c, at(8)[0], at(8)[1] - 0.45, r"$\alpha$", GIVE)
    say(c, 2.6, 0.4, "cinnamaldehyde")
    backward(c, (5.65, 2.4), 0.9)
    phenyl(c, 8.0, 2.2, 0.8, 1, TAKE)
    say(c, 8.5, 0.4, "benzaldehyde")
    say(c, 10.35, 2.4, "+")
    chain(c, "C C(=O)", 11.8, 2.5, 0.84, "giver")
    say(c, 11.8, 0.4, "ethanal")
