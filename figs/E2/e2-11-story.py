"""E2, Chapter 11: the pictures that tell. The hedge, the pan, the enzyme, the marsh, the pike, the shelf, the dust, the labels and the lab."""

from _e2_11 import (
    AIR,
    BLUE,
    COMPUTED,
    FINE,
    FLUOR,
    FULL,
    GREY,
    INK,
    LIFE,
    SKY,
    SOIL,
    STUFF,
    WATER,
    WET,
    bag,
    card,
    dots,
    figure,
    fish,
    ground,
    leaf,
    math,
    np,
    page,
    room,
    sign,
    spread,
    struck,
    sun,
    tint,
    tool,
    words,
)


def hedge(c, x0, x1, y, bare=False):
    """A hedge from x0 to x1 that stands on y, with twigs, and with leaves unless it is bare."""
    rng = np.random.default_rng(5)
    for x in np.arange(x0 + 0.25, x1, 0.42):
        top = y + 2.5 + 0.35 * rng.random()
        c.segment((x, y), (x + 0.1, top), color="#78350F", width=1.4)
        for k in range(4):
            v = y + 0.7 + 0.5 * k
            s = 1 if rng.random() > 0.5 else -1
            c.segment((x + 0.03 * k, v), (x + s * 0.36, v + 0.32), color="#78350F", width=0.8)
            if not bare or k == 0:
                c.circle((x + s * 0.36, v + 0.32), 0.13, color="#B45309" if not bare else LIFE, fill=tint("#D97706" if not bare else LIFE, 0.3), width=0.6)


@figure("e2-11-opening-leaf-and-bag", size=(FULL, 2.9), kind="story",
        alt="Two pictures of the same hedge. Left, autumn: a brown leaf and a plastic bag hang in it. Right, spring: of the leaf only its ribs are left, and the bag hangs there as before. A large question mark stands between the pictures.")
def opening(c):
    page(c, FULL, 2.9)
    for x0, name in ((0.3, "autumn"), (7.36, "spring")):
        x1 = x0 + 5.8
        room(c, x0, 0.9, x1, 6.4, SKY, None)
        ground(c, x0, x1, 0.9, SOIL)
        hedge(c, x0 + 0.35, x1 - 0.55, 0.9, bare=name == "spring")
        leaf(c, x0 + 1.55, 4.05, 0.85, 25, holes=name == "spring")
        bag(c, x0 + 4.1, 2.75, 1.15)
        words(c, (x0 + x1) / 2, 6.8, rf"\textbf{{{name}}}")
        words(c, x0 + 1.55, 5.0, "leaf", size=FINE)
        words(c, x0 + 4.1, 4.85, "bag", size=FINE)
    words(c, 6.73, 3.4, r"\Huge\textbf{?}", STUFF)


def ball(c, x, y, r, ink, letter=""):
    c.circle((x, y), r, color=ink, fill=tint(ink, 0.55), width=1.0)
    if letter:
        words(c, x, y, letter)


@figure("e2-11-three-views-strong-bond", size=(FULL, 2.6), kind="three-views",
        alt="Three views. What you see: a round drop of water on a dark pan. The particles: a zigzag of carbon atoms with fluorine atoms above and below all along. The symbols: C with F, 485 kilojoules per mole, and C with C, 347 kilojoules per mole.")
