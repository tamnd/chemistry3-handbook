"""M1, Chapter 12, fig:rop-open-the-ring. One ring of lactide opens at the end of a chain, in three pictures. The still picture of interactive/open-the-ring."""

from _m1_12 import FULL, GREY, HEXAGON, LACTIDE, ONE, TWO, draw, drops, figure, lines, math, page, patch, push, tag

H = math.sqrt(3) / 2
RING = {**HEXAGON, 8: (-2.55, -0.75), 12: (-3.0, 0.2), 13: (-3.35, -1.35)}
MIDDLE = {**HEXAGON, 7: (-1.21, 1.44), 8: (-1.85, 0.33), 12: (-2.19, 1.27), 13: (-2.55, -0.4)}
ORDER = (13, 8, 1, 6, 5, 4, 3, 2, 12)
OPEN = {k: (H * n, 0.5 * (n % 2)) for n, k in enumerate(ORDER)}
OPEN |= {7: (2 * H, -1), 11: (3 * H, 1.5), 10: (5 * H, 1.5), 9: (6 * H, -1)}
FIRST = LACTIDE + ".[CH3:13][O:8][CH3:12]"
SECOND = "[C:1]1([O:7][CH3:12])([O:8][CH3:13])[O:2][CH:3]([CH3:9])[C:4](=[O:10])[O:5][CH:6]1[CH3:11]"
THIRD = "[C:1](=[O:7])([O:8][CH3:13])[CH:6]([CH3:11])[O:5][C:4](=[O:10])[CH:3]([CH3:9])[O:2][CH3:12]"


@figure("m1-12-open-the-ring", size=(FULL, 1.85), kind="mechanism",
        alt="Three pictures. First, a ring of lactide, whose C=O group is held by a metal M, and the oxygen atom at the end of the chain R beside it; curved arrows go from this oxygen atom to the carbon atom and from the double bond to its oxygen atom. Second, the carbon atom has four single bonds; curved arrows make the C=O group again and break the bond to the oxygen atom of the ring. Third, an open chain with R at one end and M on the oxygen atom at the other end.")
def f(c):
    page(c, FULL, 1.85)
    b, y = 0.55, 2.6
    for smiles, xy, x, pairs in ((FIRST, RING, 2.05, (8,)), (SECOND, MIDDLE, 6.35, (7,)), (THIRD, OPEN, 9.72, ())):
        def at(k, xy=xy, x=x):
            return x + b * (xy[k][0] - xy[1][0]), y + b * (0.5 if xy is not OPEN else 0) + b * (xy[k][1] - xy[1][1])
        patch(c, at(8), ONE)
        patch(c, at(2), TWO)
        d, _ = draw(c, smiles, xy, *at(1), bond=b, pairs=pairs)
        tag(c, at(12), r"\textbf{M}", GREY)
        tag(c, at(13), "R")
        if xy is RING:
            drops(c, at(12), at(7))
            push(c, d, ((8,), (1, 8)), ((1, 7), (7,)))
        if xy is MIDDLE:
            drops(c, at(12), at(8))
            push(c, d, ((7,), (1, 7)), ((1, 2), (2,)))
    c.arrow((3.45, y), (4.15, y), color="ink", width=1.3)
    c.arrow((7.75, y), (8.45, y), color="ink", width=1.3)
    for x, t in ((1.9, ["the oxygen atom", "of the end attacks"]), (6.5, ["four single bonds", "for a moment"]), (11.3, ["the ring is open, and", "M sits at the new end"])):
        lines(c, x, 0.5, t, GREY)
