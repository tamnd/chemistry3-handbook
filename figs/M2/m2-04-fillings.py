"""M2, Chapter 4: ten structures, each a stack and the holes that are filled."""

from _m2_04 import *  # noqa: F403
from _m2_04 import (EIGHT, FCC, FOUR, FULL, GREY, HIGH, LARGE, NIGHT, SMALL, TYPES, W, Solid, box, company, cross, el, even, every, lines, np,
                    page, panel, panels, put, tint, words)
from chb.figlib import figure

COL = {"A": 0.0, "B": 0.5 / 3 ** 0.5, "C": 1 / 3 ** 0.5}
ROW = 3 ** 0.5 / 2


def side(c, x0, y0, k, letters, fills, n=3, balls="#CBD5E1", r=0.19, height=HIGH, up=None):
    """A stack from the side, along a row of balls. `fills` has for each floor a string of the marks "o" (all large holes), "l" (small holes
    over the lower balls), "u" (small holes under the upper balls) and "" for an empty floor."""
    def at(u, z):
        return np.array([x0 + k * u, y0 + k * z])
    for f, name in enumerate(letters):
        for j in range(-1, n + 1):
            u = COL[name] + j * ROW
            if -0.01 <= u <= (n - 1) * ROW + 0.6:
                c.circle(at(u, f * height), r, fill=balls, color=GREY, width=0.6)
        words(c, x0 - 0.45, y0 + k * f * height, name, GREY)
        if f + 1 == len(letters):
            continue
        nxt, third = letters[f + 1], ({"A", "B", "C"} - {name, letters[f + 1]}).pop()
        for m in fills[f]:
            col, z, w = {"o": (third, 0.5, LARGE), "l": (name, 0.75, SMALL), "u": (nxt, 0.25, SMALL)}[m]
            for j in range(-1, n + 1):
                u = COL[col] + j * ROW
                if -0.01 <= u <= (n - 1) * ROW + 0.6:
                    c.circle(at(u, (f + z) * height), 0.62 * r, fill=w, color=w, width=0.5)


@figure("m2-04-table-of-fillings", size=(FULL, 3.3), kind="drawing",
        alt="A table. The rows say which holes are filled, the columns are the cubic stack and the hexagonal stack. All large holes: NaCl and NiAs. Every second floor of large holes: CdCl2 and CdI2. Two thirds of the large holes: only the hexagonal stack, Al2O3. Half of the small holes: sphalerite and wurtzite. All small holes: CaF2 and Li2O in the cubic stack, a cross in the hexagonal one. Under the table: CsCl is no close packing.")
def table(c):
    page(c, FULL, 3.3)
    xs = (0.1, 4.7, 9.0, W - 0.1)
    words(c, (xs[1] + xs[2]) / 2, 8.05, r"\textbf{cubic stack}")
    words(c, (xs[2] + xs[3]) / 2, 8.05, r"\textbf{hexagonal stack}")
    rows = [(LARGE, ("large holes: all",), (r"NaCl",), ("NiAs",)),
            (LARGE, ("large holes: every", "second floor"), (r"CdCl$_2$",), (r"CdI$_2$",)),
            (LARGE, ("large holes:", "two of three"), None, (r"Al$_2$O$_3$",)),
            (SMALL, ("small holes: half",), ("ZnS, sphalerite",), ("ZnS, wurtzite",)),
            (SMALL, ("small holes: all",), (r"CaF$_2$ and Li$_2$O",), "x")]
    h, y = 1.2, 7.65
    for col, head, left, right in rows:
        panel(c, xs[0], y - h + 0.08, xs[1] - 0.08, y, col, k=0.86)
        lines(c, (xs[0] + xs[1]) / 2, y - h / 2 + 0.04, head, col)
        for i, t in enumerate((left, right)):
            a, b = xs[i + 1], xs[i + 2] - (0.08 if i == 0 else 0)
            m = (a + b) / 2
            if t is None:
                panel(c, a, y - h + 0.08, b, y, "muted", k=0.97, dash="dashed")
                words(c, m, y - h / 2 + 0.04, "not one of our ten", GREY)
            elif t == "x":
                panel(c, a, y - h + 0.08, b, y, "muted", k=0.97)
                cross(c, m - 1.5, y - h / 2 + 0.04, 0.16)
                lines(c, m + 0.35, y - h / 2 + 0.04, ("two holes are", "too near"), GREY)
            else:
                panel(c, a, y - h + 0.08, b, y, col, k=0.95)
                words(c, m, y - h / 2 + 0.04, *t)
        y -= h
    panel(c, xs[0], 0.35, xs[3], 1.3, "#5B21B6", k=0.94)
    words(c, W / 2, 0.83, "no close packing at all: CsCl, a simple cube of chloride with caesium in the middle")


