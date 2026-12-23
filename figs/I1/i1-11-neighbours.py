"""I1, Chapter 11, Section 11.6. Shapes of two halogens in one molecule, iodine in salt, and the row with a hole."""

from _i1_11 import BLUE, FULL, HUE, MARK, RED, SMALL, UNDER, box, card, domains, el, frame, label, lines, math, np, page, text, tint

from chb.figlib import figure

RING = [(math.sin(math.radians(20 + 72 * k)), 0.0, math.cos(math.radians(20 + 72 * k))) for k in range(5)]
SHAPES = {  # name: the middle, the ends, bonds, lone pairs, own places (bonds first) or None
    "ClF": ("Cl", "F", 1, 3, [(-1, 0, 0), *[(1 / 3, 0.943 * math.cos(math.radians(a)), 0.943 * math.sin(math.radians(a))) for a in (20, 140, 260)]]),
    "ClF3": ("Cl", "F", 3, 2, None), "BrF5": ("Br", "F", 5, 1, None), "ICl4": ("I", "Cl", 4, 2, None),
    "IF7": ("I", "F", 7, 0, [(0, 1, 0), (0, -1, 0), *RING])}
TEX = {"ClF": r"\mathrm{ClF}", "ClF3": r"\mathrm{ClF_3}", "BrF5": r"\mathrm{BrF_5}", "ICl4": r"\mathrm{ICl_4^-}", "IF7": r"\mathrm{IF_7}"}
SHAPE = {"ClF": "line", "ClF3": "T", "BrF5": "pyramid on a square", "ICl4": "square", "IF7": "pyramids on a ring"}


def shape(c, name, x, y, scale, lobes=True, turn=20.0, tilt=14.0):
    mid, end, bonds, lone, places = SHAPES[name]
    domains.groups(c, bonds + lone, lone, turn=turn, tilt=tilt, scale=scale, at=(x, y), centre=mid, ends=end, lobes=lobes,
                   places=None if places is None else np.array(places))


@figure("i1-11-shapes-of-two-halogens", size=(FULL, 2.55), kind="molecule-3d",
        alt="Four molecules as balls and sticks. ClF is a line with three lone pairs on chlorine. ClF3 is a T with two lone pairs. BrF5 is a pyramid on a square with one lone pair. IF7 has five fluorine "
            "atoms on a ring, one above and one below, and no lone pair.")
def shapes(c):
    page(c, FULL, 2.55)
    for i, (name, lone) in enumerate((("ClF", 3), ("ClF3", 2), ("BrF5", 1), ("IF7", 0))):
        x = 1.65 + 3.37 * i
        shape(c, name, x + (0.45 if name == "ClF" else 0), 3.75, 0.98, tilt=20 if name == "IF7" else 14)
        c.label((x, 1.45), TEX[name], pos="center", gap=0)
        label(c, x, 0.98, SHAPE[name], "ink", "center")
        label(c, x, 0.5, ("no lone pair", "1 lone pair", "2 lone pairs", "3 lone pairs")[lone], BLUE, "center")


@figure("i1-11-domains-in-a-row", size=(FULL, 2.6), kind="graph",
        alt="Five molecules sorted by the number of pairs round the middle atom. ClF has 4 pairs, 1 bond and 3 lone pairs, a line. ClF3 has 5, 3 and 2, a T. BrF5 has 6, 5 and 1, a pyramid on a square. The "
            "ion ICl4 minus has 6, 4 and 2, a square. IF7 has 7 bonds and no lone pair, two pyramids on a ring.")
