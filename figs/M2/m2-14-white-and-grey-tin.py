"""M2, Chapter 14, fig:flp-two-tins. White and grey tin in two cells that have their four atoms at the same shares of the edges. Edges: records 9008568 and
9012005 of the Crystallography Open Database; the cube of grey tin is cut into the slimmer cell with the side a/sqrt(2)."""

from _m2 import Scene
from _m2_14 import BOND, COLD, FULL, HOT, PALE, figure, math, np, page, say, tint

WHITE, GREY = (5.83146, 3.18129), (6.4912 / math.sqrt(2), 6.4912)
SITES = [(x, y, z) for x in (0, 1) for y in (0, 1) for z in (0, 1)] + [(0, 0.5, 0.25), (1, 0.5, 0.25), (0.5, 0.5, 0.5), (0.5, 0, 0.75), (0.5, 1, 0.75)]
K = 0.62                                                                 # centimetres for one angstrom
ROOM = [a * a * c / 4 for a, c in (WHITE, GREY)]
assert [round(v, 2) for v in ROOM] == [27.05, 34.19]


def cell(c, at, edges, near, ink):
    a, h = edges
    s = Scene(c, at=at, k=K, turn=24, tilt=12, cell=((a, 0, 0), (0, a, 0), (0, 0, h)))
    s.box(colour="muted", width=0.8)
    found = []
    for i, p in enumerate(SITES):
        for q in SITES[i + 1:]:
            d = float(np.linalg.norm((np.array(p) - np.array(q)) * (a, a, h)))
            if d < near:
                s.line(p, q, colour=BOND, width=2.6)
                found.append(round(100 * d))
    for p in SITES:
        s.ball(p, "Sn", r=0.36, show="none")
    s.paint()
    return set(found)


@figure("m2-14-white-and-grey-tin", size=(FULL, 2.9), kind="crystal",
        alt="Two cells of tin at one scale, each with four atoms in it. White tin has a wide, flat cell, 583 picometres wide and 318 high. Grey tin has a slim, high one, 459 wide and 649 high, "
            "with its atoms at the same shares of the edges. At the right two cubes show the room of one atom: 300 picometres wide for white tin and 325 for grey.")
def tins(c):
    page(c, FULL, 2.9)
    assert cell(c, (2.75, 3.9), WHITE, 3.1, HOT) == {302}
    assert cell(c, (7.6, 3.9), GREY, 3.0, COLD) == {281}
    say(c, 2.75, 0.95, "white tin", "583 pm wide, 318 pm high", color=HOT)
    say(c, 7.6, 0.95, "grey tin", "459 pm wide, 649 pm high", color=COLD)
    for y, v, ink, name in ((5.2, ROOM[0], HOT, "white: 300 pm"), (2.45, ROOM[1], COLD, "grey: 325 pm")):
        e = K * v ** (1 / 3)
        x, d = 11.45, 0.35
        p = [(x - e / 2, y - e / 2), (x + e / 2, y - e / 2), (x + e / 2, y + e / 2), (x - e / 2, y + e / 2)]
        c.polygon(p, color="ink", width=0.9, fill=tint(ink, 0.7))
        c.polygon([p[3], p[2], (p[2][0] + d, p[2][1] + d), (p[3][0] + d, p[3][1] + d)], color="ink", width=0.9, fill=tint(ink, 0.85))
        c.polygon([p[1], (p[1][0] + d, p[1][1] + d), (p[2][0] + d, p[2][1] + d), p[2]], color="ink", width=0.9, fill=tint(ink, 0.55))
        say(c, x + 0.1, y - e / 2 - 0.3, name, color=ink)
    say(c, 11.55, 0.55, "room of one atom", color=PALE)
