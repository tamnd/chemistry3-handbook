"""E4, Chapter 3: tetrahedra that share corners, nine minerals in a row, and four formulas for a check."""

from _e4_gst import (
    FILL,
    FULL,
    GARNET,
    GREY,
    INK,
    KFELDSPAR,
    MARK,
    MICA,
    OLIVINE,
    PALE,
    PLAGIOCLASE,
    PYROXENE,
    QUARTZ,
    W,
    bold,
    card,
    figure,
    math,
    page,
    rect,
    tint,
    words,
)

COLOURS = "real"
FACE, FREE, SHARED = "#F4E3B2", "#FFFFFF", "#1F2328"
R = 1 / math.sqrt(3)
MINERALS = [("ol", "olivine", OLIVINE, r"(Mg,Fe)$_2$SiO$_4$"), ("gt", "garnet", GARNET, r"X$_3$Al$_2$Si$_3$O$_{12}$"), ("px", "pyroxene", PYROXENE, r"CaMgSi$_2$O$_6$, MgSiO$_3$"),
            ("mi", "mica", MICA, r"KAl$_2$(AlSi$_3$O$_{10}$)(OH)$_2$"), ("cl", "clay", "#C9A27A", r"Al$_2$Si$_2$O$_5$(OH)$_4$"), ("qz", "quartz", QUARTZ, r"SiO$_2$"),
            ("Kfs", "K-feldspar", KFELDSPAR, r"KAlSi$_3$O$_8$"), ("pl", "plagioclase", PLAGIOCLASE, r"NaAlSi$_3$O$_8$, CaAl$_2$Si$_2$O$_8$"), ("cc", "calcite", "#FDE68A", r"CaCO$_3$")]


def tetrahedron(c, x, y, k, turn, shared=(), frame=False):
    """A tetrahedron from above with its corners. k is its edge in centimetres. shared are the numbers of the corners that belong to two."""
    count, reach = (4, 0.5) if frame else (3, R)
    p = [(x + k * reach * math.cos(math.radians(turn + 360 / count * i)), y + k * reach * math.sin(math.radians(turn + 360 / count * i))) for i in range(count)]
    c.polygon(p, fill=FACE, color=INK, width=0.9, layer=FILL)
    if frame:                                                 # seen on an edge: the upper edge is a line, the lower one is dashed
        c.segment(p[0], p[2], color=INK, width=0.7, layer=FILL)
        c.segment(p[1], p[3], color=GREY, width=0.7, dash="dashed", layer=FILL)
    else:                                                     # the corner that points at the reader
        for q in p:
            c.segment((x, y), q, color=GREY, width=0.5, layer=FILL)
        c.circle((x, y), 0.085, color=INK, fill=FREE, width=0.9, layer=MARK)
    for i, q in enumerate(p):
        c.circle(q, 0.085, color=INK, fill=SHARED if i in shared else FREE, width=0.9, layer=MARK)


@figure("e4-03-tetrahedra-in-steps", size=(FULL, 2.9), aspect="auto", kind="crystal",
        alt="Four patterns of triangles, each triangle a tetrahedron from above. Three single ones share no corner. A chain shares two corners each, a sheet shares three, a frame shares all four. Below stand the oxygens for each tetrahedron: 4, 3, 2 and a half, and 2.")
def steps(c):
    """E4, Chapter 3, fig:gst-steps."""
    page(c, FULL, 2.9)
    heads = (("single", "0", "4"), ("chain", "2", "3"), ("sheet", "3", "2.5"), ("frame", "4", "2"))
    for shared, ratio in ((0, 4), (2, 3), (3, 2.5), (4, 2)):
        assert ratio == 4 - shared / 2
    for i, (name, shared, ratio) in enumerate(heads):
        x = 0.1 + 3.36 * i
        card(c, x, 1.75, x + 3.18, 6.7, color=PALE)
        bold(c, x + 1.59, 7.05, name)
        words(c, x + 1.59, 1.25, f"shared corners: {shared}")
        words(c, x + 1.59, 0.7, f"oxygens for each: {ratio}")
    words(c, 0.1, 0.2, "white dot: a corner of its own", pos="right", color=GREY)
    words(c, W - 0.1, 0.2, "black dot: a corner of two", pos="left", color=GREY)
    for x, y, turn in ((0.95, 5.6, 90), (2.4, 5.0, 30), (1.0, 3.9, 30), (2.35, 3.1, 90)):
        tetrahedron(c, x, y, 1.0, turn)
    k = 0.95                                                  # a chain that runs up the page
    x0 = 0.1 + 3.36 + 1.59
    for j in range(4):
        y, right = 4.22 + (j - 1.5) * k, j % 2 == 0
        tetrahedron(c, x0 + (k * R / 2 if right else -k * R / 2) , y, k, 0 if right else 180, shared=(1, 2))
    k = 0.8
    x0, y0 = 0.1 + 2 * 3.36 + 1.59, 4.22
    d = 2 * k * R / 2                                         # from the middle of a tetrahedron to that of its neighbour
    for a in (0, 60, 120, 180, 240, 300):                     # a ring of six and the six around it
        u, v = math.cos(math.radians(a + 30)), math.sin(math.radians(a + 30))
        tetrahedron(c, x0 + 2 * d * u, y0 + 2 * d * v, k, a + 30, shared=(0, 1, 2))
        if a in (60, 240):
            tetrahedron(c, x0 + 4 * d * u, y0 + 4 * d * v, k, a + 30 + 180, shared=(0, 1, 2))
    k = 0.94
    x0 = 0.1 + 3 * 3.36 + 1.59
    tilt = 14
    s = k * math.cos(math.radians(tilt))
    for i in (-1, 0, 1):
        for j in (-2, -1, 0, 1):
            tetrahedron(c, x0 + s * i, 4.22 + s * (j + 0.5), k, tilt if (i + j) % 2 else -tilt, shared=(0, 1, 2, 3), frame=True)