def in_a_row(c):
    page(c, FULL, 2.6)
    for i, name in enumerate(("ClF", "ClF3", "BrF5", "ICl4", "IF7")):
        x = 1.45 + 2.66 * i
        _, _, b, q, _ = SHAPES[name]
        card(c, x - 1.26, 0.15, x + 1.26, 6.4, "muted", None, width=0.5)
        shape(c, name, x + (0.35 if name == "ClF" else 0), 4.95, 0.66, lobes=False, tilt=20 if name == "IF7" else 14)
        c.label((x, 3.3), TEX[name], pos="center", gap=0)
        n = b + q
        for k in range(n):
            p = (x + 0.3 * (k - (n - 1) / 2), 2.55)
            c.circle(p, 0.11, color="ink" if k < b else BLUE, width=0.9, fill="ink" if k < b else "white")
        label(c, x, 1.95, f"{n} pairs", "ink", "center")
        label(c, x, 1.5, f"{b} + {q}", "muted", "center")
        words = {"BrF5": ("pyramid on", "a square"), "IF7": ("pyramids on", "a ring")}.get(name, (SHAPE[name],))
        for k, w in enumerate(words):
            label(c, x, 0.88 - 0.4 * k, w, MARK, "center")


@figure("i1-11-iodine-in-salt", size=(5.03, 2.75), kind="particles",
        alt="Left, a packet with an invented label: salt with iodine, 25 mg iodine in 1 kg. One gram of it holds 25 millionths of a gram of iodine. Right, a layer of a crystal of sodium and chloride ions, with "
            "one iodide ion in it. The note says: one iodine on about 87,000 pairs.")
def in_salt(c):
    page(c, 5.03, 2.75)
    c.polygon([(0.5, 0.6), (3.6, 0.6), (3.6, 6.0), (0.5, 6.0)], color="ink", width=1.1, fill="#EAF2FB")
    c.polygon([(0.5, 6.0), (3.6, 6.0), (3.3, 6.5), (0.8, 6.5)], color="ink", width=1.1, fill="#CFE0F2")
    text(c, 2.05, 5.2, r"\textbf{SALT}", BLUE)
    text(c, 2.05, 4.7, "with iodine", BLUE, size=SMALL)
    card(c, 0.75, 1.6, 3.35, 4.0, "muted", "white")
    lines(c, 2.05, 3.55, "iodine", "25 mg", "in 1 kg", pos="center", step=0.55)
    label(c, 2.05, 1.05, "invented", "muted", "center")
    c.arrow((3.85, 3.3), (4.75, 3.3), width=1.1)
    pts = [(5.0, 2.6), (5.35, 3.2), (5.75, 3.55), (6.2, 3.3), (6.65, 2.6)]
    c.path(pts, closed=True, color="ink", width=0.9, fill="#F4F6F8")
    label(c, 5.85, 4.55, "one gram", "ink", "center")
    label(c, 5.85, 4.1, "of this salt", "ink", "center")
    label(c, 5.85, 2.05, "25 millionths", HUE["I"], "center")
    label(c, 5.85, 1.62, "of a gram iodine", HUE["I"], "center")
    a = 0.6
    for i in range(8):
        for j in range(8):
            p = (8.2 + a * i, 1.35 + a * j)
            if (i, j) == (4, 4):
                continue
            na = (i + j) % 2 == 1
            el.atom(c, p, "Na" if na else "Cl", 0.2 if na else 0.37, "none")
    el.atom(c, (8.2 + 4 * a, 1.35 + 4 * a), "I", 0.45, charge=-1, size="footnotesize")
    label(c, 10.3, 6.15, "sodium and chloride ions", "ink", "center")
    label(c, 10.3, 0.55, "1 iodine on about 87,000 pairs", HUE["I"], "center")


PRICE = {"Cl": 1.226, "Br": 1.744, "I": 1.589}


@figure("i1-11-the-missing-row", size=(4.77, 2.7), kind="graph",
        alt="Three bars for the potential of the step from four oxygens back to three, in volts: chlorine 1.226, bromine 1.744, iodine 1.589. The bar of bromine is the highest, and its place in the table "
            "above is empty.")
