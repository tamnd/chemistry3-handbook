"""E2, Chapter 9: the works. The way from the river to the tap, what each step takes, the four ways against a germ, and the walls that
hold small things back."""

from _e2_09 import (
    BACK,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    MUD,
    SOIL,
    STUFF,
    WATER,
    WET,
    box,
    figure,
    floc,
    germ,
    glass,
    ground,
    ion,
    lines,
    mark,
    marks,
    math,
    np,
    page,
    step,
    stone,
    tap,
    ten,
    tint,
    words,
)


def pipe(c, x0, x1, y, color=WATER, tip=False):
    if tip:
        c.arrow((x0, y), (x1, y), color=color, width=1.6)
    else:
        c.segment((x0, y), (x1, y), color=color, width=1.6)


@figure("e2-09-opening-river-in-a-glass", size=(FULL, 2.45), kind="drawing",
        alt="A brown river runs from hills on the left. A pipe leads from it to a building with a large question mark on it. A second pipe leads under the ground to a tap, and a hand holds a glass of clear water under it.")
def opening(c):
    page(c, FULL, 2.45)
    c.polygon([(0.2, 3.0), (1.3, 5.3), (2.3, 3.9), (3.1, 4.8), (4.3, 3.0)], color=LIFE, fill=tint(LIFE, 0.75), width=1.0)
    t = np.linspace(0, 1, 40)
    up = [(2.2 - 1.4 * v + 0.35 * math.sin(7 * v), 4.0 - 3.6 * v) for v in t]
    down = [(2.35 + 1.6 * v + 0.35 * math.sin(7 * v), 4.0 - 3.6 * v) for v in t]
    c.polygon(up + down[::-1], color=SOIL, fill=tint(MUD, 0.2), width=1.0)
    for y in (0.9, 1.6, 2.3):
        c.path([(1.75 + 0.05 * k, y + 0.06 * math.sin(0.9 * k)) for k in range(24)], color=SOIL, width=0.9)
    words(c, 1.9, 0.1, "the river")
    ground(c, 4.0, 13.2, 2.1)
    pipe(c, 2.95, 5.0, 1.5)
    c.segment((5.0, 1.5), (5.0, 2.1), color=WATER, width=1.6)
    box(c, 4.6, 2.1, 8.0, 4.5, fill="#F3F4F6")
    c.polygon([(4.4, 4.5), (8.2, 4.5), (7.6, 5.2), (5.0, 5.2)], color=INK, fill="#D1D5DB", width=1.1)
    words(c, 6.3, 3.35, r"\textbf{?}", STUFF, size="huge")
    words(c, 6.3, 0.75, "the works")
    pipe(c, 7.6, 10.2, 1.5)
    c.segment((7.6, 1.5), (7.6, 2.1), color=WATER, width=1.6)
    c.segment((10.2, 1.5), (10.2, 5.45), color=WATER, width=1.6)
    tap(c, 11.2, 5.3)
    words(c, 8.9, 1.15, "pipes", size=FINE)
    skin = "#E8C9A8"
    c.polygon([(13.3, 2.75), (12.0, 3.3), (12.0, 4.35), (13.3, 4.1)], color=INK, fill=skin, width=1.0)
    glass(c, 11.3, 2.9, 1.45, 2.2, 0.78)
    for k in range(4):
        y = 3.2 + 0.31 * k
        c.rounded_rect(10.85 + 0.06 * abs(k - 1.5), y, 12.15, y + 0.29, 0.13, color=INK, width=0.9, fill=skin)
    words(c, 11.3, 0.75, "the glass")


@figure("e2-09-look-here-first", size=(FULL, 1.5), kind="drawing",
        alt="Five boxes in a row between a brown river on the left and a tap with a glass on the right. They are named grid, salt, settling, sand and chlorine. Lines join them.")
def look(c):
    page(c, FULL, 1.5)
    for y in (1.4, 1.75, 2.1):
        c.path([(0.25 + 0.05 * k, y + 0.07 * math.sin(0.8 * k)) for k in range(20)], color=SOIL, width=1.5)
    words(c, 0.75, 0.6, "river")
    names = (("screen", "a grid"), ("salt", "a salt"), ("settling", "time to sink"), ("sand", "sand"), ("chlorine", "chlorine"))
    for k, (what, name) in enumerate(names):
        x = 2.75 + 2.08 * k
        step(c, what, x, 1.8, 1.5, 1.6)
        pipe(c, x - 1.27 if k == 0 else x - 1.32, x - 0.8, 1.8, tip=True)
        words(c, x, 0.6, name)
        words(c, x, 3.3, str(k + 1), GREY)
    pipe(c, 11.83, 12.25, 1.8, tip=True)
    glass(c, 12.82, 1.15, 0.85, 1.25, 0.75)
    words(c, 12.82, 0.6, "glass")


