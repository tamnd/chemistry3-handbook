"""O1, Chapter 13, fig:oxy-glue. Resin with a ring at each end, hardener with two groups NH2, and the net that they make."""

from _o1_13 import IN, arrow, np, page, words

from chb.figlib import FULL, figure

COLOURS = "real"
H = 2.7
RESIN, HARD, RED = "#C98A2B", IN, "#C8102E"


def triangle(c, x, y, deg, colour=RED):
    t = np.radians(deg + np.array([0, 120, 240]))
    c.polygon([(x + 0.17 * np.cos(a), y + 0.17 * np.sin(a)) for a in t], fill="white", color=colour, width=1.4)


def chain(c, p, q, left=True, right=True):
    """A molecule of resin from p to q, a soft wave, with a ring at each end that is still closed."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    n = np.array([-d[1], d[0]]) / np.hypot(*d)
    s = np.linspace(0, 1, 40)
    pts = p + s[:, None] * d + 0.07 * np.sin(3 * 2 * np.pi * s)[:, None] * n
    c.polyline([tuple(v) for v in pts], color=RESIN, width=2.2)
    deg = np.degrees(np.arctan2(d[1], d[0]))
    if left:
        triangle(c, *(p - 0.12 * d / np.hypot(*d)), deg)
    if right:
        triangle(c, *(q + 0.12 * d / np.hypot(*d)), deg + 180)


def knot(c, x, y, text=""):
    c.circle((x, y), 0.17, fill=HARD, color="white", width=0.6)
    if text:
        words(c, x, y, text, "white")


@figure("o1-13-glue-of-two-tubes", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left: in tube 1 three wavy chains with a small ring of three at each end. In tube 2 short molecules with two blue knots, the groups NH2. Right: a net. Each blue knot holds up to "
            "two chains, and at the edge two rings are still closed.")
def glue(c):
    page(c, FULL, H)
    c.rounded_rect(0.2, 3.75, 4.5, 6.0, 0.25, color="muted", width=0.9)
    c.rounded_rect(0.2, 0.75, 4.5, 2.5, 0.25, color="muted", width=0.9)
    words(c, 2.35, 6.35, "tube 1: resin")
    words(c, 2.35, 2.85, "tube 2: hardener")
    for x0, x1, y in ((0.75, 3.0, 5.5), (1.6, 3.95, 4.9), (0.7, 3.1, 4.25)):
        chain(c, (x0, y), (x1, y + 0.05))
    for x, y in ((0.8, 1.95), (2.7, 2.05), (1.7, 1.25), (3.3, 1.2)):
        c.segment((x, y), (x + 0.8, y), color="ink", width=1.6)
        knot(c, x, y)
        knot(c, x + 0.8, y)
    arrow(c, (4.85, 3.35), (6.1, 3.35))
    words(c, 5.47, 3.7, "mixed")
    # the net: hardeners at six places, chains between them
    ends = [((7.3, 5.3), (7.3, 4.5)), ((9.7, 5.55), (10.4, 5.2)), ((12.6, 5.35), (12.5, 4.55)), ((7.2, 2.3), (7.6, 1.6)), ((9.9, 2.95), (9.9, 2.15)), ((12.4, 2.4), (12.3, 1.6))]
    links = [((0, 0), (1, 0)), ((1, 1), (2, 0)), ((0, 1), (3, 0)), ((0, 1), (4, 0)), ((1, 0), (4, 0)), ((2, 1), (5, 0)), ((3, 1), (4, 1)), ((4, 1), (5, 1)), ((1, 1), (5, 0)), ((2, 1), (4, 0))]
    use = {}
    for a, b in links[:-1]:
        for k in (a, b):
            use[k] = use.get(k, 0) + 1
        p, q = np.asarray(ends[a[0]][a[1]]), np.asarray(ends[b[0]][b[1]])
        chain(c, p, q, False, False)
    assert max(use.values()) <= 2, use                    # each NH2 opens at most two rings
    for p, q in ends:
        c.segment(p, q, color="ink", width=1.6)
    chain(c, ends[2][0], (13.1, 5.95), False, True)
    chain(c, ends[3][1], (8.6, 1.0), False, True)
    for p, q in ends:
        knot(c, *p)
        knot(c, *q)
    words(c, 9.8, 6.35, "a net, nearly finished")
    words(c, 8.95, 0.85, "a ring that is still free", RED, "right")
    triangle(c, 0.75, 0.3, 90)
    words(c, 1.05, 0.28, "ring of three", RED, "right")
    knot(c, 3.35, 0.28)
    words(c, 3.65, 0.28, "NH$_2$", IN, "right")
