"""M2, Chapter 4: the drawer, the two kinds of holes, their places, their number and their sizes."""

from _m2_04 import *  # noqa: F403
from _m2_04 import (FCC, FULL, GREY, HIGH, LARGE, NIGHT, ONE, RIGHT, SHIFT, SMALL, STACK, TETRA, TYPES, W, WRONG, Solid, box, cross, even,
                    every, hook, layer, letter, lines, np, page, panel, panels, patch, put, shade, tint, words)
from chb.figlib import figure

BALL, NEXT = STACK["A"], STACK["B"]
EDGES = [p for p in every([(0.5, 0, 0), (0, 0.5, 0), (0, 0, 0.5)], (0, 0, 0), (1, 1, 1))]
assert len(EDGES) == 12 and 1 + len(EDGES) / 4 == 4
assert round(2 ** 0.5 - 1, 3) == 0.414 and round(1.5 ** 0.5 - 1, 3) == 0.225


def wood(c, x0, y0, x1, y1, k):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=shade("#B98B5E", k), color=shade("#B98B5E", -0.35), width=0.6)


@figure("m2-04-opening-drawer-of-models", size=(FULL, 2.75), kind="drawing",
        alt="An open drawer of wood seen from above, with ten columns and three rows of small boxes. In each box lies a small model of a crystal: the first row has models of little balls, the second row has fat balls that touch, the third row has solids with flat faces. Only one box has a paper label, and the label says fluorite.")
def opening(c):
    page(c, FULL, 2.75)
    names = ["salt", "sphalerite", "caesium", "rutile", "fluorite", "nias", "diamond", "cdi2", "lithia", "wurtzite"]
    wood(c, 0.05, 0.62, W - 0.05, 6.93, 0.1)
    x0, y0, dx, dy = 0.3, 1.0, (W - 0.6) / 10, 1.9
    for i, n in enumerate(names):
        t = TYPES[n]
        flat = np.linalg.norm(np.asarray(t.cell[2])) < 0.8
        for j, how in enumerate(("poly", "room", "ball")):
            x, y = x0 + i * dx, y0 + j * dy
            wood(c, x + 0.03, y + 0.03, x + dx - 0.03, y + dy - 0.03, 0.72)
            lo, hi, size = (0, 0, 0), (1, 1, 2) if flat else (1, 1, 1), {"ball": 0.68, "room": 0.54, "poly": 0.5}[how]
            if n in ("nias", "cdi2", "wurtzite"):
                lo, hi, size = {"ball": ((0, 0, 0), (1, 1, 1), 0.55), "room": ((0, 0, 0), (1.7, 1.7, 1), 0.3),
                                "poly": ((0, 0, 0), (1.4, 1.4, 1), 0.33)}[how]
            elif how == "poly":
                size = {"salt": 0.42, "rutile": 0.42, "caesium": 0.7}.get(n, 0.66)
            s = Solid(c, (x + dx / 2, y + dy / 2), size, t.turn, t.tilt, t.cell, middle=(np.asarray(lo) + hi) / 2)
            put(s, t, "balls" if how == "ball" else how, lo, hi, box=how == "ball", r=None if how == "room" else (0.15, 0.1), opacity=1.0, width=0.35)
            s.paint()
    x, y = x0 + 4 * dx, y0 + 2 * dy
    c.polygon([(x + 0.1, y - 0.12), (x + dx - 0.1, y - 0.12), (x + dx - 0.1, y + 0.3), (x + 0.1, y + 0.3)], fill="#FFFBEB", color=GREY, width=0.5)
    words(c, x + dx / 2, y + 0.08, r"\scriptsize fluorite")
    wood(c, 0.05, 0.12, W - 0.05, 0.62, -0.1)
    c.circle((W / 2, 0.37), 0.13, fill="#E5E7EB", color=NIGHT, width=0.6)


@figure("m2-04-three-views-fluorite", size=(FULL, 2.2), kind="three-views",
        alt="Three panels. Left: a violet stone with eight flat faces, like two pyramids foot to foot. Middle: a cube with 14 calcium ions on corners and faces and 8 fluoride ions inside. Right: the formula CaF2, the edge a = 546.4 pm and the words: calcium makes the stack, fluoride fills all small holes.")