@figure("e2-09-flow-sheet", size=(FULL, 2.4), kind="drawing",
        alt="Seven boxes in a row: screen, salt, settling, sand with a layer of carbon, chlorine, a covered tank, and the pipes of the town. Above each box stands what is done: hold back, stir in, let sink, filter, stop germs, wait, send. Below stands what stays behind: leaves and branches, nothing yet, mud in flocs, fine flocs and germs, and nothing in the last three.")
def sheet(c):
    page(c, FULL, 2.4)
    rows = (("screen", "screen", "hold back", ("leaves,", "branches")), ("salt", "salt", "stir in", ("nothing:", "flocs grow")), ("settling", "settling", "let sink", ("mud", "in flocs")),
            ("sand", "sand", "filter", ("fine flocs,", "germs")), ("chlorine", "chlorine", "stop germs", ("nothing:", "germs end")), ("tank", "tank", "let wait", ("nothing",)),
            ("town", "pipes", "send out", ("nothing",)))
    w = 1.36
    words(c, 0.2, 5.65, "what is done", COMPUTED, pos="right", size=FINE)
    words(c, 0.2, 1.45, "what stays behind", STUFF, pos="right", size=FINE)
    for k, (what, name, done, stays) in enumerate(rows):
        x = 0.97 + 1.92 * k
        step(c, what, x, 3.3, w, 1.7)
        words(c, x, 5.1, done, COMPUTED, size=FINE)
        words(c, x, 2.12, name)
        if k:
            c.arrow((x - 1.92 + w / 2, 3.2), (x - w / 2, 3.2), color=WATER, width=1.5)
        for j, text in enumerate(stays):
            words(c, x, 0.88 - 0.42 * j, text, GREY if text == "nothing" else STUFF, size=FINE)
    c.segment((0.2, 1.8), (13.25, 1.8), color="light", width=0.8, layer=BACK)


@figure("e2-09-what-each-step-takes", size=(FULL, 2.55), kind="drawing",
        alt="A table of marks. Rows are four steps, columns are mud, germs, brown matter and dissolved salts with nitrate. Salt and settling: full, half, half, empty. Sand: full, half, empty, empty. Carbon: empty, empty, half, empty. Chlorine: empty, full, empty, empty.")
def takes(c):
    page(c, FULL, 2.55)
    cols = ((5.1, ("mud",)), (7.1, ("germs",)), (9.2, ("brown", "matter")), (11.7, ("dissolved salts,", "nitrate")))
    for x, text in cols:
        for j, t in enumerate(text):
            words(c, x, 5.75 - 0.42 * j - (0.21 if len(text) == 1 else 0), t)
    table = (("salt", "salt and settling", (1, 0.5, 0.5, 0)), ("sand", "sand", (1, 0.5, 0, 0)), ("carbon", "carbon", (0, 0, 0.5, 0)), ("chlorine", "chlorine", (0, 1, 0, 0)))
    for k, (what, name, levels) in enumerate(table):
        y = 4.45 - 1.03 * k
        c.segment((0.2, y + 0.52), (13.2, y + 0.52), color="light", width=0.8, layer=BACK)
        step(c, what, 0.75, y, 0.8, 0.78)
        words(c, 1.45, y, name, pos="right")
        for (x, _), level in zip(cols, levels, strict=True):
            mark(c, x, y, level)
    marks(c, 2.2, 0.4, 3.6, ("most of it goes", "a part goes", "it passes"))


@figure("e2-09-check-step", size=(FULL, 1.35), kind="drawing",
        alt="A works with six places in a row: a grid, salt, settling, an empty dashed box with a question mark, chlorine, and a covered tank.")
def missing(c):
    page(c, FULL, 1.35)
    for k, (what, name) in enumerate((("screen", "grid"), ("salt", "salt"), ("settling", "settling"), ("gone", ""), ("chlorine", "chlorine"), ("tank", "tank"))):
        x = 1.5 + 2.1 * k
        step(c, what, x, 1.75, 1.5, 1.7)
        if name:
            words(c, x, 0.45, name)
        c.arrow((x - (1.2 if k == 0 else 1.35), 1.6), (x - 0.75, 1.6), color=WATER, width=1.5)
    c.arrow((12.75, 1.6), (13.3, 1.6), color=WATER, width=1.5)


