"""O2, Chapter 3, fig:imi-error-books. Two mistakes with nitrogen and with the group that leaves, and the right drawing beside each."""

from _o2_03 import FULL, RIGHT, WRONG, card, ce, corner, cross, figure, frame, general, hook, lines, page, sign, step, tint, words

way = step("ethanal-and-propan-1-amine")
H = 3.1
ION = "[CH3:1][C:2]([H:4])=[N+:5]([H:7])[CH3:22]"
XY = {1: (-.5, .866), 2: (0, 0), 4: (-.5, -.866), 5: (1, 0), 7: (1.5, .866), 22: (1.5, -.866)}
CARBINOL = "[CH3:1][C:2]([H:4])([O:3][H:11])[N:5]([H:7])[CH3:22]"
CXY = {1: (-1, 0), 2: (0, 0), 3: (0, 1), 11: (.9, 1.4), 4: (0, -1), 5: (1, 0), 7: (1.25, -.97), 22: (1.94, .35)}


@figure("o2-03-error-nitrogen-books", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Two rows with a wrong drawing on the left and the right one on the right. Above left, struck out: a nitrogen atom with a double bond, a "
            "bond to H and a bond to R, and no charge. Above right: the same ion with a plus sign on nitrogen. Below left, struck out: the pair of "
            "nitrogen comes down and OH minus leaves a neutral molecule. Below right: the OH has taken a proton, and H2O leaves.")
def books(c):
    page(c, FULL, H)
    for y, h in ((4.25, 3.4), (0.15, 3.85)):
        card(c, 0.1, y, 6.55, y + h, WRONG, tint(WRONG, 0.96), 1.0)
        card(c, 6.9, y, 13.36, y + h, RIGHT, tint(RIGHT, 0.96), 1.0)
        cross(c, 0.5, y + h - 0.4)
        hook(c, 7.3, y + h - 0.4)
    y = 6.05
    general(c, ION, 0.95, y, XY, names={22: "R"}, bond=0.8, letters=(1,), charge={5: 0})
    general(c, ION, 7.75, y, XY, names={22: "R"}, bond=0.8, letters=(1,))
    lines(c, 4.95, y, ("four bonds at N,", "and no sign"), WRONG)
    lines(c, 11.75, y, ("four bonds at N,", "plus sign"), RIGHT)
    y = 1.95
    general(c, CARBINOL, 0.7, y, CXY, names={22: "R"}, bond=0.74, letters=(1,), pairs=(3, 5), arrows=(((5,), (2, 5)), ((2, 3), (3,))))
    sign(c, 3.95, y, "->", 0.7)
    words(c, 5.35, y + 0.35, ce("OH-"), WRONG)
    words(c, 5.35, y - 0.35, "leaves", WRONG)
    frame(c, way, 4, 7.5, y, bond=0.74, letters=(1,))
    sign(c, 10.75, y, "->", 0.7)
    words(c, 12.2, y + 0.35, ce("H2O"), RIGHT)
    words(c, 12.2, y - 0.35, "leaves", RIGHT)
    corner(c, 6.45, 3.9, "acid")
    corner(c, 13.25, 3.9, "acid")