def views(c):
    page(c, FULL, 2.6)
    for x0, x1, name in ((0.15, 4.3, "what you see"), (4.6, 8.85, "the particles"), (9.15, 13.3, "the symbols")):
        card(c, x0, 0.3, x1, 5.5)
        words(c, (x0 + x1) / 2, 6.0, rf"\textbf{{{name}}}")
    c.polygon([(0.6, 1.9), (3.3, 1.9), (3.55, 2.6), (0.35, 2.6)], fill="#374151", color=INK, width=1.0)
    c.segment((3.45, 2.4), (4.2, 2.75), color=INK, width=4.0)
    c.circle((1.9, 3.12), 0.55, color=WATER, fill=tint(BLUE, 0.4), width=1.2)
    c.circle((1.72, 3.32), 0.1, color=None, fill="white")
    words(c, 2.2, 1.2, "a drop on a coated pan", size=FINE)
    xs = np.linspace(5.05, 8.4, 7)
    p = [(x, 2.95 + (0.24 if k % 2 else -0.24)) for k, x in enumerate(xs)]
    c.path(p, color=INK, width=2.0)
    for k, (x, y) in enumerate(p):
        s = 1 if k % 2 else -1
        for d in (-0.17, 0.17):
            c.segment((x, y), (x + d, y + s * 0.7), color=INK, width=1.0)
            ball(c, x + d, y + s * 0.74, 0.2, FLUOR)
        ball(c, x, y, 0.2, "#4B5563")
    ball(c, 5.4, 1.1, 0.16, "#4B5563")
    words(c, 5.68, 1.1, "carbon", pos="right", size=FINE)
    ball(c, 7.05, 1.1, 0.16, FLUOR)
    words(c, 7.33, 1.1, "fluorine", pos="right", size=FINE)
    for y, a, e, ink in ((3.9, "C--F", "485 kJ/mol", STUFF), (2.2, "C--C", "347 kJ/mol", INK)):
        words(c, 11.2, y + 0.3, rf"\large\textbf{{{a}}}", ink)
        words(c, 11.2, y - 0.3, e, ink)


def pair(c, x, y, s, handle=True):
    """A molecule of two balls. The handle between them is a wide pale stripe."""
    a, b = (x - 0.62 * s, y), (x + 0.62 * s, y)
    c.segment(a, b, color=INK, width=2.0)
    if handle:
        c.polygon([(x, y - 0.3 * s), (x + 0.26 * s, y), (x, y + 0.3 * s), (x - 0.26 * s, y)], fill="#FDE68A", color="#B45309", width=1.1)
    ball(c, *a, 0.34 * s, STUFF)
    ball(c, *b, 0.34 * s, STUFF)


@figure("e2-11-tool-and-handle", size=(FULL, 3.1), kind="drawing",
        alt="Two rows with three pictures each. Above, a round enzyme with a pocket meets a molecule that has a pointed handle in its middle, the handle sits in the pocket, and the molecule comes out in two pieces. Below, the same enzyme meets a molecule without this handle, it does not sit in the pocket, and it leaves whole.")
def handles(c):
    page(c, FULL, 3.1)
    for y, handle in ((5.4, True), (1.7, False)):
        for k, x in enumerate((2.0, 6.73, 11.4)):
            tool(c, x, y, 0.95)
            if k < 2:
                c.arrow((x + 1.75, y - 0.4), (x + 2.95, y - 0.4), color=GREY, width=1.3)
        up = (1.15, 0.27 if handle else 0.55)
        for x, u in ((2.0, up[0]), (6.73, up[1])):
            pair(c, x, y + u, 0.95, handle)
        if handle:
            for s in (-1, 1):
                ball(c, 11.4 + s * 0.95, y + 1.1, 0.32, STUFF)
                c.segment((11.4 + s * 0.63, y + 1.1), (11.4 + s * 0.4, y + 1.1), color=INK, width=2.0)
        else:
            pair(c, 11.4, y + 1.15, 0.95, False)
        words(c, 0.1, y + 2.0, r"\textbf{with a handle that fits}" if handle else r"\textbf{without this handle}", pos="right")
        words(c, 13.3, y + 2.0, "in two pieces" if handle else "nothing happens", STUFF, pos="left", size=FINE)


def gull(c, x, y, s=1.0):
    """A gull that flies to the left."""
    t = np.linspace(0, 1, 24)
    c.polygon([(x - 0.75 * s + 1.35 * s * k, y + 0.2 * s * math.sin(math.pi * k) ** 0.7) for k in t] + [(x + 0.6 * s - 1.35 * s * k, y - 0.17 * s * math.sin(math.pi * k)) for k in t],
              fill="white", color=INK, width=1.0)
    for d in (-1, 1):
        wing = [(x - 0.1 * s, y + 0.12 * s), (x + (0.05 + 0.35 * d) * s, y + 0.75 * s), (x + (0.25 + 1.0 * d) * s, y + 0.95 * s), (x + 0.28 * s, y + 0.1 * s)]
        c.polygon(wing, fill="#CBD5E1", color=INK, width=0.9)
    c.polygon([(x - 0.72 * s, y + 0.06 * s), (x - 1.0 * s, y - 0.04 * s), (x - 0.7 * s, y - 0.06 * s)], fill="#F59E0B", color=INK, width=0.6)
    c.point((x - 0.55 * s, y + 0.07 * s), color=INK, r=0.8)