@figure("e2-09-four-ways-to-kill-a-germ", size=(FULL, 2.65), kind="drawing",
        alt="A table of marks for four ways. Strong against bacteria: chlorine yes, chloramine partly, ozone yes, ultraviolet light yes. Against parasites in a shell: no, no, yes, yes. Something is left for the pipe: yes, yes, no, no. By-products: yes, partly, partly, no.")
def ways(c):
    page(c, FULL, 2.65)
    cols = ((4.55, ("strong against", "bacteria")), (7.0, ("strong against", "parasites in a shell")), (9.75, ("something is left", "for the pipe")), (12.2, ("it makes", "by-products")))
    for x, text in cols:
        for j, t in enumerate(text):
            words(c, x, 6.2 - 0.42 * j, t, size=FINE)
    table = (("chlorine", (1, 0, 1, 1)), ("chloramine", (0.5, 0, 1, 0.5)), ("ozone", (1, 1, 0, 0.5)), ("ultraviolet light", (1, 1, 0, 0)))
    for k, (name, levels) in enumerate(table):
        y = 4.75 - 1.0 * k
        c.segment((0.2, y + 0.5), (13.2, y + 0.5), color="light", width=0.8, layer=BACK)
        words(c, 0.3, y, name, pos="right")
        for (x, _), level in zip(cols, levels, strict=True):
            mark(c, x, y, level)
    marks(c, 4.2, 0.55, 2.2)


@figure("e2-09-summary-works", size=(FULL, 3.0), kind="drawing",
        alt="Four rows with a small picture each. Salt and settling take mud and a part of the germs, and the price is sludge to carry away. Sand takes fine flocs and most germs, and must be washed. Carbon takes smells and brown matter, and gets full. Chlorine takes the last germs, and makes by-products.")
def summary(c):
    page(c, FULL, 3.0)
    words(c, 4.9, 7.2, "what it takes", COMPUTED, pos="right")
    words(c, 9.35, 7.2, "its price", STUFF, pos="right")
    table = (("salt", "salt, settling", ("mud, a part of the germs", "and of the brown matter"), ("a salt to buy, and", "sludge to carry away")),
             ("sand", "sand", ("fine flocs, and germs", "that stick"), ("it fills up and must", "be washed")),
             ("carbon", "carbon", ("smells, pesticides,", "brown matter"), ("it gets full, and", "nobody sees it")),
             ("chlorine", "chlorine", ("the last germs, in the", "works and in the pipe"), ("by-products, if brown", "matter is left")))
    for k, (what, name, get, price) in enumerate(table):
        y = 5.95 - 1.62 * k
        c.segment((0.2, y + 0.84), (13.2, y + 0.84), color="light", width=0.8, layer=BACK)
        step(c, what, 1.0, y - 0.03, 1.25, 1.2)
        words(c, 2.0, y, name, pos="right")
        lines(c, 4.9, y + 0.22, get, 0.44, size=FINE)
        lines(c, 9.35, y + 0.22, price, 0.44, size=FINE)


@figure("e2-09-problem-tank", size=(FULL, 2.1), kind="drawing",
        alt="A long tank from the side, full of water. The water comes in on the left with the flow Q and flows off over the edge on the right. The depth is h. The way of one floc runs as a slanting line from the upper left corner to the ground at the far end.")
def tank(c):
    page(c, FULL, 2.1)
    x0, x1, y0, y1 = 2.0, 10.9, 1.0, 4.0
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=None, fill=WET, layer=FILL)
    c.path([(x0, y1 + 0.35), (x0, y0), (x1, y0), (x1, y1)], color=INK, width=2.0)
    c.segment((x0, y1), (x1, y1), color=WATER, width=1.2)
    c.arrow((0.5, 3.3), (1.8, 3.3), color=WATER, width=2.0)
    words(c, 1.1, 2.75, "$Q$", WATER)
    c.arrow((10.3, 4.2), (12.2, 4.2), color=WATER, width=2.0)
    words(c, 12.45, 4.2, "$Q$", WATER)
    c.segment((x0 + 0.25, y1 - 0.22), (x1 - 0.15, y0 + 0.12), color=SOIL, width=1.0, dash="dashed")
    for k, s in enumerate((0.02, 0.33, 0.66, 0.97)):
        floc(c, x0 + 0.25 + s * (x1 - x0 - 0.4), y1 - 0.22 - s * (y1 - y0 - 0.34), 11, 0.07, 12)
    for v in (y0 + 0.02, y1 - 0.02):
        c.segment((10.95, v), (11.75, v), color=GREY, width=0.6)
    c.arrow((11.55, 2.2), (11.55, y0 + 0.04), color=GREY, width=0.9)
    c.arrow((11.55, 2.2), (11.55, y1 - 0.04), color=GREY, width=0.9)
    words(c, 11.75, 2.2, "depth $h$", pos="right")
    words(c, 6.45, 0.45, "the ground has the area $A$")
    words(c, 7.35, 3.45, "the way of one floc", SOIL)


