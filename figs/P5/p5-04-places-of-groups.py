"""P5, Chapter 4, fig:shk-places. The map of the places of groups, with the reason under each field."""

from _p5_04 import (
    FULL,
    GREY,
    JUMP,
    SHAKE,
    TURN,
    Frame,
    across,
    figure,
    page,
    say,
    says,
    tint,
)

H = 2.3


@figure("p5-04-places-of-groups", size=(FULL, H), kind="map",
        alt="A map over the axis of the wavenumber from 500 to 4000. Below 1500 lies a wide grey field: C-C, C-O, C-N and all bends, where the bonds are alike and all swing together. From 1650 to 1820 lies C=O, a stiff double spring. From 2100 to 2260 lie the triple bonds, the stiffest springs. From 2850 to 3650 lie C-H, N-H and O-H, a light atom on a heavy one.")
def draw(c):
    page(c, FULL, H)
    f = Frame(c, (500, 4000), (0, 4.4), (0.5, 1.25, 12.9, 5.6))
    across(c, f, (500, 1000, 1500, 2000, 2500, 3000, 3500, 4000), "wavenumber, cm⁻¹")

    def field(a, b, words, colour, low=0.05, high=2.3):
        p, q = f(a, low), f(b, high)
        c.polygon([(p[0], p[1]), (q[0], p[1]), (q[0], q[1]), (p[0], q[1])], color=colour, width=0.9, fill=tint(colour, 0.82))
        if words:
            say(c, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, words, pos="center", size="normalsize")

    field(500, 1500, "C-C, C-O, C-N, bends", GREY)
    field(1650, 1820, "", JUMP)
    field(2100, 2260, "", TURN)
    field(2850, 3100, "C-H", SHAKE)
    field(3200, 3660, "N-H, O-H", SHAKE)
    why = ((1000, 0, ("alike in mass", "and spring:", "all swing together"), GREY, ""), (1735, 0, ("a stiff", "double", "spring"), JUMP, "C=O"),
           (2180, 0, ("the stiffest", "springs", "of all"), TURN, "C≡N, C≡C"), (3255, 0, ("a light atom", "on a heavy one", ""), SHAKE, ""))
    for x, _, lines, colour, name in why:
        if name:
            say(c, *(f(x, 2.3) + (0, 0.25)), name, pos="center", size="normalsize")
        for k, words in enumerate(lines):
            if words:
                say(c, *(f(x, 4.1) - (0, 0.42 * k)), words, pos="center", color=colour)
    says(c, 0.5, 0.2, "drawn after the tables of ranges", pos="right")
