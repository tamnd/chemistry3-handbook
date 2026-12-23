"""A2, Chapter 5, fig:ifr-crowd-of-oh. Molecules of ethanol far apart, and in a crowd with hydrogen bonds. All places were chosen by hand."""

from _a2_05 import FULL, INFRARED, WIDTH, math, np, page, text

from chb.figlib import figure

H = 2.8
CARBON, OXYGEN = "#9CA3AF", "#BE123C"


def ethanol(c, at, way, side):
    """One molecule: the oxygen at `at`, its hydrogen in the direction `way` in degrees, the chain 109 degrees from it on one side."""
    o = np.array(at, float)
    d = lambda t: np.array([math.cos(math.radians(t)), math.sin(math.radians(t))])
    h, c1 = o + 0.42 * d(way), o + 0.5 * d(way + 109 * side)
    c2 = c1 + 0.5 * d(way + 109 * side - 70 * side)
    for p, q, w in ((o, h, 1.2), (o, c1, 1.6), (c1, c2, 1.6)):
        c.segment(p, q, width=w)
    for p, r, fill in ((c2, 0.2, CARBON), (c1, 0.2, CARBON), (o, 0.2, OXYGEN), (h, 0.12, "white")):
        c.circle(tuple(p), r, n=40, color="ink", fill=fill, width=0.7)
    return o, h


# the oxygen atoms of two rows, and by how many degrees each hydrogen misses its partner
ROWS = (((5.6, 4.9), (6.75, 5.75), (8.3, 5.2), (9.5, 5.95), (11.2, 5.35), (12.5, 6.2)), ((5.9, 2.3), (7.3, 3.0), (8.4, 2.2), (9.95, 2.75), (11.1, 2.0), (12.6, 2.6)))
MISS = ((6, -22, 10, 26, -8, 0), (-14, 8, 24, -6, 18, 0))


@figure("a2-05-crowd-of-oh", size=(FULL, H), kind="particles",
        alt="Left, three molecules of an alcohol far from one another. Right, twelve molecules in two rows, each with its hydrogen atom to the oxygen atom of the next one. The dashed lines between them are long and short, and some O-H point past their partner.")
def crowd(c):
    page(c, FULL, H)
    for at, way, side in (((1.2, 5.6), 20, 1), ((3.0, 3.9), 250, 1), ((1.1, 2.2), 330, -1)):
        ethanol(c, at, way, side)
    c.segment((4.35, 1.0), (4.35, 6.9), color="muted", width=0.6)
    for row, miss in zip(ROWS, MISS, strict=True):
        for k, (at, off) in enumerate(zip(row, miss, strict=True)):
            if k + 1 < len(row):
                to = np.array(row[k + 1]) - np.array(at)
                way = math.degrees(math.atan2(to[1], to[0])) + off
            else:
                way = -35
            up = 1 if k % 2 else -1
            o, h = ethanol(c, at, way, up)
            if k + 1 < len(row):
                q = np.array(row[k + 1], float)
                u = (q - h) / np.linalg.norm(q - h)
                c.segment(tuple(h + 0.15 * u), tuple(q - 0.23 * u), color=INFRARED, width=1.4, dash="dashed")
    text(c, 2.1, 0.45, "far apart", size="small")
    text(c, (4.35 + WIDTH) / 2, 0.45, "in a crowd", size="small")
