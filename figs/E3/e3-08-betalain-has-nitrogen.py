"""E3, Chapter 8. The two red cores side by side."""

from _e3_08 import BACK, BEET, BETA, FORMS, FULL, RED, S, beta_places, draw, figure, page, words


@figure("e3-08-betalain-has-nitrogen", size=(FULL, 2.7), aspect="auto", kind="structure",
        alt="Left, the core of an anthocyanin: three rings, with a charged oxygen atom inside the middle ring. Right, the core "
             "of the red of the beetroot: a ring system with a charged nitrogen atom, an open bridge of two carbon atoms, and a "
             "second ring with a nitrogen atom. The two charged atoms are marked.")
def betalain_has_nitrogen(c):
    page(c, FULL, 2.7)
    red = FORMS["red"].replace("[O:17][CH3:22]", "[OH:17]")
    xy = {**S}
    _, at = draw(c, red, xy, 3.35 + 0.5 * 0.864, 3.7 - 0.5 * 2.0, bond=0.5)
    c.circle(at(8), 0.36, fill="#FDE68A", color=None, layer=BACK)
    xy = beta_places()
    _, at = draw(c, BETA, xy, 8.0 + 0.46 * xy[1][0], 3.75 + 0.46 * xy[1][1], bond=0.46)
    c.circle(at(7), 0.36, fill="#FDE68A", color=None, layer=BACK)
    words(c, 3.2, 0.5, "anthocyanin", color=RED)
    words(c, 9.9, 0.5, "betalain", color=BEET)
