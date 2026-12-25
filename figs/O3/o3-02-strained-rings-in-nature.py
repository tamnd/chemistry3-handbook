"""O3, Chapter 2: strained rings in nature."""

from _o3_02_draw import FULL, page, bones, closed, LARGE_RING, math, np, ring, SMALL_RING, words, figure


def twin(c, p, q, inner, colour, width=1.7):
    """The second line of a double bond, on the side of the point inner."""
    p, q, m = (np.array(v, float) for v in (p, q, inner))
    n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
    n *= 0.13 * np.sign(np.dot(m - (p + q) / 2, n))
    c.segment(p + n + 0.12 * (q - p), q + n - 0.12 * (q - p), color=colour, width=width)
def to(p, angle, long=0.75):
    return p[0] + long * math.cos(math.radians(angle)), p[1] + long * math.sin(math.radians(angle))


@figure("o3-02-strained-rings-in-nature", size=(FULL, 2.35), aspect="auto", kind="structure",
        alt="Three hydrocarbons as plain lines, with the small ring in orange and the larger ring in blue. Alpha-pinene has a "
            "ring of four inside a ring of six with one double bond. 3-Carene has a ring of three on one side of a ring of "
            "six with one double bond. Sabinene has a ring of three on one side of a ring of five.")
def strained_rings_in_nature(c):
    page(c, FULL, 2.35)
    S = 1.05
    six = ring(6, 2.4, 3.1, S, turn=90)                # alpha-pinene: C6 on top, then C1 to C5 to the left round
    mid = (2.4, 3.1)
    bones(c, six, [(1, 2), (2, 3), (3, 4), (4, 5)], LARGE_RING, 1.7)
    bones(c, [six[0], six[1], mid, six[5]], closed(4), SMALL_RING, 1.7)
    twin(c, six[2], six[3], mid, LARGE_RING)
    for p, w in ((six[0], 125), (six[0], 55), (six[2], 210)):
        c.segment(p, to(p, w), color="ink", width=1.4)
    x = 7.1
    six = ring(6, x - S * math.sqrt(3) / 2, 3.1, S, turn=30)   # 3-carene: C1, C2, C3, C4, C5, C6
    bones(c, six, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5)], LARGE_RING, 1.7)
    tip = (x + S * math.sqrt(3) / 2, 3.1)
    bones(c, [six[0], tip, six[5]], closed(3), SMALL_RING, 1.7)
    twin(c, six[2], six[3], (x - 0.9, 3.1), LARGE_RING)
    for p, w in ((tip, 35), (tip, -35), (six[2], 150)):
        c.segment(p, to(p, w), color="ink", width=1.4)
    x = 11.6
    r = S / 2 / math.tan(math.pi / 5)
    five = ring(5, x - r, 3.1, S, turn=-36)            # sabinene: C5, C1, C2, C3, C4
    bones(c, five, [(1, 2), (2, 3), (3, 4), (4, 0)], LARGE_RING, 1.7)
    bones(c, [five[0], (x + S * math.sqrt(3) / 2, 3.1), five[1]], closed(3), SMALL_RING, 1.7)
    q = to(five[1], 72)
    c.segment(five[1], q, color="ink", width=1.4)
    for w in (12, 132):
        c.segment(q, to(q, w), color="ink", width=1.4)
    u = to(five[4], 252)
    for d in (-0.065, 0.065):
        c.segment((five[4][0] + d, five[4][1] - 0.02), (u[0] + d, u[1] - 0.02), color="ink", width=1.4)
    for x, name in ((2.4, "α-pinene"), (6.7, "3-carene"), (11.3, "sabinene")):
        words(c, x, 0.62, name)