@figure("m2-04-fill-the-cube", size=(FULL, 2.45), kind="crystal",
        alt="Three cubes with the same stack of balls. Left: the four large holes are filled, the formula MX, salt. Middle: four of the eight small holes are filled, MX, sphalerite. Right: all eight small holes are filled, M2X, lithium oxide.")
def fill(c):
    page(c, FULL, 2.45)
    x = panels(c, even(3), 0.1, 5.55, ("all large holes", "half of the small", "all small holes"))
    for m, n, foot in zip(x, ("salt", "sphalerite", "lithia"), ("4 for 4 balls: NaCl", "4 for 4 balls: ZnS", r"8 for 4 balls: Li$_2$O"), strict=True):
        t = TYPES[n]
        s = Solid(c, (m, 3.2), 2.3, 12, 28)
        put(s, t, "balls", r=(0.1, 0.07), guests=[])
        for g in every(t.guests, (0, 0, 0), (1, 1, 1)):
            s.disc(g, t.colour, 0.07)
        s.paint()
        words(c, m, 0.55, foot)


@figure("m2-04-salt-and-nickel-arsenide", size=(FULL, 3.0), kind="crystal",
        alt="Left: the cubic stack A B C A with all large holes filled, seen from the side. The filled holes of neighbouring floors stand in different columns. Right: the hexagonal stack A B A B with all large holes filled. All filled holes stand in one column, straight above each other. Beside each stack two octahedra: in salt they share an edge, in nickel arsenide a face.")
def salt_nias(c):
    page(c, FULL, 3.0)
    x = panels(c, even(2), 0.1, 6.9, ("salt: A B C A", "nickel arsenide: A B A B"))
    for i, (letters, name, link) in enumerate((("ABCA", "salt", "edge"), ("ABAB", "nias", "face"))):
        side(c, x[i] - 2.35, 1.55, 1.75, letters, ["o"] * 3, n=2)
        kind = TYPES[name]
        two = [np.array(p) for p in (((0.5, 0, 0), (0, 0, 0.5)), ((0, 0, 0), (0, 0, 0.5)))[i]]
        s = Solid(c, (x[i] + 1.95, 4.0), (1.9, 1.5)[i], *((62, 16), (18, 14))[i], kind.cell, middle=sum(two) / 2)
        balls = [company(kind, g) for g in two]
        for g, corners in zip(two, balls, strict=True):
            assert len(corners) == 6 and g is not None
            s.body(corners, LARGE, opacity=0.8)
        shared = [p for p in balls[0] if any(np.allclose(p, q) for q in balls[1])]
        assert len(shared) == (2, 3)[i]
        for p in shared:
            s.disc(p, "#CBD5E1", (0.07, 0.09)[i], up=5)
        s.paint()
        words(c, x[i] + 1.95, 1.7, "one " + link + " shared")
        words(c, x[i], 0.55, ("each floor of metal over another place", "all floors of metal over one place")[i], LARGE)


@figure("m2-04-two-zinc-sulfides", size=(FULL, 2.9), kind="crystal",
        alt="Two stacks of sulfide from the side. Left the letters A B C A, right A B A B. In both, a zinc ion sits straight above each sulfide of the lower layer, in a small hole. Below, a line says that each zinc has four neighbours in both.")
def zincs(c):
    page(c, FULL, 2.9)
    x = panels(c, even(2), 0.1, 6.65, ("sphalerite: A B C A", "wurtzite: A B A B"))
    for i, letters in enumerate(("ABCA", "ABAB")):
        side(c, x[i] - 1.75, 1.35, 1.75, letters, ["l"] * 3, n=3, balls=el.colour("S"))
        words(c, x[i], 0.55, "each zinc has 4 neighbours", SMALL)


@figure("m2-04-fluorite-and-its-mirror", size=(FULL, 2.55), kind="crystal",
        alt="Two cubes with the same places. Left calcium fluoride: calcium on corners and faces, eight fluoride ions inside. Right lithium oxide: oxide on corners and faces, eight lithium ions inside.")
