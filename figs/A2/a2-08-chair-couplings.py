"""A2, Chapter 8, fig:cpl-chair. Two axial neighbours on a chair, and one equatorial with one axial."""

from _a2_08 import FULL, GREY, PROTON, STRUT, UP, figure, math, np, page, projection

TURN, TILT = math.radians(12), math.radians(17)


def flat(p, x, y, s):
    """The place on the page of a point of the chair, seen from the front and a little from above."""
    a, b, h = p
    u, v = a * math.cos(TURN) - b * math.sin(TURN), a * math.sin(TURN) + b * math.cos(TURN)
    return (x + s * u, y + s * (h * math.cos(TILT) + v * math.sin(TILT)))


def chair(c, x, y, s, marks):
    """A chair of six carbon atoms. marks are (corner, axial or equatorial, colour)."""
    ring = [(1.46 * math.cos(math.pi * k / 3), 1.46 * math.sin(math.pi * k / 3), 0.25 * (-1) ** k) for k in range(6)]
    for k in range(6):
        c.segment(flat(ring[k], x, y, s), flat(ring[(k + 1) % 6], x, y, s), color="ink", width=2.2 if k in (4, 5) else 1.4)
    for k, axial, ink in marks:
        p, up = np.array(ring[k]), (-1) ** k
        way = np.array([0, 0, up]) if axial else np.array([math.cos(math.pi * k / 3) * 0.94, math.sin(math.pi * k / 3) * 0.94, -0.33 * up])
        q, w = flat(p + 1.0 * way, x, y, s), flat(p + 1.32 * way, x, y, s)
        c.segment(flat(p, x, y, s), q, color=ink, width=2.2)
        c.text(w, STRUT + "H", color=ink)


@figure("a2-08-chair-couplings", size=(FULL, 2.85), aspect="auto", kind="structure",
        alt="Two chairs of six carbon atoms, each with two marked hydrogens on neighbouring carbon atoms, and beside each a view along the bond. Left, both are axial, one "
            "points up and one down, 180 degrees, 7.9 Hz. Right, one is equatorial and one axial, 60 degrees, 3.75 Hz.")
def two(c):
    page(c, FULL, 2.85)
    for x0, first, angle, words, step in ((0.1, True, 180, "axial and axial", "7.9 Hz"), (6.95, False, 60, "equatorial and axial", "3.75 Hz")):
        chair(c, x0 + 1.6, 3.95, 1.0, ((0, first, PROTON), (5, True, UP)))
        projection(c, x0 + 5.2, 3.95, 0.55, angle)
        c.text((x0 + 5.2, 2.15), STRUT + f"about {angle}°", color=GREY)
        c.text((x0 + 3.2, 6.75), STRUT + words)
        c.text((x0 + 3.2, 0.75), STRUT + step, size="large", color=PROTON)
