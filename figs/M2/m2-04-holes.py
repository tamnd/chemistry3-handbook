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