def plankton(c, x, y, s=1.0):
    for dx, dy, r in ((-0.45, 0.15, 0.13), (0.05, 0.3, 0.1), (0.4, 0.05, 0.14), (-0.1, -0.2, 0.12), (0.28, -0.35, 0.08), (-0.5, -0.3, 0.08)):
        c.circle((x + s * dx, y + s * dy), s * r, color=LIFE, fill=tint(LIFE, 0.6), width=0.8)
        for a in range(0, 360, 60):
            u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
            c.segment((x + s * (dx + r * u[0]), y + s * (dy + r * u[1])), (x + s * (dx + 1.6 * r * u[0]), y + s * (dy + 1.6 * r * u[1])), color=LIFE, width=0.6)


@figure("e2-11-food-chain", size=(FULL, 2.4), kind="drawing",
        alt="A chain from left to right: plankton with the number 0.04, a small fish, a larger fish, and a gull in the air with the number 75. Arrows mean: is eaten by. The two fish have no number.")
def food(c):
    page(c, FULL, 2.4)
    room(c, 0.2, 0.3, 13.26, 3.3, WET, None)
    room(c, 0.2, 3.3, 13.26, 5.9, SKY, None)
    plankton(c, 1.6, 2.0, 1.1)
    fish(c, 5.0, 2.0, 0.42)
    fish(c, 8.2, 2.0, 0.72)
    gull(c, 11.6, 4.1, 0.95)
    for p, q in (((2.6, 2.0), (4.25, 2.0)), ((5.95, 2.0), (7.2, 2.0)), ((9.5, 2.3), (10.75, 3.7))):
        c.arrow(p, q, color=INK, width=1.2)
    words(c, 3.4, 2.4, "is eaten by", size=FINE)
    for x, y, a in ((1.6, 0.75, "plankton"), (5.0, 0.75, "small fish"), (8.2, 0.75, "larger fish"), (11.6, 3.55, "gull")):
        words(c, x, y, a, size=FINE)
    words(c, 1.6, 3.7, r"\textbf{0.04}", STUFF)
    words(c, 11.6, 5.5, r"\textbf{75}", STUFF)
    words(c, 0.4, 5.5, "DDT and its products, parts in a million", STUFF, pos="right", size=FINE)


@figure("e2-11-eat-much-lose-little", size=(FULL, 2.7), kind="particles",
        alt="Left ten small fish, each with one red dot. An arrow leads into a large pike in the middle, and ten red dots lie in it. Two wide arrows leave the pike upwards, carbon dioxide and water. A thin arrow to the right leads to a little new fish.")
