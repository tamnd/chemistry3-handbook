"""M2, Chapter 14, fig:flp-zirconias. The three forms of zirconia at one scale, only the zirconium drawn. Edges: records 2300296, 2300612 and 2101234 of the
Crystallography Open Database. The tetragonal cell is drawn as the larger one with the side a * sqrt(2), so that all three hold four units."""

from _m2 import CUBE, FCC, Scene
from _m2_14 import COLD, FULL, HOT, SECOND, figure, math, np, page, say

BETA = math.radians(99.215)
MONO = ((5.1477, 0, 0), (0, 5.2096, 0), (5.3164 * math.cos(BETA), 0, 5.3164 * math.sin(BETA)))
SIDE = 3.5961 * math.sqrt(2)
TETRA = ((SIDE, 0, 0), (0, SIDE, 0), (0, 0, 5.177))
CUBIC = tuple(tuple(5.14335 * v for v in row) for row in CUBE)
LOW = ((0, 0, 0), (0.4494, 0.5, 0.0818), (0.4494, 0.9202, 0.5818), (0, 0.4202, 0.5))     # zirconium of record 2300296, counted from the first atom
ROOM = [abs(float(np.linalg.det(np.array(cell)))) / 4 for cell in (MONO, TETRA, CUBIC)]
assert [round(v, 1) for v in ROOM] == [35.2, 33.5, 34.0]


def cell(c, at, edges, sites):
    s = Scene(c, at=at, k=0.52, turn=17, tilt=11, cell=edges)
    s.box(colour="ink", width=0.9)
    for p in sites:
        for t in np.ndindex(2, 2, 2):
            q = np.array(p) + t
            if q.max() < 1.001:
                s.ball(tuple(q), "Zr", r=0.42, show="none")
    s.paint()


@figure("m2-14-three-forms-of-zirconia", size=(FULL, 2.7), kind="crystal",
        alt="Three cells of zirconia at one scale, from cold to hot. The cold one leans to the side by nine degrees, and its atoms have left the middles of the faces. The middle one is a box a little higher than wide. "
            "The hot one is a cube. The room of one unit is 35.2, 33.5 and 34.0 million cubic picometres.")
def zirconias(c):
    page(c, FULL, 2.7)
    for x, edges, sites, ink, name, shape, v in ((2.35, MONO, LOW, COLD, "below 1170 °C", "a leaning box", ROOM[0]), (6.75, TETRA, FCC, SECOND, "up to 2370 °C", "a box, a little high", ROOM[1]),
                                                 (11.15, CUBIC, FCC, HOT, "above", "a cube", ROOM[2])):
        cell(c, (x, 3.95), edges, sites)
        say(c, x, 6.45, name, color=ink)
        say(c, x, 1.3, shape)
        say(c, x, 0.65, rf"{v:.1f} $\times$ 10$^6$ pm$^3$ a unit")
