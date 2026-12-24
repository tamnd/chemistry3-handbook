"""O2, Chapter 3, fig:imi-which-atom. The oxygen atom of the water was in C=O, and the two hydrogen atoms stand for the two on nitrogen."""

from _o2_03 import FULL, IN, OUT, figure, general, mark, page, ring, sign, words

H = 1.75
ALD = "[CH3:1][C:2]([H:4])=[O:3]"
IMINE = "[CH3:1][C:2]([H:4])=[N:5][CH3:22]"


@figure("o2-03-which-atom-goes-out", size=(FULL, H), aspect="auto", kind="structure",
        alt="Ethanal and the amine R-NH2 in balance with the imine and water. A brown spot lies behind the oxygen atom of ethanal and behind the one "
            "of water. Dashed rings are around the two hydrogen atoms on nitrogen, and around the two hydrogen atoms of water. No hydrogen atom is "
            "left on nitrogen in the imine.")
def which_atom(c):
    page(c, FULL, H)
    y = 2.55
    _, at = general(c, ALD, 0.5, y, {1: (-.866, -.5), 2: (0, 0), 3: (0, 1), 4: (.866, -.5)}, pairs=(3,), bond=0.85, letters=(1,))
    mark(c, at(3), OUT, 0.28)
    words(c, 2.65, y, "$+$")
    _, at = general(c, "[H:6][N:5]([H:7])[CH3:22]", 3.3, y, {5: (0, 0), 6: (-.5, .866), 7: (-.5, -.866), 22: (1, 0)}, names={22: "R"}, pairs=(5,), bond=0.85)
    for n in (6, 7):
        ring(c, at(n), IN, 0.24, dash="dashed")
    sign(c, 5.75, y, "<=>", 0.9)
    general(c, IMINE, 6.7, y, {1: (-.5, .866), 2: (0, 0), 4: (-.5, -.866), 5: (1, 0), 22: (1.5, -.866)}, names={22: "R"}, pairs=(5,), bond=0.85, letters=(1,))
    words(c, 9.6, y, "$+$")
    _, at = general(c, "[H:6][O:3][H:7]", 10.4, y, {3: (0, 0), 6: (-.79, -.61), 7: (.79, -.61)}, pairs=(3,), bond=0.95)
    mark(c, at(3), OUT, 0.28)
    for n in (6, 7):
        ring(c, at(n), IN, 0.24, dash="dashed")
    words(c, 0.3, 0.35, "brown: the oxygen atom of the C=O group", OUT, "right")
    words(c, 13.2, 0.35, "dashed: two hydrogen atoms that nitrogen pays", IN, "left")