def missing_row(c):
    page(c, 4.77, 2.7)
    f = frame(c, (0, 3), (0, 2), (1.3, 0.95, 11.6, 4.95))
    for v in (0, 0.5, 1, 1.5, 2):
        c.segment(f(0, v), f(3, v), color="muted", width=0.4 if v else 1.0, dash="dotted" if v else "solid", layer=UNDER)
        label(c, 1.1, f(0, v)[1], f"{v:.1f}", "ink", "left")
    label(c, 0.1, 5.6, "volts", "muted")
    for i, (x, name, ion) in enumerate((("Cl", "chlorine", r"\mathrm{ClO_4^-}"), ("Br", "bromine", ""), ("I", "iodine", r"\mathrm{IO_4^-}"))):
        (u, y0), y1 = f(i + 0.5, 0), f(0, PRICE[x])[1]
        box(c, u - 0.85, y0, u + 0.85, y1, HUE[x], tint(HUE[x], 0.6), 1.1)
        text(c, u, y1 + 0.27, f"{PRICE[x]:.3f}", HUE[x])
        text(c, u, 0.5, name)
        card(c, u - 0.8, 5.65, u + 0.8, 6.5, RED if x == "Br" else "muted", tint(RED, 0.9) if x == "Br" else "white", width=1.0)
        if ion:
            c.label((u, 6.08), ion, pos="center", gap=0)
        else:
            text(c, u, 6.08, "?", RED)


@figure("i1-11-hole-filled", size=(4.77, 2.3), kind="molecule-3d",
        alt="Three ions side by side: perchlorate, perbromate and periodate. In each, four equal oxygen atoms stand round the middle atom at the corners of a tetrahedron. The one in the middle is new since 1968.")
def hole_filled(c):
    page(c, 4.77, 2.3)
    card(c, 4.2, 0.2, 7.9, 5.75, MARK, tint(MARK, 0.93), width=1.1)
    for i, (x, name, ion) in enumerate((("Cl", "perchlorate", r"\mathrm{ClO_4^-}"), ("Br", "perbromate", r"\mathrm{BrO_4^-}"), ("I", "periodate", r"\mathrm{IO_4^-}"))):
        u = 2.05 + 4.0 * i
        domains.groups(c, 4, 0, turn=22, tilt=14, scale=1.0, at=(u, 3.4), centre=x, ends="O")
        c.label((u, 1.4), ion, pos="center", gap=0, color=HUE[x])
        text(c, u, 0.8, name)
    label(c, 6.05, 5.4, "1968", MARK, "center")


@figure("i1-11-check-t-shape", size=(5.03, 2.15), kind="structure",
        alt="Three drawings of BrF3 with two lone pairs. A: the lone pairs above and below, the three fluorine atoms in a triangle. B: two fluorine atoms above and below and one in the triangle, with both lone "
            "pairs in the triangle. C: one lone pair above and one in the triangle.")
def t_shape(c):
    page(c, 5.03, 2.15)
    tri = [(math.sin(math.radians(a)), 0, math.cos(math.radians(a))) for a in (90, 210, 330)]
    up, down = (0, 1, 0), (0, -1, 0)
    for i, (n, places) in enumerate((("A", [*tri, up, down]), ("B", [up, down, tri[0], tri[1], tri[2]]), ("C", [down, tri[0], tri[1], up, tri[2]]))):
        x = 2.1 + 4.25 * i
        domains.groups(c, 5, 2, turn=16, tilt=16, scale=1.08, at=(x, 3.05), centre="Br", ends="F", places=np.array(places, float))
        text(c, x - 1.55, 4.9, rf"\textbf{{{n}}}")


OUTLINES = (("A", 2, 3, [(0, 1, 0), (0, -1, 0)]), ("B", 4, 2, None), ("C", 2, 2, None), ("D", 5, 1, None))


@figure("i1-11-problem-square-or-not", size=(5.03, 1.95), kind="structure",
        alt="Four outlines with a middle atom and white balls round it. A: two balls, straight. B: four balls at the corners of a square. C: two balls, bent. D: five balls, a pyramid on a square.")
def square_or_not(c):
    page(c, 5.03, 1.95)
    for i, (n, b, q, places) in enumerate(OUTLINES):
        x = 1.6 + 3.2 * i
        if places:
            domains.groups(c, 2, 0, turn=0, tilt=0, scale=1.0, at=(x, 2.35), centre=" ", ends="", places=np.array(places, float))
        else:
            domains.groups(c, b + q, q, turn=24, tilt=18, scale=1.0, at=(x, 2.35 + (0.3 if n == "C" else 0)), centre=" ", ends="", lobes=False)
        text(c, x, 0.4, rf"\textbf{{{n}}}")