def views(c):
    page(c, FULL, 2.2)
    x = panels(c, (0.05, 4.3, 9.0, W - 0.05), 0.1, 4.95, ("what the hand holds", "what sits in a cell", "what we write"))
    s = Solid(c, (x[0], 2.75), 1.5, 24, 17, middle=(0, 0, 0))
    s.octa((0, 0, 0), 1.08, "#7C5CBF", opacity=1.0)
    s.paint()
    words(c, x[0], 0.55, "about 2 cm", GREY)
    s = Solid(c, (x[1], 2.65), 2.5, 20, 13)
    put(s, TYPES["fluorite"], "balls", r=(0.09, 0.085))
    s.paint()
    c.label((x[2], 3.95), r"\mathrm{CaF_2}", pos="center", size="large")
    c.label((x[2], 3.15), r"a = 546.4\ \mathrm{pm}", pos="center")
    lines(c, x[2], 2.2, ("calcium: a cubic stack",))
    lines(c, x[2], 1.35, ("fluoride: in all", "the small holes"))


@figure("m2-04-small-hole-large-hole", size=(FULL, 2.75), kind="crystal",
        alt="Three panels. Left: a layer of blue balls from above with three violet balls of a second layer on it, half clear. A small hole lies under one violet ball, and a large hole lies in the middle of the three violet balls. Middle: three balls below and one above, with a small hole in the middle of a tetrahedron. Right: three balls below and three above, with a large hole in the middle of an octahedron.")