def mirror(c):
    page(c, FULL, 2.55)
    x = panels(c, even(2), 0.1, 5.8, (r"fluorite, CaF$_2$", r"lithium oxide, Li$_2$O"))
    for m, n, foot in zip(x, ("fluorite", "lithia"), ("the metal makes the stack", "the metal fills the holes"), strict=True):
        s = Solid(c, (m, 3.35), 2.65, 12, 28)
        put(s, TYPES[n], "balls", r=(0.1, 0.085), show="symbol")
        s.paint()
        words(c, m, 0.6, foot)


@figure("m2-04-caesium-is-too-big", size=(FULL, 2.5), kind="crystal",
        alt="Left: a caesium ion in the middle of a cube of eight chloride ions. Middle: a cut through a layer of the stack with a caesium ion drawn over a large hole. It covers parts of the six neighbours. Right: the cut through the cube of eight along two opposite edges, where the caesium ion just touches the chloride ions.")
def caesium(c):
    page(c, FULL, 2.5)
    x = panels(c, even(3), 0.1, 5.65, ("eight neighbours", "in a large hole", "in the cube"))
    s = Solid(c, (x[0], 3.2), 2.1, 24, 16)
    put(s, TYPES["caesium"], "balls", r=(0.13, 0.14), show="symbol")
    s.paint()
    k = 0.0042
    cl, cs = 181 * k, 174 * k
    m = np.array([x[1], 3.2])
    for a in (-1, 1):
        for b in (-1, 1):
            c.circle(m + cl * np.array([a, b]), cl, fill=tint(el.colour("Cl"), 0.25), color=GREY, width=0.6)
    c.circle(m, 167 * k, fill=el.colour("Cs"), color=NIGHT, width=0.8, opacity=0.75)
    c.circle(m, 0.414 * cl, color=LARGE, width=1.3, dash="dashed")
    words(c, m[0], 0.85, "too large by far")
    a = 412.3 * k
    m = np.array([x[2], 3.2])
    q = [m + np.array([u * a / 2 ** 0.5, v * a / 2]) for u in (-1, 1) for v in (-1, 1)]
    c.polygon([q[0], q[1], q[3], q[2]], fill="none", color=GREY, width=0.7, dash="dashed")
    for p in q:
        c.circle(p, cl, fill=tint(el.colour("Cl"), 0.25), color=GREY, width=0.6)
    c.circle(m, cs, fill=el.colour("Cs"), color=NIGHT, width=0.8, opacity=0.75)
    words(c, m[0], 0.85, "it fits")
    assert abs(np.hypot(a / 2 ** 0.5, a / 2) / k - 357.1) < 0.1 and 181 + 174 == 355
    words(c, x[0], 0.85, "a simple cube")


@figure("m2-04-check-name-the-type", size=(FULL, 2.9), kind="crystal",
        alt="Four stacks from the side, named 1 to 4. Stack 1: letters A B C A, two filled small holes in each floor for each ball. Stack 2: A B A B, large holes filled in the first and the third floor, the second floor empty. Stack 3: A B C A, small holes filled over each lower ball. Stack 4: A B A B, large holes filled in each floor.")
def name_type(c):
    page(c, FULL, 2.9)
    x = panels(c, even(4), 0.55, 6.65, ("1", "2", "3", "4"))
    for m, letters, fills in zip(x, ("ABCA", "ABAB", "ABCA", "ABAB"), (["lu"] * 3, ["o", "", "o"], ["l"] * 3, ["o"] * 3), strict=True):
        side(c, m - 0.8, 1.7, 1.38, letters, fills, n=2, r=0.16)
    c.circle((W / 2 - 4.6, 0.25), 0.11, fill=LARGE, color=LARGE)
    words(c, W / 2 - 4.35, 0.25, "in a large hole", LARGE, pos="right")
    c.circle((W / 2 + 1.2, 0.25), 0.11, fill=SMALL, color=SMALL)
    words(c, W / 2 + 1.45, 0.25, "in a small hole", SMALL, pos="right")


assert len(company(TYPES["salt"], np.array([0.5, 0.5, 0.5]))) == 6 and len(EIGHT) == 2 * len(FOUR)
_ = (FCC, box)