@figure("e2-09-sand-from-inside", size=(FULL, 2.7), kind="drawing",
        alt="Many round grains of sand with wide gaps. A blue line winds down between them. Small flocs and a green germ sit on the upper sides of the grains, and three words name a gap, a grain and a floc that sticks.")
def sand(c):
    page(c, FULL, 2.7)
    x0, x1 = 0.3, 9.7
    c.polygon([(x0, 0.2), (x1, 0.2), (x1, 6.6), (x0, 6.6)], color=None, fill=WET, layer=FILL)
    spots = {}
    for j in range(4):
        for i in range(5):
            x, y = 1.25 + 1.95 * i + 0.975 * (j % 2), 0.95 + 1.55 * j
            if x < x1 - 0.7:
                spots[i, j] = (x, y)
                stone(c, x, y, 0.74, 11 * i + j, fill="#F3D9A8", color="#B45309", width=1.0, rough=0.05)
    for a, b, n, s in ((2.3, 6.4, 7, 2), (5.15, 4.88, 8, 5), (2.2, 3.35, 7, 3), (6.05, 3.36, 8, 8), (7.1, 4.88, 7, 14)):
        floc(c, a, b, n, 0.075, s)
    path = [(3.2, 6.5), (3.2, 5.5), (3.69, 4.825), (4.17, 4.1), (3.69, 3.275), (3.2, 2.5), (3.69, 1.725), (4.17, 0.95), (4.17, 0.3)]
    c.path(smooth(path), color=WATER, width=1.8, arrow="->")
    germ(c, 5.1, 1.78, 0.17, 4)
    c.segment((9.95, 5.6), (8.05, 5.55), color=GREY, width=0.7)
    lines(c, 10.05, 5.6, ("a grain of sand", "0.5 mm = 500 µm"), 0.44, size=FINE)
    c.segment((9.95, 3.95), (8.05, 4.35), color=GREY, width=0.7)
    lines(c, 10.05, 3.95, ("in three dimensions", "the gap is 80 µm"), 0.44, size=FINE)
    c.segment((9.95, 2.65), (6.35, 3.36), color=GREY, width=0.7)
    lines(c, 10.05, 2.65, ("a floc that sticks",), size=FINE)
    c.segment((9.95, 1.6), (5.3, 1.76), color=GREY, width=0.7)
    lines(c, 10.05, 1.6, ("a germ, 1 µm,", "drawn far too large"), 0.44, size=FINE)


def smooth(points, n=14):
    """A soft line through the points (Catmull and Rom)."""
    p = np.array([points[0], *points, points[-1]], float)
    out = []
    for k in range(1, len(p) - 2):
        a, b, d, e = p[k - 1], p[k], p[k + 1], p[k + 2]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(0.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t**2 + (3 * b - a - 3 * d + e) * t**3)))
    return [*out, tuple(p[-1])]


@figure("e2-09-membrane", size=(FULL, 2.7), kind="drawing",
        alt="Three walls beside each other. Sand with gaps of ten to the minus four metres holds large flocs. A membrane with openings of ten to the minus eight metres holds a germ, and ions pass. A membrane with openings of ten to the minus nine metres holds ions, and water passes with few ions.")
