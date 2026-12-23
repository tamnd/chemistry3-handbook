"""O2, Chapter 3, fig:imi-one-less. The iminium ion of acetone with propan-1-amine and the one with morpholine."""
# acetone is the ketone of both sides, and no other ketone is named here on purpose

from _o2_03 import FULL, IN, card, figure, general, page, ring, step, words

way = step("iminium-of-acetone-and-morpholine-loses-a-proton")
H = 2.2
LEFT = "[CH3:3][C:2]([CH3:1])=[N+:5]([H:7])[CH3:22]"
RIGHT = "[CH3:3][C:2]([CH3:1])=[N+:5]1[CH2:6][CH2:7][O:8][CH2:9][CH2:10]1"
HEX = {5: (1, 0), 6: (1.5, .866), 7: (2.5, .866), 8: (3, 0), 9: (2.5, -.866), 10: (1.5, -.866)}
CORE = {3: (-.5, .866), 2: (0, 0), 1: (-.5, -.866)}


@figure("o2-03-one-hydrogen-less", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two iminium ions of acetone. Left: nitrogen has a plus sign, a double bond to carbon, a bond to R and a bond to a hydrogen atom, which "
            "has a dashed ring. Right: nitrogen has a plus sign and a double bond to carbon, and its two other bonds go into the ring of morpholine. "
            "It has no hydrogen atom.")
def one_less(c):
    assert way.states
    page(c, FULL, H)
    card(c, 0.1, 0.1, 6.55, 5.45)
    card(c, 6.9, 0.1, 13.36, 5.45)
    words(c, 3.32, 5.05, "from a primary amine")
    words(c, 10.13, 5.05, "from a secondary amine")
    _, at = general(c, LEFT, 3.0, 2.85, CORE | {5: (1, 0), 7: (1.5, .866), 22: (1.5, -.866)}, names={22: "R"}, bond=0.95, letters=(1, 3), middle=True)
    ring(c, at(7), IN, 0.26, dash="dashed")
    general(c, RIGHT, 10.1, 2.85, CORE | HEX, bond=0.95, letters=(1, 3), middle=True)
    words(c, 3.32, 0.55, "one hydrogen atom left to lose", IN)
    words(c, 10.13, 0.55, "no hydrogen atom on nitrogen", "accent")
