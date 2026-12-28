"""E3, Chapter 7, fig:oil-stick. A peroxyl radical takes the hydrogen atom of the working part of vitamin E."""

from _e3_07 import FULL, GUARD, H, INK, MARK, atom, bond, draw, figure, half, letter, lines, page, spin, words


XY = {1: (-2 * H, -1.0), 2: (-H, -0.5), 3: (-H, 0.5), 4: (0, 1), 5: (H, 0.5), 6: (H, -0.5), 7: (0, -1), 8: (2 * H, 1), 9: (3 * H, 0.5), 10: (3 * H, -0.5),
      11: (2 * H, -1), 12: (-2 * H, 1), 13: (0, 2), 14: (0, -2), 15: (3 * H + 0.5, 0.5 + H), 16: (3 * H + 1, 0.5)}
RING = "[c:2]1[c:3]([CH3:12])[c:4]([CH3:13])[c:5]2[O:8][C:9]([CH3:15])([CH3:16])[CH2:10][CH2:11][c:6]2[c:7]1[CH3:14]"


@figure("e3-07-stick-in-the-wheel", size=(FULL, 3.15), aspect="auto", kind="mechanism",
        alt="Above, a peroxyl radical beside the O-H group of vitamin E, which sits on a benzene ring with a second ring and three "
            "CH3 groups. Three half-headed arrows show how the hydrogen atom moves. Below, a hydroperoxide and the quiet radical, "
            "whose single electron is on the oxygen atom.")
def stick(c):
    page(c, FULL, 3.15)
    size = 0.62
    for y in (6.0, 1.95):
        at = draw(c, "[CH3:1]" + RING, XY, 6.1, y - size, bond=size)[1]
        letter(c, at(1), "O")
        p = at(16)
        c.circle((p[0] + 0.12, p[1]), 0.2, fill="white", color=None, layer=MARK)
        words(c, p[0] + 0.15, p[1], "R′")
    y = 6.0 - size
    atom(c, 5.1, y, "H")
    bond(c, (5.1, y), (6.1, y), 1, 0.22)
    atom(c, 3.2, y, "ROO")
    spin(c, 3.67, y)
    half(c, (3.8, y + 0.12), (4.4, y + 0.12), 0.3)
    half(c, (5.5, y + 0.1), (4.6, y + 0.12), -0.36)
    half(c, (5.65, y - 0.1), (6.05, y - 0.26), -0.2)
    c.arrow((7.3, 3.9), (7.3, 3.3), color=INK)
    y = 1.95 - size
    atom(c, 3.4, y, "ROOH")
    spin(c, 5.82, y, 0.08)
    lines(c, 11.7, 2.3, ("a quiet radical:", "it waits for", "a second ROO•"), color=GUARD)
    lines(c, 11.7, 6.2, ("the working part", "of vitamin E"), color=GUARD)
    words(c, 3.4, y + 0.75, "a hydroperoxide", color="mutedtext")
    words(c, 3.3, 6.0 + 0.1, "from the wheel", color="mutedtext")
