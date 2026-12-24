"""O2, Chapter 2, fig:add-problem-hidden. Four rings with oxygen."""

from _o2_02 import FULL, card, figure, page, ring, sk, tag

H = 3.2
RINGS = (("A", "beta-d-fructopyranose", 0), ("B", "methyl-beta-d-glucoside", 0), ("C", "beta-d-ribofuranose", 0), ("D", "1-4-dioxane", 0))


@figure("o2-02-problem-hidden", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four rings with the letters A to D. A: a ring of six with one oxygen atom, four OH groups and a CH2OH group. One carbon atom has bonds to the ring oxygen atom, an OH group and "
            "the CH2OH group. B: a ring of six with one oxygen atom, three OH groups, a CH2OH group and an OCH3 group beside the ring oxygen atom. C: a ring of five with one oxygen "
            "atom, three OH groups and a CH2OH group. D: a ring of six with two oxygen atoms opposite to each other and no other group.")
def hidden(c):
    page(c, FULL, H)
    for k, (letter, name, turn) in enumerate(RINGS):
        x0, y0 = 0.05 + 6.75 * (k % 2), 4.1 if k < 2 else 0.05
        card(c, x0, y0, x0 + 6.6, y0 + 3.9)
        tag(c, x0 + 0.42, y0 + 3.48, letter)
        sk(c, name, x0 + 3.4, y0 + 1.95, bond=0.75, turn=turn)