@figure("e4-03-nine-in-a-row", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A table of nine minerals in the order of their skeleton, each with its letters, colour and formula. Olivine and garnet have single tetrahedra and 4 oxygens for each, pyroxene has chains and 3, mica and clay have sheets and 2.5, quartz and the two feldspars have frames and 2. Calcite has no silicon.")
def nine(c):
    """E4, Chapter 3, fig:gst-nine."""
    page(c, FULL, 3.0)
    for x, text in ((1.55, "mineral"), (4.55, "formula"), (9.35, "skeleton"), (11.35, "O for each")):
        words(c, x, 7.25, text, pos="right", color=GREY)
    step, top = 0.72, 6.52
    c.segment((0.1, 6.92), (W - 0.1, 6.92), color=INK, width=0.9)
    for i, (letters, name, color, formula) in enumerate(MINERALS):
        y = top - step * i
        rect(c, 0.15, y - 0.29, 1.2, y + 0.29, color=GREY if letters == "qz" else INK, fill=QUARTZ if letters == "qz" else tint(color, 0.35), width=0.8)
        bold(c, 0.675, y, letters)
        words(c, 1.55, y, name, pos="right")
        words(c, 4.55, y, formula, pos="right")
    for a, b, name, ratio in ((0, 2, "single", "4"), (2, 3, "chain", "3"), (3, 5, "sheet", "2.5"), (5, 8, "frame", "2"), (8, 9, "none", "no silicon")):
        y = top - step * (a + b - 1) / 2
        if b - a > 1:
            c.segment((9.12, top - step * a + 0.2), (9.12, top - step * (b - 1) - 0.2), color=INK, width=1.4)
        words(c, 9.35, y, name, pos="right")
        words(c, 11.35, y, ratio if b == 9 else rf"\textbf{{{ratio}}}", pos="right")
        low = top - step * (b - 0.5)
        c.segment((0.1, low), (W - 0.1, low), color=INK if b == 9 else PALE, width=0.9 if b == 9 else 0.7)


@figure("e4-03-check-which-skeleton", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="A table with four formulas. A, calcium magnesium silicate with Si2O6, no aluminium. B, Mg3Al2Si3O12, none of its 2 aluminiums in tetrahedra. C, Mg3Si4O10(OH)2, no aluminium. D, NaAlSi3O8, its 1 aluminium in a tetrahedron.")
def which(c):
    """E4, Chapter 3, fig:gst-which-skeleton."""
    page(c, FULL, 1.75)
    rows = (("A", r"CaMgSi$_2$O$_6$", "no aluminium"), ("B", r"Mg$_3$Al$_2$Si$_3$O$_{12}$", "0 of 2"), ("C", r"Mg$_3$Si$_4$O$_{10}$(OH)$_2$", "no aluminium"), ("D", r"NaAlSi$_3$O$_8$", "1 of 1"))
    words(c, 2.0, 4.0, "formula", pos="right", color=GREY)
    words(c, 7.4, 4.0, "aluminiums that sit in tetrahedra", pos="right", color=GREY)
    c.segment((0.6, 3.65), (12.9, 3.65), color=INK, width=0.9)
    for k, (name, formula, seat) in enumerate(rows):
        y = 3.15 - 0.78 * k
        bold(c, 1.0, y, name)
        words(c, 2.0, y, formula, pos="right")
        words(c, 7.4, y, seat, pos="right")
        c.segment((0.6, y - 0.39), (12.9, y - 0.39), color=PALE if k < 3 else INK, width=0.6 if k < 3 else 0.9)