def eat(c):
    page(c, FULL, 2.7)
    for k in range(10):
        x, y = 0.75 + 1.45 * (k % 2) + 0.2 * (k // 2 % 2), 5.9 - 1.08 * (k // 2)
        fish(c, x, y, 0.36)
        dots(c, [(x + 0.12, y)], 2.4)
    words(c, 1.7, 0.45, "ten small fish", size=FINE)
    c.arrow((3.35, 3.0), (4.4, 3.0), color=INK, width=1.6)
    fish(c, 6.7, 3.0, 1.85)
    got = spread(10, 5.9, 2.65, 8.0, 3.4, 4, 0.34)
    assert len(got) == 10
    dots(c, got, 2.4)
    words(c, 6.9, 0.95, "all ten dots are in the pike", STUFF, size=FINE)
    for x, said in ((6.0, "carbon dioxide"), (8.1, "water")):
        c.arrow((x, 4.15), (x, 5.55), color=AIR if x < 7 else WATER, width=4.5)
        words(c, x, 6.05, said, AIR if x < 7 else WATER)
    c.arrow((10.0, 3.0), (11.1, 3.0), color=LIFE, width=1.4)
    fish(c, 11.9, 3.0, 0.42)
    words(c, 11.95, 2.2, "a little new pike", LIFE, size=FINE)


@figure("e2-11-cover-of-1962", size=(FULL, 2.3), kind="drawing",
        alt="A shelf with a row of books of different height. One of them is pulled out halfway and stands in front of the others. On its cover is written 1962, Rachel Carson, Silent Spring.")
def shelf(c):
    page(c, FULL, 2.3)
    c.polygon([(0.4, 0.5), (13.06, 0.5), (13.06, 0.85), (0.4, 0.85)], fill="#C8A27A", color="#78350F", width=1.0)
    rng = np.random.default_rng(11)
    x = 0.8
    inks = ("#94A3B8", "#A8A29E", "#B9C4A2", "#C4A9A9", "#9FB4C7")
    k = 0
    while x < 12.3:
        if 5.0 < x < 8.4:
            x = 8.5
        w, h = 0.36 + 0.3 * rng.random(), 3.0 + 0.9 * rng.random()
        c.polygon([(x, 0.85), (x + w, 0.85), (x + w, 0.85 + h), (x, 0.85 + h)], fill=inks[k % 5], color=INK, width=0.8)
        for f in (0.12, 0.84):
            c.segment((x, 0.85 + f * h), (x + w, 0.85 + f * h), color="white", width=1.0)
        x += w + 0.04
        k += 1
    c.polygon([(5.35, 0.6), (5.75, 0.6), (5.75, 5.2), (5.35, 5.1)], fill=tint(LIFE, 0.1), color=INK, width=1.0)
    c.polygon([(5.75, 0.6), (8.25, 0.6), (8.25, 5.2), (5.75, 5.2)], fill=tint(LIFE, 0.55), color=INK, width=1.2)
    words(c, 7.0, 4.3, r"\textbf{Silent Spring}")
    words(c, 7.0, 3.6, "Rachel Carson", size=FINE)
    words(c, 7.0, 1.3, "1962", size=FINE)


@figure("e2-11-bag-becomes-dust", size=(FULL, 1.9), kind="drawing",
        alt="Five squares of the same size in a row. The first is whole. The next ones are cut in half in both directions once, twice, three and four times, so they have 4, 16, 64 and 256 pieces.")
def dust(c):
    page(c, FULL, 1.9)
    for k in range(5):
        n, x0 = 2**k, 0.35 + 2.62 * k
        side, gap = 1.95, 0.0 if k == 0 else 0.045
        s = (side - gap * (n - 1)) / n
        for i in range(n):
            for j in range(n):
                a, b = x0 + i * (s + gap), 1.75 + j * (s + gap)
                c.polygon([(a, b), (a + s, b), (a + s, b + s), (a, b + s)], fill=tint(STUFF, 0.6), color=STUFF if k < 3 else None, width=0.6)
        words(c, x0 + side / 2, 1.3, "1 piece" if k == 0 else f"{n * n} pieces")
        wide = ("10 mm", "5 mm", "2.5 mm", "1.25 mm", "about 0.6 mm")[k]
        assert abs(10 / n - float(wide.split()[-2])) < 0.03
        words(c, x0 + side / 2, 0.8, wide, GREY, size=FINE)
        if k < 4:
            c.arrow((x0 + side + 0.12, 2.72), (x0 + side + 0.56, 2.72), color=INK, width=1.0)
    words(c, 0.35, 0.25, "width of one piece; the mass of all pieces together stays the same", GREY, pos="right", size=FINE)


@figure("e2-11-sunlight-on-polystyrene", size=(FULL, 2.7), kind="structure",
        alt="Left a chain of carbon with a ring on each second carbon atom, and the hydrogen atom beside each ring is marked. Light falls on it. Right two arrows from the foam: carbon dioxide after centuries, and small molecules in the water after decades.")
def light(c):
    page(c, FULL, 2.7)
    sun(c, 0.9, 6.0, 0.4)
    xs = [1.0 + 0.82 * k for k in range(7)]
    p = [(x, 3.55 if k % 2 == 0 else 3.1) for k, x in enumerate(xs)]
    c.path(p, color=INK, width=1.4)
    for (x, y), s in ((p[0], -1), (p[-1], 1)):
        c.segment((x, y), (x + s * 0.45, y - 0.22), color=INK, width=1.4, dash="dotted")
    for k in (1, 3, 5):
        x, y = p[k]
        c.segment((x, y), (x, y - 0.75), color=INK, width=1.4)
        ring = [(x + 0.5 * math.cos(math.radians(a)), y - 1.25 + 0.5 * math.sin(math.radians(a))) for a in range(90, 450, 60)]
        c.path(ring, closed=True, color=INK, width=1.4)
        m = (x, y - 1.25)
        for i in (0, 2, 4):
            a, b = ring[i], ring[(i + 1) % 6]
            q = [(m[0] + 0.76 * (u - m[0]), m[1] + 0.76 * (v - m[1])) for u, v in (a, b)]
            c.segment(*q, color=INK, width=1.2)
        c.circle((x + 0.0, y + 0.85), 0.23, color=STUFF, fill=tint(STUFF, 0.75), width=1.1)
        c.segment((x, y), (x, y + 0.62), color=INK, width=1.2)
        words(c, x, y + 0.85, "H", STUFF)
        a = (x - 0.95, y + 2.5)
        c.arrow(a, (x - 0.32, y + 1.25), color="#B45309", width=1.4, dash="dashed")
    words(c, 1.75, 6.0, "light", "#B45309", pos="right", size=FINE)
    words(c, 3.4, 0.35, "oxygen begins at the marked H", STUFF, size=FINE)
    room(c, 7.6, 1.0, 13.2, 2.9, WET, None)
    c.segment((7.6, 2.9), (13.2, 2.9), color=WATER, width=1.1)
    c.rounded_rect(8.2, 2.62, 9.6, 3.3, 0.1, color=INK, width=1.0, fill="white")
    words(c, 8.9, 2.97, "foam", size=FINE)
    c.arrow((9.2, 3.5), (10.1, 4.9), color=AIR, width=1.8)
    words(c, 10.35, 5.35, "carbon dioxide", AIR, pos="right")
    words(c, 10.35, 4.85, "in centuries", pos="right", size=FINE)
    c.arrow((9.75, 2.75), (10.6, 2.05), color=WATER, width=1.8)
    words(c, 10.75, 2.2, "small molecules", WATER, pos="right", size=FINE)
    words(c, 10.75, 1.7, "in decades", pos="right", size=FINE)


@figure("e2-11-counted-and-guessed", size=(FULL, 2.9), kind="graph",
        alt="A line from counted to computed with four cards on it. Pieces in nets, 6136 hauls, and things under six bridges in Amsterdam stand at the left, near counted. What leaves the rivers of Europe and all the waste since 1950 stand at the right, near computed with a model.")
def counted(c):
    page(c, FULL, 2.9)
    c.arrow((0.7, 3.6), (12.9, 3.6), color=INK, width=1.6, both=True)
    words(c, 0.4, 3.1, "somebody counted pieces", pos="right", size=FINE)
    words(c, 9.0, 3.1, "somebody computed it", pos="left", size=FINE)
    words(c, 9.0, 2.65, "with a model", pos="left", size=FINE)
    for x, up, head, more, ink in ((2.4, 1, "pieces in nets", ("6136 hauls, 1986 to 2008,", "in 60 percent of them plastic"), INK),
                                   (4.7, -1, "things under bridges", ("six bridges in", "Amsterdam"), INK),
                                   (9.3, 1, "the rivers of Europe", ("20 of 3600 thousand tonnes", "a year reach the sea"), COMPUTED),
                                   (11.1, -1, "all the waste", ("1950 to 2015,", "6300 million tonnes"), COMPUTED)):
        y = 5.75 if up > 0 else 1.35
        w = 2.15 if up > 0 else 1.75
        c.segment((x, 3.6), (x, y - up * 0.85), color=ink, width=0.9)
        c.point((x, 3.6), color=ink, r=3.2, hollow=ink == COMPUTED)
        card(c, x - w, y - 0.85, x + w, y + 0.85, ink)
        words(c, x, y + 0.45, rf"\textbf{{{head}}}", ink, size=FINE)
        for k, t in enumerate(more):
            words(c, x, y - 0.03 - 0.42 * k, t, size=FINE)


@figure("e2-11-same-bag-four-places", size=(FULL, 2.8), kind="drawing",
        alt="Four places with the same bag. In the sea: gone within three months. In the soil: still there after 27 months, but it tears. In the open air: in pieces after nine months. In a composting plant: a dashed bag with a question mark, not tried in this study.")
def places(c):
    page(c, FULL, 2.8)
    for k, (name, one, two) in enumerate((("in the sea", "gone within", "3 months"), ("in the soil", "there after 27", "months, but it tears"), ("in the open air", "in pieces", "after 9 months"),
                                          ("in a compost plant", "not tried", "in this study"))):
        x0 = 0.15 + 3.33 * k
        x1, m = x0 + 3.13, x0 + 1.565
        sky, y = SKY, 2.0
        room(c, x0, y, x1, 5.9, sky, None)
        words(c, m, 6.4, rf"\textbf{{{name}}}", size=FINE)
        if k == 0:
            room(c, x0, y, x1, 5.1, WET, None)
            c.segment((x0, 5.1), (x1, 5.1), color=WATER, width=1.1)
            c.path([(m - 0.6, 2.9), (m + 0.6, 2.9), (m + 0.64, 3.9), (m + 0.55, 4.4), (m + 0.3, 4.4), (m + 0.27, 3.95), (m - 0.27, 3.95), (m - 0.3, 4.4), (m - 0.55, 4.4), (m - 0.64, 3.9)],
                   closed=True, color=GREY, width=0.9, dash="dotted")
        elif k == 1:
            room(c, x0, y, x1, 4.9, tint(SOIL, 0.6), None)
            c.segment((x0, 4.9), (x1, 4.9), color=SOIL, width=1.1)
            bag(c, m, 2.9, 1.0, torn=True)
        elif k == 2:
            c.segment((x0 + 0.2, 5.4), (x1 - 0.2, 5.4), color=INK, width=1.0)
            for p in spread(16, m - 0.95, 2.3, m + 0.95, 4.9, 7, 0.4):
                r = 0.13
                c.polygon([(p[0] - r, p[1] - r), (p[0] + 1.2 * r, p[1] - 0.6 * r), (p[0] + 0.4 * r, p[1] + r)], fill="#F3F4F6", color=INK, width=0.7)
        else:
            room(c, x0, y, x1, 3.0, tint("#78350F", 0.55), None)
            c.path([(m - 0.6, 3.0), (m + 0.6, 3.0), (m + 0.64, 4.0), (m + 0.55, 4.5), (m + 0.3, 4.5), (m + 0.27, 4.05), (m - 0.27, 4.05), (m - 0.3, 4.5), (m - 0.55, 4.5), (m - 0.64, 4.0)],
                   closed=True, color=INK, width=1.0, dash="dashed")
            words(c, m, 3.5, r"\large\textbf{?}", STUFF)
        for i, t in enumerate((one, two)):
            words(c, m, 1.45 - 0.48 * i, t, GREY if k == 3 else STUFF, size=FINE)


@figure("e2-11-label-with-four-questions", size=(FULL, 2.6), kind="drawing",
        alt="Two invented labels. The left one says only: 100 percent biodegradable, friendly to nature. The right one says: Where, in an industrial composting plant. How warm, at 58 degrees Celsius. How long, within 12 weeks. How far, 90 percent of the carbon becomes carbon dioxide.")
def label(c):
    page(c, FULL, 2.6)
    card(c, 0.3, 0.9, 5.1, 5.6, STUFF, tint(LIFE, 0.88), 1.3)
    leaf(c, 2.7, 4.6, 0.62, 25, LIFE)
    words(c, 2.7, 3.35, r"\large\textbf{100\,\%}")
    words(c, 2.7, 2.7, r"\large\textbf{biodegradable}")
    words(c, 2.7, 1.75, "friendly to nature", size=FINE)
    words(c, 2.7, 6.1, "a word", STUFF)
    words(c, 2.7, 0.4, "Where? How warm? How long?", STUFF, size=FINE)
    card(c, 5.7, 0.9, 13.16, 5.6, COMPUTED, "white", 1.3)
    words(c, 9.4, 6.1, "an answer to four questions", COMPUTED)
    for k, (q, a) in enumerate((("where?", "in an industrial composting plant"), ("how warm?", r"at 58\,°C"), ("how long?", "within 12 weeks"),
                                ("how far?", r"90\,\% of its carbon is then CO$_2$"))):
        y = 4.95 - 1.1 * k
        words(c, 7.7, y, q, COMPUTED, pos="left")
        words(c, 7.95, y, a, pos="right", size=FINE)
        if k:
            c.segment((6.0, y + 0.55), (12.86, y + 0.55), color=tint(GREY, 0.6), width=0.5)
    words(c, 9.4, 0.4, "somebody can check this", COMPUTED, size=FINE)


@figure("e2-11-error-gone-in-a-week", size=(FULL, 2.6), kind="drawing",
        alt="Left, struck out: a bag, an arrow with seven days, and an empty place. Right two rows for the same bag. In the sea: a bag, an arrow with three months, an empty place. In the soil: a bag, an arrow with 27 months, and the bag is still there.")
def error(c):
    page(c, FULL, 2.6)
    for x0, x1, name in ((0.2, 5.3, "the wrong picture"), (5.9, 13.26, "one kind of bag, two places")):
        card(c, x0, 0.4, x1, 5.6)
        words(c, (x0 + x1) / 2, 6.1, name)

    def empty(x, y, s):
        w = 0.6 * s
        c.path([(x - w, y), (x + w, y), (x + 1.06 * w, y + 1.0 * s), (x + 0.92 * w, y + 1.5 * s), (x - 0.92 * w, y + 1.5 * s), (x - 1.06 * w, y + 1.0 * s)], closed=True, color=GREY, width=0.8, dash="dotted")

    bag(c, 1.3, 2.2, 1.0)
    c.arrow((2.15, 2.9), (3.35, 2.9), color=INK, width=1.3)
    words(c, 2.75, 4.15, "7 days", size=FINE)
    empty(4.2, 2.2, 1.0)
    struck(c, 0.5, 0.75, 5.0, 5.25)
    for y, name, said, gone, ink in ((3.45, "sea", "3 months", True, WATER), (0.85, "soil", "27 months", False, SOIL)):
        words(c, 6.2, y + 0.75, name, ink, pos="right")
        bag(c, 8.1, y, 1.0)
        c.arrow((9.0, y + 0.7), (11.1, y + 0.7), color=INK, width=1.3)
        words(c, 10.05, y + 1.1, said, size=FINE)
        if gone:
            empty(12.1, y, 1.0)
        else:
            bag(c, 12.1, y, 1.0, torn=True)


def glass(c, x, y, w=1.7, h=2.6, level=0.72):
    c.polygon([(x - 0.42 * w, y), (x + 0.42 * w, y), (x + (0.42 + 0.08 * level) * w, y + level * h), (x - (0.42 + 0.08 * level) * w, y + level * h)], fill=WET, color=None)
    c.path([(x - 0.5 * w, y + h), (x - 0.42 * w, y), (x + 0.42 * w, y), (x + 0.5 * w, y + h)], color=INK, width=1.4)
    return y + level * h


@figure("e2-11-lab-four-papers", size=(FULL, 2.6), kind="apparatus",
        alt="Five glasses in a row. In the first toilet paper has become a cloud of small pieces in the water. In the second a square of kitchen paper is soft and whole. In the third a square of coffee filter is whole, and in the fourth a square of writing paper. The fifth has no water, and a coffee filter stands in it.")
def lab(c):
    page(c, FULL, 2.6)
    names = (("toilet paper", "a cloud"), ("kitchen paper", "soft, whole"), ("coffee filter", "whole"), ("writing paper", "whole"), ("the fifth glass", "with a filter in it"))
    ground(c, 0.1, 13.36, 1.75, GREY, 0.15)
    for k, name in enumerate(names):
        x = 1.5 + 2.62 * k
        glass(c, x, 1.75, 1.9, 3.0, 0.72 if k < 4 else 0.0)
        words(c, x, 1.15, name[0], size=FINE)
        words(c, x, 0.7, name[1], size=FINE)
        if k == 0:
            for p in spread(46, x - 0.65, 2.0, x + 0.65, 3.75, 3, 0.16):
                c.circle(tuple(p), 0.055, color=GREY, fill="white", width=0.6)
        elif k < 4:
            a = math.radians((14, 9, 6)[k - 1])
            q = [(x + u * math.cos(a) - v * math.sin(a), 2.8 + u * math.sin(a) + v * math.cos(a)) for u, v in ((-0.52, -0.6), (0.52, -0.6), (0.52, 0.6), (-0.52, 0.6))]
            c.polygon(q, fill="#E7D3B1" if k == 2 else "white", color="#92600A" if k == 2 else GREY if k == 1 else INK, width=0.9)
            if k == 1:
                dots(c, [(x + u, 2.8 + v) for u in (-0.25, 0, 0.25) for v in (-0.3, 0, 0.3)], 0.7, GREY)
        else:
            c.polygon([(x - 0.3, 1.95), (x + 0.3, 1.95), (x + 0.68, 4.25), (x - 0.68, 4.25)], fill="#E7D3B1", color="#92600A", width=1.0)
            for s in (-0.35, 0, 0.35):
                c.segment((x + 0.45 * s, 2.0), (x + s, 4.2), color="#92600A", width=0.5)
    words(c, 6.73, 0.2, "after one minute of stirring, what we expect", GREY, size=FINE)
    words(c, 6.73, 5.5, "LAB, do not drink", STUFF)


@figure("e2-11-summary-lasting", size=(FULL, 3.0), kind="drawing",
        alt="Four questions in a row, joined by arrows: how strong are the bonds, is there a handle, is there a tool that fits, is the place right for it. Below, a second row: how fast does the body lose it. Slowly, then it rises along the chain. Fast, then it does not.")
def summary(c):
    page(c, FULL, 3.0)
    for k, (head, one, two) in enumerate((("bond", "How strong", "is it?"), ("handle", "Can something", "get hold?"), ("tool", "Is there an", "enzyme for it?"), ("place", "Is it warm, wet,", "light, alive?"))):
        x = 1.75 + 3.33 * k
        card(c, x - 1.45, 3.75, x + 1.45, 7.0, COMPUTED)
        words(c, x, 4.9, one, size=FINE)
        words(c, x, 4.45, two, size=FINE)
        if k < 3:
            c.arrow((x + 1.5, 5.4), (x + 1.83, 5.4), color=INK, width=1.2)
        if k == 0:
            c.segment((x - 0.4, 6.1), (x + 0.4, 6.1), color=INK, width=2.4)
            ball(c, x - 0.45, 6.1, 0.26, "#4B5563")
            ball(c, x + 0.45, 6.1, 0.26, FLUOR)
        elif k == 1:
            pair(c, x, 6.1, 0.75)
        elif k == 2:
            tool(c, x, 6.52, 0.42)
        else:
            sun(c, x - 0.6, 6.15, 0.2)
            sign(c, "water", x + 0.05, 6.1, 0.24)
            sign(c, "soil", x + 0.72, 6.1, 0.24)
        words(c, x, 5.45, rf"\textbf{{{head}}}", COMPUTED)
    card(c, 0.3, 0.35, 5.0, 2.7, STUFF)
    words(c, 2.65, 2.15, r"\textbf{loss from the body}", STUFF)
    words(c, 2.65, 1.5, "How fast does it leave", size=FINE)
    words(c, 2.65, 1.05, "an animal?", size=FINE)
    c.arrow((11.75, 3.65), (5.1, 2.35), color=INK, width=1.1)
    for y, a, b in ((2.0, "slowly", "it rises along the food chain"), (0.95, "fast", "it does not rise")):
        c.arrow((5.15, 1.5), (6.1, y), color=STUFF, width=1.1)
        words(c, 6.25, y, rf"\textbf{{{a}}}", pos="right")
        words(c, 7.75, y, b, pos="right", size=FINE)