def membrane(c):
    page(c, FULL, 2.7)
    names = (("sand", -4, "holds what sticks"), ("membrane for germs", -8, "holds germs"), ("membrane for salt", -9, "holds nearly all ions"))
    for k, (name, power, holds) in enumerate(names):
        x0 = 0.25 + 4.42 * k
        c.polygon([(x0, 1.9), (x0 + 4.1, 1.9), (x0 + 4.1, 5.9), (x0, 5.9)], color=None, fill=WET, layer=FILL)
        words(c, x0 + 2.05, 6.4, name)
        words(c, x0 + 2.05, 1.45, holds, COMPUTED, size=FINE)
        words(c, x0 + 2.05, 0.7, f"openings about {ten(power)} m")
        if k == 0:
            for i in range(5):
                stone(c, x0 + 0.42 + 0.82 * i, 4.0 + (0.3 if i % 2 else -0.3), 0.41, i, fill="#F3D9A8", color="#B45309", rough=0.05)
            floc(c, x0 + 0.95, 5.05, 9, 0.09, 3)
            floc(c, x0 + 2.9, 5.0, 8, 0.09, 6)
        else:
            n, gap = (6, 0.3) if k == 1 else (15, 0.1)
            wide = (4.1 - n * gap) / (n + 1)
            for i in range(n + 1):
                a = x0 + i * (wide + gap)
                c.polygon([(a, 3.72), (a + wide, 3.72), (a + wide, 4.28), (a, 4.28)], color=None, fill="#6B7280", layer=FILL)
            germ(c, x0 + 1.1, 4.62, 0.42, 6)
            if k == 1:
                germ(c, x0 + 3.0, 4.95, 0.42, -25)
                up, down = ((0.35, 5.3), (2.0, 5.4), (3.75, 4.6)), ((1.2, 3.2), (1.75, 2.6), (2.9, 3.2), (3.8, 2.6), (1.0, 2.3), (2.7, 2.3))
            else:
                up, down = ((0.35, 4.95), (2.1, 4.6), (2.5, 5.4), (2.9, 4.65), (3.6, 5.1), (1.6, 5.4), (3.75, 4.55)), ()
            for a, b in up + down:
                ion(c, x0 + a, b, 0.11)
        for a in (0.83, 3.29) if k == 0 else (0.6, 3.4):
            c.arrow((x0 + a, 3.35 if k == 0 else 3.6), (x0 + a, 2.2), color=WATER, width=1.6)
    words(c, 11.15, 2.55, "water", WATER, size=FINE)


@figure("e2-09-carbon-pore", size=(FULL, 2.6), kind="drawing",
        alt="A pore between two dark walls of carbon, filled with water. Two flat ring molecules lie on the walls. A nitrate ion with a minus sign floats in the middle, with small water molecules around it, and an arrow shows that it goes on.")
def pore(c):
    page(c, FULL, 2.6)
    c.polygon([(0.3, 0.5), (9.6, 0.5), (9.6, 6.1), (0.3, 6.1)], color=None, fill=WET, layer=FILL)
    x = np.linspace(0.3, 9.6, 60)
    low = [(u, 1.55 + 0.22 * math.sin(1.7 * u)) for u in x]
    high = [(u, 5.05 + 0.22 * math.sin(1.3 * u + 1)) for u in x]
    c.polygon([(0.3, 0.5), *low, (9.6, 0.5)], color=None, fill="#4B5563", layer=FILL)
    c.polygon([(0.3, 6.1), *high, (9.6, 6.1)], color=None, fill="#4B5563", layer=FILL)
    words(c, 4.95, 0.92, "carbon", "white")
    words(c, 4.95, 5.68, "carbon", "white")
    for a, b, turn in ((2.35, 1.97, -13), (7.6, 4.6, -9), (5.95, 1.8, 11)):
        flat(c, a, b, turn)
    a, b = 4.7, 3.35
    c.circle((a, b), 0.4, color=STUFF, fill="white", width=1.2)
    words(c, a, b, r"$\mathrm{NO_3^-}$", STUFF, size=FINE)
    for k in range(7):
        t = 2 * math.pi * k / 7
        u, v = a + 0.74 * math.cos(t), b + 0.74 * math.sin(t)
        c.circle((u, v), 0.13, color="#B91C1C", fill="#FCA5A5", width=0.6)
        for s in (-1, 1):                                          # the hydrogen atoms look to the negative ion
            w = t + math.pi + s * 0.9
            c.circle((u + 0.16 * math.cos(w), v + 0.16 * math.sin(w)), 0.07, color=GREY, fill="white", width=0.5)
    c.arrow((5.75, 3.35), (7.6, 3.35), color=STUFF, width=1.5)
    c.segment((9.8, 4.55), (8.3, 4.55), color=GREY, width=0.7)
    lines(c, 9.9, 4.75, ("a molecule that mixes", "badly with water", "lies on the wall"), 0.44, size=FINE)
    c.segment((9.8, 2.6), (5.55, 3.0), color=GREY, width=0.7)
    lines(c, 9.9, 2.8, ("nitrate keeps its", "coat of water and", "goes on"), 0.44, size=FINE)


def flat(c, x, y, turn):
    """Two rings from the side: a flat molecule that lies on a wall."""
    t = math.radians(turn)
    at = lambda u, v: (x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t))
    for s in (-0.42, 0.42):
        c.path([at(s + 0.42 * math.cos(math.pi * k / 3), 0.13 * math.sin(math.pi * k / 3)) for k in range(6)], closed=True, color=INK, fill="#FDE68A", width=1.2)
