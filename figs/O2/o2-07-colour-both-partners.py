"""O2, Chapter 7, fig:ald-colours. Three aldols with the carbon atoms of the taker in blue and those of the giver in orange."""

from _o2_07 import FULL, chain, figure, molecules, page, roles, say

H = 3.0
ROWS = [("C C(=O)", "C C(=O)", "C C(O) | C C(=O)", "ethanal and ethanal"),
        ("C C C(=O)", "C C C(=O)", "C C C(O) | C(C) C(=O)", "propanal and propanal"),
        ("C C(C) C(=O)", "C C(=O)", "C C(C) C(O) | C C(=O)", "2-methylpropanal and ethanal")]


@figure("o2-07-colour-both-partners", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three rows. In each row a taker in blue and a giver in orange stand left of an arrow, and their aldol stands right of it with the blue carbon atoms left and the orange ones right. A thick line is the new bond. "
            "Ethanal and ethanal give 3-hydroxybutanal. Propanal and propanal give 3-hydroxy-2-methylpentanal, with the methyl branch on an orange carbon atom. 2-Methylpropanal as taker and ethanal as giver give 3-hydroxy-4-methylpentanal.")
def colours(c):
    page(c, FULL, H)
    roles(c, 0.3, 7.35)
    for k, (taker, giver, aldol, words) in enumerate(ROWS):
        y = 6.0 - 2.28 * k
        chain(c, taker, 1.6, y, 0.7, "taker")
        say(c, 3.35, y, "+")
        chain(c, giver, 4.9, y, 0.7, "giver")
        molecules.reaction_arrow(c, (6.6, y), "<=>", 0.9)
        chain(c, aldol, 10.3, y, 0.7)
        say(c, 4.75, y - 1.08, words, "mutedtext")