def two_holes(c):
    page(c, FULL, 2.75)
    x = panels(c, (0.05, 5.5, 9.45, W - 0.05), 0.1, 6.3, ("two layers from above", "four balls: small hole", "six balls: large hole"))
    r, o = 0.56, np.array([1.15, 1.75])

    def at(p):
        return o + 2 * r * np.asarray(p)[:2]

    for p in layer("A", 0, [(i - j // 2, j) for j in range(4) for i in range(4 - j % 2)]):
        c.circle(at(p), r, fill=BALL, color=GREY, width=0.6)
    top = layer("B", 1, [(0, 1), (1, 1), (0, 2)])
    for p in top:
        c.circle(at(p), r, fill=NEXT, color="#6D28D9", width=1.1, opacity=0.5)
    for q, col, z in ((at(top[1]), SMALL, 0.225), (at(np.mean(top, axis=0)), LARGE, 0.414)):
        c.circle(q, z * r, fill="white", color=col, width=1.6, dash="dashed")
    c.arrow((x[0] - 1.35, 0.9), at(np.mean(top, axis=0)) + (-0.1, -0.25), color=LARGE, width=1.0)
    c.arrow((x[0] + 1.35, 0.9), at(top[1]) + (0.05, -0.15), color=SMALL, width=1.0)
    d = 1.75
    for i, (names, col, rad) in enumerate(((("one",), SMALL, 0.225), (("six",), LARGE, 0.414))):
        lo = layer("A", 0, [(0, 0), (1, 0), (0, 1)])
        if names == ("one",):
            hi = layer("B", 1, [(0, 0)])
        else:
            lo = [np.array([0, 1 / 3 ** 0.5, 0]), np.array([-0.5, -0.5 / 3 ** 0.5, 0]), np.array([0.5, -0.5 / 3 ** 0.5, 0])]
            hi = [np.array([-p[0], -p[1], HIGH]) for p in lo]
        if names == ("one",):
            m = np.mean(lo + hi, axis=0)
        else:
            m = np.array([0, 0, HIGH / 2])
        s = Solid(c, (x[i + 1], 4.15), d, 12, 18, middle=m)
        s.body(lo + hi, col, opacity=0.22, back=True, up=-5)
        for p in lo:
            s.disc(p, BALL, 0.17)
        for p in hi:
            s.disc(p, NEXT, 0.17)
        s.hole(m, col, 0.5 * rad, 1.6, up=5)
        s.paint()
    lines(c, x[1], 1.7, ("a tetrahedron", "3 below and 1 above"))
    lines(c, x[2], 1.7, ("an octahedron", "3 below and 3 above"))
    words(c, x[1], 0.6, "4 neighbours", SMALL)
    words(c, x[2], 0.6, "6 neighbours", LARGE)
    words(c, x[0] - 1.35, 0.6, "large hole", LARGE)
    words(c, x[0] + 1.35, 0.6, "small hole", SMALL)


def spot(s, p, col, r=0.075, text="", up=0.0):
    """An empty hole: a white disc with a dashed rim, and perhaps a letter."""
    q = s.on(p)

    def draw(c):
        c.circle(q, r * s.k, fill="white", color=col, width=1.5, dash="solid" if text else "dashed")
        if text:
            words(c, q[0], q[1], text)
    s.parts.append((s.deep(p) + up, 2, ("draw", draw)))


@figure("m2-04-two-and-one-for-each-ball", size=(FULL, 2.9), kind="crystal",
        alt="Left: one dark blue ball with three violet balls above it and three grey balls below it. One small hole lies straight above the ball, one straight below it, and one large hole beside it, half a layer higher. Right: a stack of five layers from the side. A line runs round one ball and its three holes, and the same line fits round each other ball.")
def two_and_one(c):
    page(c, FULL, 2.9)
    x = panels(c, (0.05, 6.6, W - 0.05), 0.1, 6.65, ("the holes of one ball", "the same share for each ball"))
    o = np.zeros(3)
    up = [np.array([SHIFT["B"][0] + i + 0.5 * j, SHIFT["B"][1] + j * 0.75 ** 0.5, HIGH]) for i, j in ((0, 0), (-1, 0), (0, -1))]
    down = [np.array([-p[0], -p[1], -HIGH]) for p in up]
    big = np.array([0, -1 / 3 ** 0.5, HIGH / 2])
    assert abs(np.linalg.norm(big) - 0.5 ** 0.5) < 1e-9 and all(abs(np.linalg.norm(p) - 1) < 1e-9 for p in up + down)
    assert all(abs(np.linalg.norm(p - np.array([0, 0, 0.75 * HIGH])) - 0.375 ** 0.5) < 1e-9 for p in up)
    s = Solid(c, (x[0] + 0.05, 3.65), 2.15, 62, 12, middle=o)
    s.body([o, *up], SMALL, opacity=0.16, back=True, up=-5)
    s.body([o, *down], SMALL, opacity=0.16, back=True, up=-5)
    for p in up:
        s.disc(p, NEXT, 0.14)
    for p in down:
        s.disc(p, STACK["C"], 0.14)
    s.disc(o, "#1D4ED8", 0.17)
    for p, col, r in ((np.array([0, 0, 0.75 * HIGH]), SMALL, 0.11), (np.array([0, 0, -0.75 * HIGH]), SMALL, 0.11), (big, LARGE, 0.17)):
        spot(s, p, col, r, up=5)
    s.line(o, big, LARGE, 0.9, "dashed")
    s.paint()
    words(c, s.on(big)[0] + 0.5, s.on(big)[1] + 0.05, "large hole", LARGE, pos="right")
    for z in (0.75, -0.75):
        q = s.on((0, 0, z * HIGH))
        words(c, q[0] - 1.35, q[1], "small hole", SMALL, pos="left")
    # the stack from the side: across a row of balls to the right, the height upwards; one unit is the distance of two balls
    k, x0, y0 = 1.72, 7.35, 0.95
    col = {"A": 0.0, "B": 0.5 / 3 ** 0.5, "C": 1 / 3 ** 0.5}

    def at(u, z):
        return np.array([x0 + k * u, y0 + k * z])

    marked = (2, 1)
    for f, n in enumerate("ABCA"):
        for j in range(-1, 5):
            u, z = col[n] + j * 0.75 ** 0.5, f * HIGH
            if not 0 <= u <= 3.1:
                continue
            near = (f, j) == marked
            c.circle(at(u, z), 0.2, fill="#1D4ED8" if near else STACK[n], color=GREY, width=0.6)
            for du, dz, cl, r in ((0, 0.75 * HIGH, SMALL, 0.1), (0, -0.75 * HIGH, SMALL, 0.1), (-0.5 / 3 ** 0.5, HIGH / 2, LARGE, 0.16)):
                if -0.35 < z + dz < 3 * HIGH + 0.4 and u + du > -0.2:
                    c.circle(at(u + du, z + dz), r, fill="white", color=cl, width=1.2, dash="dashed")
            if near or (f, j) in ((1, 3),):
                a, b, g = at(u, z + 0.75 * HIGH), at(u, z - 0.75 * HIGH), at(u - 0.5 / 3 ** 0.5, z + HIGH / 2)
                c.polygon([a + (0.25, 0.2), b + (0.25, -0.18), b + (-0.25, -0.18), at(u, z) + (-0.33, 0.0), g + (-0.3, -0.1), g + (-0.25, 0.3),
                           a + (-0.2, 0.2)], fill="none", color="#1D4ED8", width=1.3)
    for f, n in enumerate("ABCA"):
        words(c, W - 0.45, y0 + k * f * HIGH, n, GREY)
    lines(c, x[0], 0.7, ("2 small holes and 1 large hole",))


@figure("m2-04-holes-of-the-cube", size=(FULL, 2.45), kind="crystal",
        alt="Two cubes with balls at the corners and in the middle of the faces. Left: large holes in the middle of the cube and in the middle of each of the twelve edges, 1 and 12 quarters make 4. Right: eight small holes, one in the middle of each eighth of the cube.")
def cube_holes(c):
    page(c, FULL, 2.45)
    x = panels(c, even(2), 0.1, 5.55, ("4 large holes", "8 small holes"))
    for i, (places, col, r) in enumerate((([(0.5, 0.5, 0.5), *EDGES], LARGE, 0.062), (every(TYPES["fluorite"].guests, (0, 0, 0), (1, 1, 1)), SMALL, 0.045))):
        s = Solid(c, (x[i], 3.15), 2.85, *((14, 27), (11, 30))[i])
        for p in every(FCC, (0, 0, 0), (1, 1, 1)):
            s.disc(p, BALL, 0.075)
        for p in places:
            spot(s, p, col, r)
        s.box(width=0.6)
        if i:
            for a in range(3):
                for u, v in ((0.5, 0), (0.5, 1), (0, 0.5), (1, 0.5)):
                    p = np.insert(np.array([u, v], float), a, 0)
                    s.line(p, p + np.eye(3)[a], "muted", 0.4, "dotted")
        s.paint()
    words(c, x[0], 0.55, r"$1 + 12\cdot\frac14 = 4$")
    words(c, x[1], 0.55, r"$8\cdot 1 = 8$")


@figure("m2-04-size-that-fits", size=(FULL, 2.4), kind="drawing",
        alt="Left: six blue balls that touch, one of the four in the middle plane taken away to show a small teal ball in the hole. Right: the cut through the middle plane. Four circles of the radius r touch in a square with the side 2r. A small circle of the radius x sits in the middle. A triangle with a right angle has the short sides r and r and the long side r + x.")
def fits_six(c):
    page(c, FULL, 2.4)
    x = panels(c, (0.05, 5.0, W - 0.05), 0.1, 5.45, ("six balls round a hole", "the cut through the middle"))
    s = Solid(c, (x[0], 2.75), 1.6, 28, 16, middle=(0, 0, 0))
    r = 0.5 ** 0.5
    for p in [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, 0, 1), (0, 0, -1)]:
        s.disc(np.array(p) * r, BALL, 0.5)
    s.disc((0, 0, 0), LARGE, 0.207)
    s.paint()
    r, m = 1.05, np.array([x[1] - 1.05, 2.75])
    for a in (-1, 1):
        for b in (-1, 1):
            c.circle(m + r * np.array([a, b]), r, fill=BALL, color=GREY, width=0.7)
    c.circle(m, 0.414 * r, fill=tint(LARGE, 0.55), color=LARGE, width=1.0)
    c.polygon([m, m + (r, 0), m + (r, r)], fill="none", color=NIGHT, width=1.5)
    c.polygon([m + (r - 0.16, 0), m + (r - 0.16, 0.16), m + (r, 0.16), m + (r, 0)], fill="none", color=NIGHT, width=0.6)
    words(c, m[0] + 0.72 * r, m[1] - 0.2, "$r$")
    words(c, m[0] + r + 0.2, m[1] + 0.55 * r, "$r$")
    words(c, m[0] + 0.12 * r, m[1] + 0.8 * r, "$r + x$")
    for i, t in enumerate((r"$(r+x)^2 = r^2 + r^2$", r"$r + x = \sqrt2\,r$", r"$x = 0.414\,r$")):
        words(c, x[1] + 2.4, 3.85 - 1.05 * i, t)


@figure("m2-04-size-that-fits-four", size=(FULL, 2.4), kind="drawing",
        alt="Left: a cube with balls at four of its eight corners, so that no two of them are joined by an edge. The hole is in the middle. Right: the upright cut through two of the balls. Two circles of the radius r touch at the top. A small circle of the radius x sits in the middle below them. A triangle has the short sides r and r divided by the root of 2, and the long side r + x.")
def fits_four(c):
    page(c, FULL, 2.4)
    x = panels(c, (0.05, 4.7, W - 0.05), 0.1, 5.45, ("four balls in a cube", "the cut through two of them"))
    s = Solid(c, (x[0], 2.75), 1.35, 24, 16, middle=(0, 0, 0))
    for p in TETRA:
        s.disc(p, BALL, 0.24)
    for p in TETRA[1:]:
        s.line(TETRA[0], p, "muted", 0.7)
    for a, b in ((1, 2), (2, 3), (1, 3)):
        s.line(TETRA[a], TETRA[b], "muted", 0.7)
    s.box((-1, -1, -1), 2 * np.eye(3), width=0.7)
    s.disc((0, 0, 0), SMALL, 0.13)
    s.paint()
    r = 1.32
    m = np.array([x[1] - 1.25, 2.4])
    h = r / 2 ** 0.5
    for a in (-1, 1):
        c.circle(m + (a * r, h), r, fill=BALL, color=GREY, width=0.7)
    c.polygon([m + (-r, -h), m + (r, -h), m + (r, h), m + (-r, h)], fill="none", color=GREY, width=0.8, dash="dashed")
    c.circle(m, 0.2247 * r, fill=tint(SMALL, 0.55), color=SMALL, width=1.0)
    c.polygon([m, m + (0, h), m + (r, h)], fill="none", color=NIGHT, width=1.5)
    c.polygon([m + (0, h - 0.16), m + (0.16, h - 0.16), m + (0.16, h), m + (0, h)], fill="none", color=NIGHT, width=0.6)
    words(c, m[0] + 0.5 * r, m[1] + h + 0.22, "$r$")
    words(c, m[0] - 0.42, m[1] + 0.66 * h, r"$\frac{r}{\sqrt2}$")
    words(c, m[0] + 0.78 * r, m[1] + 0.28 * h, "$r + x$")
    for i, t in enumerate((r"$(r+x)^2 = r^2 + \frac{r^2}{2}$", r"$r + x = \sqrt{\frac32}\,r$", r"$x = 0.225\,r$")):
        words(c, x[1] + 2.75, 3.95 - 1.2 * i, t)


@figure("m2-04-check-find-the-hole", size=(FULL, 2.3), kind="crystal",
        alt="One cube with balls at the corners and in the middle of the faces. Four white discs with the letters P, Q, R and S. P is in the middle of the lower left front eighth. Q is in the middle of an edge of the floor. R is in the middle of the cube. S lies on the floor, half way between the corner and the middle of the floor.")
def find_hole(c):
    page(c, FULL, 2.3)
    s = Solid(c, (W / 2, 2.9), 3.7, 24, 17)
    for p in every(FCC, (0, 0, 0), (1, 1, 1)):
        s.disc(p, BALL, 0.055)
    for t, p in (("P", (0.25, 0.25, 0.25)), ("Q", (0.5, 0, 0)), ("R", (0.5, 0.5, 0.5)), ("S", (0.25, 0.25, 0))):
        spot(s, p, NIGHT, 0.06, t, up=3)
    s.box(width=0.7)
    s.paint()
    for t, p, d in (("$a$", (0.75, 0, 0), (0, -0.28)), ("$b$", (1, 0.55, 0), (0.25, -0.2)), ("$c$", (0, 0, 0.5), (-0.28, 0))):
        q = s.on(p)
        words(c, q[0] + d[0], q[1] + d[1], t)


@figure("m2-04-error-holes-of-the-cell", size=(FULL, 2.7), kind="drawing",
        alt="Two cubes with the same large holes. Left with a red cross: all rings are counted, 13 holes for 4 balls. Right with a green hook: the ring in the middle counts one, each ring on an edge counts a quarter, 4 holes for 4 balls.")
def wrong_count(c):
    page(c, FULL, 2.7)
    for i, (m, col) in enumerate(((W * 0.25, WRONG), (W * 0.75, RIGHT))):
        panel(c, 0.08 + i * W / 2, 0.1, W / 2 - 0.08 + i * W / 2, 6.75, col, k=0.96)
        s = Solid(c, (m, 4.1), 2.7, 14, 27)
        for p in every(FCC, (0, 0, 0), (1, 1, 1)):
            s.disc(p, BALL, 0.05)
        for p in [(0.5, 0.5, 0.5), *EDGES]:
            spot(s, p, LARGE, 0.085 if i else 0.062, "" if not i else ("1" if max(abs(v - 0.5) for v in p) < 0.1 else r"$\frac14$"), up=0 if not i else 2)
        s.box(width=0.6)
        s.paint()
    cross(c, W * 0.25 - 2.3, 1.2)
    hook(c, W * 0.75 - 2.3, 1.2)
    lines(c, W * 0.25 + 0.3, 1.2, ("“I see 13 rings,", "so 13 holes for 4 balls.”"))
    lines(c, W * 0.75 + 0.3, 1.2, ("1 whole and 12 quarters:", "4 holes for 4 balls"))
    words(c, W * 0.25, 0.4, "counts rings in a picture", WRONG)
    words(c, W * 0.75, 0.4, "counts what belongs to the cell", RIGHT)


_ = (ONE, box, letter)
