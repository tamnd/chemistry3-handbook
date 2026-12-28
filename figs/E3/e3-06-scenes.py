"""E3, Chapter 6, the pictures: the apple and its rooms, the ways to stop the enzyme, the jelly, the cheese, the two labs."""

import itertools

from _e3_06 import (
    BACK,
    CORK,
    FULL,
    GELATINE,
    GREY,
    INK,
    LEAF,
    MARK,
    PALE,
    PROTEIN,
    RIGHT,
    SUGAR,
    WATER,
    WRONG,
    YELLOW,
    W,
    apple,
    bent,
    best,
    bowl_of,
    card,
    cell,
    cross,
    enzyme,
    figure,
    half,
    hill,
    hook,
    knot,
    lemon,
    lines,
    math,
    np,
    oxygen,
    page,
    phenol,
    quinone,
    random,
    slice_,
    strand,
    tint,
    way,
    words,
)

O2 = r"O\textsubscript{2}"


@figure("e3-06-opening-apple-and-jelly", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left, a whole red apple and a cut half that is brown. Right, two tilted glass bowls with cubes of pineapple. In the bowl with fresh fruit the surface is "
            "level like water. In the bowl with fruit from a tin the surface is tilted with the bowl.")
def opening(c):
    """E3, Chapter 6, fig:cut-opening."""
    page(c, FULL, 2.4)
    apple(c, 1.55, 3.3, 1.2)
    half(c, 4.6, 3.3, 1.2, 3.0)
    words(c, 1.55, 1.35, "whole: two weeks")
    words(c, 4.6, 1.35, "cut: one hour")
    c.segment((6.5, 1.0), (6.5, 5.4), color="light", width=1.0)
    bowl_of(c, 8.55, 2.35, 2.9, 1.5, 22, firm=False)
    bowl_of(c, 12.0, 2.35, 2.9, 1.5, 22, firm=True)
    words(c, 8.4, 5.0, "a liquid", color=PALE)
    words(c, 11.7, 5.0, "a jelly", color=PALE)
    words(c, 8.4, 1.35, "fresh pineapple")
    words(c, 11.7, 1.35, "pineapple from a tin")


def puddle(c, x0, y0, x1, y1, seed=3, n=(5, 7, 7, 0), color="#F7FBEF", edge=LEAF):
    """One film with enzymes, phenols, oxygen and quinones in it."""
    q = random.Random(seed)
    c.rounded_rect(x0, y0, x1, y1, 0.16, fill=color, color=edge, width=1.0, dash="dashed", layer=BACK)
    spots = []
    for what, m in zip((enzyme, phenol, oxygen, quinone), n, strict=True):
        for _ in range(m):
            for _ in range(400):
                p = (q.uniform(x0 + 0.3, x1 - 0.3), q.uniform(y0 + 0.28, y1 - 0.28))
                if all(math.dist(p, s) > 0.47 for s in spots):
                    break
            spots.append(p)
            what(c, *p, **({"r": 0.17, "turn": q.uniform(0, 360)} if what is enzyme else {}))


@figure("e3-06-cut-and-uncut", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Two plant cells three times. Whole: ochre rings sit in the large blue room and red enzymes in small rooms below, with blue oxygen in the gap between the cells. "
            "The knife: a blade goes through both cells. A minute later: enzymes, ochre rings, oxygen and some yellow quinones lie mixed in one film.")
def cut(c):
    """E3, Chapter 6, fig:cut-story."""
    page(c, FULL, 2.75)
    for k in range(2):
        cell(c, 1.05 + 2.1 * k, 3.75, 1.75, 2.4, seed=k)
    for y in (2.9, 3.6, 4.3, 5.0):
        oxygen(c, 2.1, y, 0.07, 80)
    for k in range(2):
        cell(c, 5.75 + 2.1 * k, 3.75, 1.75, 2.4, seed=k)
    for y in (3.0, 5.0):
        oxygen(c, 6.8, y, 0.07, 80)
    c.polygon([(4.7, 4.05), (8.35, 3.75), (8.75, 3.95), (4.7, 4.75)], fill="#E5E7EB", color=INK, width=1.0, layer=MARK)
    puddle(c, 9.45, 2.55, 13.3, 4.95, 5, (3, 6, 6, 4))
    for x, y in ((9.9, 5.35), (11.0, 5.25), (12.2, 5.4)):
        oxygen(c, x, y, 0.08, 20)
    words(c, 2.1, 2.0, r"\emph{Whole}")
    words(c, 6.8, 2.0, r"\emph{The knife}")
    words(c, 11.4, 2.0, r"\emph{A minute later}")
    for x, sign, text in ((0.6, "e", "enzyme"), (3.6, "p", "phenol"), (6.4, "o", "oxygen"), (9.2, "q", "quinone")):
        {"e": lambda x=x: enzyme(c, x, 0.8, 0.17), "p": lambda x=x: phenol(c, x, 0.77), "o": lambda x=x: oxygen(c, x, 0.8), "q": lambda x=x: quinone(c, x, 0.8)}[sign]()
        words(c, x + 0.35, 0.8, text, pos="right")


@figure("e3-06-three-views-a-cut-apple", size=(FULL, 2.6), aspect="auto", kind="three-views",
        alt="Three panels. Left, the cut half of an apple with a brown face. In the middle, a film with enzymes, phenols, oxygen and quinones between torn walls. "
            "Right, two C6H4(OH)2 and O2 give two C6H4O2 and two H2O.")
def three_views(c):
    """E3, Chapter 6, fig:cut-three-views."""
    page(c, FULL, 2.6)
    for k, t in enumerate(("what you see", "the particles", "the symbols")):
        x0 = 0.05 + 4.48 * k
        card(c, x0, 0.75, x0 + 4.38, 6.3)
        words(c, x0 + 2.19, 0.35, t, color=PALE)
    half(c, 2.2, 3.4, 1.55, 2.6)
    puddle(c, 4.85, 2.0, 8.6, 5.6, 8, (3, 5, 6, 4))
    for x in (4.95, 8.5):
        c.path([(x + 0.09 * (1 if k % 2 else -1), 1.15 + 0.13 * k) for k in range(7)], color=LEAF, width=1.6)
    words(c, 6.72, 1.35, "torn walls", color=LEAF)
    words(c, 11.2, 4.75, r"2 C\textsubscript{6}H\textsubscript{4}(OH)\textsubscript{2} + " + O2)
    way(c, (11.2, 4.25), (11.2, 3.35))
    words(c, 11.4, 3.8, "PPO", pos="right", color=PROTEIN)
    words(c, 11.2, 2.8, r"2 C\textsubscript{6}H\textsubscript{4}O\textsubscript{2} + 2 H\textsubscript{2}O")
    words(c, 11.2, 1.8, "phenol to quinone", color=PALE)


@figure("e3-06-three-must-meet", size=(FULL * 0.95, 2.3), aspect="auto", kind="drawing",
        alt="Three circles that overlap, with the names enzyme, phenol and oxygen. In the field that all three share stands the word brown. In the fields that only two share stands "
            "the word pale.")
def three(c):
    """E3, Chapter 6, fig:cut-three-partners."""
    page(c, FULL * 0.95, 2.3)
    x, y = 6.4, 2.95
    for (dx, dy), color in (((-1.15, 0.55), PROTEIN), ((1.15, 0.55), SUGAR), ((0, -1.05), "#0284C7")):
        c.circle((x + dx, y + dy), 1.75, fill=tint(color, 0.88), color=color, width=1.6, layer=BACK)
    for (dx, dy), color in (((-1.15, 0.55), PROTEIN), ((1.15, 0.55), SUGAR), ((0, -1.05), "#0284C7")):
        c.circle((x + dx, y + dy), 1.75, color=color, width=1.6)
    core = [(x + u, y + v) for u in np.linspace(-1, 1, 161) for v in np.linspace(-1, 1.2, 161)
            if all(math.hypot(u - dx, v - dy) < 1.70 for dx, dy in ((-1.15, 0.55), (1.15, 0.55), (0, -1.05)))]
    mid = (sum(p[0] for p in core) / len(core), sum(p[1] for p in core) / len(core))
    hull = sorted(core, key=lambda p: math.atan2(p[1] - mid[1], p[0] - mid[0]))
    edge = {}
    for p in hull:
        a = round(math.degrees(math.atan2(p[1] - mid[1], p[0] - mid[0])) / 6)
        if a not in edge or math.dist(p, mid) > math.dist(edge[a], mid):
            edge[a] = p
    c.polygon([edge[a] for a in sorted(edge)], fill="#C08A55", color=None, layer=BACK)
    words(c, mid[0], mid[1], r"\textbf{brown}", color="white")
    enzyme(c, 4.45, 3.75, 0.36, 20)
    phenol(c, 8.35, 3.7, 0.24)
    oxygen(c, 6.4, 0.95, 0.2)
    words(c, 3.2, 4.6, "enzyme", pos="left", color=PROTEIN)
    words(c, 9.6, 4.6, "phenol", pos="right", color=SUGAR)
    words(c, 8.3, 0.95, "oxygen", pos="right", color="#0284C7")
    for u, v in ((0, 1.42), (-1.28, -0.65), (1.28, -0.65)):
        words(c, x + u, y + v, "pale", color=PALE)


@figure("e3-06-check-who-is-missing", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Four cases with the letters A to D, and all are pale. A is a whole apple. B is a slice in a closed box filled with nitrogen. C is a slice that was heated and cooled. D is a "
            "slice with drops of lemon juice.")
def missing(c):
    """E3, Chapter 6, fig:cut-check-missing."""
    page(c, FULL, 2.4)
    x = [1.65 + 3.38 * k for k in range(4)]
    apple(c, x[0], 3.5, 0.95)
    c.rounded_rect(x[1] - 1.35, 2.5, x[1] + 1.35, 4.5, 0.14, fill="#F3F4F6", color=INK, width=1.3, layer=BACK)
    words(c, x[1], 4.1, r"N\textsubscript{2}", color=PALE)
    for k in (1, 2, 3):
        slice_(c, x[k], 3.45, 2.0, 0.0, 0.75)
    for d in (-0.55, 0, 0.55):
        c.path([(x[2] + d + 0.07 * math.sin(t / 2.2), 3.75 + 0.04 * t) for t in range(20)], color=WRONG, width=1.1)
        lemon(c, x[3] + d, 3.75 + (0.25 if d == 0 else 0), 0.14)
    for k, (t, u) in enumerate((("whole", ""), ("cut, in a box", "with nitrogen"), ("heated, cooled,", "then cut"), ("cut, then", "lemon juice"))):
        words(c, x[k], 1.75, t)
        words(c, x[k], 1.3, u)
        words(c, x[k] - 1.4, 5.35, rf"\textbf{{{'ABCD'[k]}}}")


@figure("e3-06-quinones-join", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Four steps from left to right. Single yellow rings, then pairs of rings in dark yellow, then short chains with a red coil of protein, then a dense brown net with a "
            "question mark.")
def join(c):
    """E3, Chapter 6, fig:cut-join."""
    page(c, FULL, 2.35)
    q = random.Random(4)
    for p in ((0.7, 4.2), (1.5, 4.7), (2.1, 3.9), (1.1, 3.3), (1.9, 3.0), (0.6, 2.7)):
        quinone(c, *p, 0.19)
    tones = ("#EAB308", "#B7791F")
    for x, y, a in ((4.4, 4.5, 20), (5.6, 3.9, 80), (4.5, 3.1, -30)):
        chain(c, [(x + 0.42 * s * math.cos(math.radians(a)), y + 0.42 * s * math.sin(math.radians(a))) for s in (-0.5, 0.5)], tones[0])
    chain(c, [(7.6, 4.5), (8.0, 4.35), (8.4, 4.5), (8.75, 4.2), (8.75, 3.75)], tones[1])
    chain(c, [(7.7, 3.0), (8.1, 3.15), (8.45, 2.9)], tones[1])
    c.path([(8.75 + 0.55 * k / 40 + 0.05 * math.sin(k / 2), 3.6 - 0.9 * k / 40 + 0.1 * math.cos(k / 2)) for k in range(41)], color=PROTEIN, width=1.8)
    net = [(11.75 + 0.42 * (i + 0.5 * (j % 2)) - 1.05 + q.uniform(-0.05, 0.05), 2.75 + 0.36 * j + q.uniform(-0.04, 0.04)) for j in range(6) for i in range(5)]
    for i, p in enumerate(net):
        for r in net[i + 1:]:
            if math.dist(p, r) < 0.5:
                c.segment(p, r, color="#3B2110", width=1.6)
    for p in net:
        quinone(c, *p, 0.17, dark=True)
    c.circle((11.75, 3.7), 0.36, fill="white", color=CORK, width=1.0, layer=MARK)
    words(c, 11.75, 3.7, r"\textbf{?}")
    for x in (2.95, 6.35, 9.75):
        way(c, (x - 0.35, 3.8), (x + 0.35, 3.8))
    for x, t, u in ((1.35, "quinones", "yellow"), (4.95, "pairs", "darker"), (8.25, "chains, with protein", "red-brown"), (11.75, "melanin", "brown to black")):
        words(c, x, 1.5, t)
        words(c, x, 1.0, u, color=PALE)


def chain(c, pts, fill):
    for p, r in itertools.pairwise(pts):
        c.segment(p, r, color="#7A4519", width=1.8)
    for p in pts:
        c.polygon([(p[0] + 0.17 * math.cos(math.radians(60 * k + 30)), p[1] + 0.17 * math.sin(math.radians(60 * k + 30))) for k in range(6)], fill=fill, color="#7A4519", width=1.0)


def leaf(c, x, y, r, color):
    a = [(x - r + 2 * r * t / 20, y + 0.42 * r * math.sin(math.pi * t / 20)) for t in range(21)]
    b = [(x + r - 2 * r * t / 20, y - 0.42 * r * math.sin(math.pi * t / 20)) for t in range(21)]
    c.polygon(a + b, fill=color, color="#365314", width=0.9)
    c.segment((x - r, y), (x + 1.15 * r, y), color="#365314", width=0.8)


@figure("e3-06-wanted-and-not-wanted", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Two rows. Above, black tea: a green leaf is bruised, lies in the air and gets dark, and then heat stops the enzyme. Below, green tea: heat comes first, and the leaf stays "
            "green when it is rolled and dried.")
def wanted(c):
    """E3, Chapter 6, fig:cut-wanted."""
    page(c, FULL, 2.6)
    green, dark = "#84A83A", "#5C3517"
    x = (3.1, 5.9, 8.7, 11.7)
    for y, name, tones, steps, hot in ((4.7, "black tea", (green, "#8A7A35", dark, dark), ("picked", "bruised", "in the air", "heated"), 3),
                                       (2.0, "green tea", (green, green, green, green), ("picked", "heated", "rolled", "dried"), 1)):
        words(c, 0.15, y, name, pos="right")
        for k in range(4):
            leaf(c, x[k], y, 0.75, tones[k])
            words(c, x[k], y - 0.75, steps[k], color=WRONG if k == hot else INK)
            if k:
                way(c, (x[k - 1] + 1.0, y), (x[k] - 0.92, y), width=1.1)
            if k == hot:
                for d in (-0.3, 0, 0.3):
                    c.path([(x[k] + d + 0.05 * math.sin(t / 2.2), y + 0.42 + 0.03 * t) for t in range(16)], color=WRONG, width=1.1)
    c.segment((x[1] - 0.4, 5.6), (x[2] + 0.4, 5.6), color=PROTEIN, width=1.6)
    words(c, (x[1] + x[2]) / 2, 5.95, "the enzyme works", color=PROTEIN)
    c.segment((0.1, 3.3), (W - 0.1, 3.3), color="light", width=0.8)


@figure("e3-06-four-ways", size=(FULL, 2.75), aspect="auto", kind="drawing",
        alt="Four cards. No oxygen: the enzyme and the phenol are there and the oxygen is crossed out. Cold: all three are there, and a clock runs slowly. Acid: protons sit in the mouth of "
            "the enzyme. Heat: the enzyme is a loose thread.")
def ways(c):
    """E3, Chapter 6, fig:cut-four-ways."""
    page(c, FULL, 2.75)
    for k, (name, takes) in enumerate((("no oxygen", "takes a partner"), ("cold", "takes speed"), ("acid", "takes the right charge"), ("heat", "takes the shape"))):
        x0 = 0.05 + 3.36 * k
        card(c, x0, 0.75, x0 + 3.26, 6.8)
        x = x0 + 1.63
        words(c, x, 6.3, rf"\textbf{{{name}}}")
        words(c, x, 1.25, takes, color=PALE)
        phenol(c, x + 0.85, 4.75, 0.19)
        oxygen(c, x + 0.85, 2.75, 0.14)
        enzyme(c, x - 0.55, 3.8, 0.55, 0, works=k != 3)
        if k == 0:
            cross(c, x + 0.85, 2.75, 0.32)
        if k == 1:
            c.circle((x + 1.05, 3.75), 0.33, color=INK, width=1.1)
            c.segment((x + 1.05, 3.75), (x + 1.05, 3.98), color=INK, width=1.2)
            c.segment((x + 1.05, 3.75), (x + 1.2, 3.7), color=INK, width=1.2)
        if k == 2:
            for u, v in ((-0.12, 3.98), (-0.12, 3.62), (0.25, 3.8)):
                c.circle((x + u, v), 0.17, fill="white", color=YELLOW, width=1.1, layer=MARK)
                words(c, x + u, v, r"\textbf{+}", color="#A16207", size="footnotesize")


@figure("e3-06-check-lemon", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Three slices of apple with the letters A to C. A has nothing on it and is dark brown. B has drops of lemon juice and is pale. C has drops of lemon juice and is brown, a bit "
            "paler than A.")
def check_lemon(c):
    """E3, Chapter 6, fig:cut-check-lemon."""
    page(c, FULL, 2.2)
    for k, (step, t, u) in enumerate(((4.2, "nothing", ""), (0.4, "juice at once", ""), (2.8, "juice after", "half an hour"))):
        x = 2.3 + 4.45 * k
        slice_(c, x, 3.55, 3.0, step, 1.15)
        words(c, x, 1.7, t)
        words(c, x, 1.2, u)
        words(c, x - 1.7, 4.9, rf"\textbf{{{'ABC'[k]}}}")
        if k:
            for d in (-0.75, 0, 0.75):
                lemon(c, x + d, 3.95 + (0.22 if d == 0 else 0), 0.17)


# --------------------------------------------------------------------------------------------------------- the jelly
KNOTS = ((0.75, 3.0, 30), (2.15, 3.35, -35), (3.2, 2.35, 25), (1.55, 1.75, -10), (3.3, 3.75, 80))
LINKS = ((0, 3), (0, 1), (1, 4), (3, 2), (2, 1), (4, 2))


def net(c, x0, y0, scale=1.0):
    """A net of gelatine in a field of 4 by 3.4 cm."""
    knots = [(x0 + scale * a, y0 + scale * b, t) for a, b, t in KNOTS]
    for i, j in LINKS:
        p, q = knots[i], knots[j]
        a = math.degrees(math.atan2(q[1] - p[1], q[0] - p[0]))
        strand(c, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, math.dist(p[:2], q[:2]), a, 0.08, 2)
    for a, b, t in knots:
        knot(c, a, b, 0.75 * scale, t)
    for (a, b, _), (u, v) in zip((knots[0], knots[1], knots[2], knots[3], knots[4], knots[3]), ((0.0, 3.9), (1.6, 4.35), (4.0, 1.75), (0.2, 1.1), (4.0, 4.3), (2.4, 0.95)), strict=True):
        u, v = x0 + scale * u, y0 + scale * v
        strand(c, (a + u) / 2, (b + v) / 2, math.dist((a, b), (u, v)), math.degrees(math.atan2(v - b, u - a)), 0.07, 2)


LOOSE = ((0.9, 3.7, 15), (2.6, 4.0, -20), (1.2, 2.75, -30), (3.0, 2.85, 25), (1.3, 1.6, 10), (3.05, 1.65, -15))


def loose(c, x0, y0, scale=1.0):
    for a, b, t in LOOSE:
        strand(c, x0 + scale * a, y0 + scale * b, 1.75 * scale, t, 0.14, 3)


SHORT = ((0.6, 3.9, 30), (1.5, 3.5, -20), (2.5, 4.0, 60), (3.3, 3.6, 10), (0.7, 2.7, -50), (1.7, 2.6, 25), (2.7, 2.9, -15), (3.5, 2.5, 70), (0.6, 1.6, 0),
         (1.6, 1.5, 45), (2.6, 1.8, -40), (3.4, 1.4, 15))


def short(c, x0, y0, scale=1.0):
    for a, b, t in SHORT:
        strand(c, x0 + scale * a, y0 + scale * b, 0.62 * scale, t, 0.08, 1)


@figure("e3-06-gelatine-strands", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Three fields. Warm: loose wavy red chains. Cooled: the same chains form a net, and at five places three of them wind around each other. Warm again: loose chains of the same "
            "length as before.")
def gelatine(c):
    """E3, Chapter 6, fig:cut-gelatine."""
    page(c, FULL, 2.35)
    for k, (t, f) in enumerate((("warm", loose), ("cooled: a jelly", net), ("warm again", loose))):
        x0 = 0.05 + 4.68 * k
        c.rounded_rect(x0, 1.0, x0 + 4.0, 5.75, 0.14, color=GREY, fill="#F8FBFD", width=0.8, layer=BACK)
        f(c, x0, 1.0)
        words(c, x0 + 2.0, 0.5, t)
        if k:
            c.arrow((x0 - 0.58, 3.7), (x0 - 0.1, 3.7), color=INK, width=1.2)
            c.arrow((x0 - 0.1, 3.4), (x0 - 0.58, 3.4), color=INK, width=1.2)
    words(c, 8.05, 1.75, "knots", color=WATER)


@figure("e3-06-scissors-in-the-net", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Two pairs of fields. Above on the left, chains cool and form a net. On the right, enzymes with open mouths lie between short pieces of chain, and no net is there.")
def scissors(c):
    """E3, Chapter 6, fig:cut-scissors."""
    page(c, FULL, 2.4)
    for k, (t, f) in enumerate((("without the enzyme", net), ("with the enzyme", short))):
        x0 = 1.45 + 6.2 * k
        c.rounded_rect(x0, 1.0, x0 + 4.4, 5.85, 0.14, color=GREY, fill="#F8FBFD", width=0.8, layer=BACK)
        f(c, x0 + 0.1, 1.0, scale=1.05)
        words(c, x0 + 2.2, 0.5, t)
    for a, b, t in ((1.15, 3.15, 200), (3.1, 3.3, 30), (2.1, 2.05, 120)):
        enzyme(c, 7.75 + 1.05 * a, 1.0 + 1.05 * b, 0.27, t, color="#1D4ED8")


@figure("e3-06-order-decides", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two rows. Above: fresh fruit is heated by itself, then it meets the gelatine, and long chains form a net, a jelly. Below: fresh fruit and gelatine are together for an hour, then "
            "both are heated, and the chains are short, a liquid.")
def order(c):
    """E3, Chapter 6, fig:cut-order."""
    page(c, FULL, 3.0)
    x = (1.75, 5.1, 8.45, 11.8)
    for y, steps in ((5.6, ("fruit", "heat", "together", "cooled: a jelly")), (1.9, ("fruit", "together, 1 hour", "heat", "cooled: a liquid"))):
        for k in range(4):
            c.rounded_rect(x[k] - 1.4, y - 0.95, x[k] + 1.4, y + 1.25, 0.12, color=GREY, fill="white", width=0.8, layer=BACK)
            words(c, x[k], y - 1.35, steps[k], color=WRONG if steps[k] == "heat" else INK)
            if k:
                way(c, (x[k - 1] + 1.45, y + 0.1), (x[k] - 1.45, y + 0.1), width=1.0)

    def long_(a, b):
        for d in (-0.62, -0.05, 0.52):
            strand(c, a, b + d, 2.3, 4, 0.1, 4)

    def bits(a, b):
        for u, v, t in ((-0.95, 0.75, 20), (-0.2, 0.9, -30), (0.7, 0.75, 10), (-0.8, 0.0, -40), (0.95, 0.1, 50), (-0.9, -0.6, 10), (0.0, -0.65, -15), (0.85, -0.55, 25)):
            strand(c, a + u, b + v, 0.55, t, 0.07, 1)

    blue = "#1D4ED8"
    enzyme(c, x[0], 5.7, 0.38, 20, color=blue)
    enzyme(c, x[1], 5.7, 0.38, 0, works=False, color=blue)
    long_(x[2], 5.7)
    enzyme(c, x[2] + 0.3, 6.5, 0.22, 0, works=False, color=blue)
    for a, b, t in ((-0.75, 0.35, 30), (0.75, 0.5, -30), (0.0, -0.4, 0)):
        knot(c, x[3] + a, 5.75 + b, 0.7, t)
    for p, q in (((-0.75, 0.35), (0.75, 0.5)), ((-0.75, 0.35), (0.0, -0.4)), ((0.75, 0.5), (0.0, -0.4)), ((-0.75, 0.35), (-1.35, -0.7)), ((0.75, 0.5), (1.35, -0.5)), ((0, -0.4), (0.8, -0.85))):
        strand(c, x[3] + (p[0] + q[0]) / 2, 5.75 + (p[1] + q[1]) / 2, math.dist(p, q), math.degrees(math.atan2(q[1] - p[1], q[0] - p[0])), 0.06, 2)
    enzyme(c, x[0], 2.0, 0.38, 20, color=blue)
    bits(x[1], 2.0)
    enzyme(c, x[1] + 0.05, 2.12, 0.33, 20, color=blue)
    bits(x[2], 2.0)
    enzyme(c, x[2] + 0.05, 2.12, 0.26, 0, works=False, color=blue)
    bits(x[3], 2.0)


# -------------------------------------------------------------------------------------------------------- the cheese
@figure("e3-06-chymosin-one-cut", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A long red line from 1 to 169. Its left part ends in a ball of casein. The part from 97 to 112 lies in the groove of a blue enzyme. A broken line marks the cut between 105 and "
            "106. Right of it the line has minus signs and stands in the water.")
def chymosin(c):
    """E3, Chapter 6, fig:cut-chymosin."""
    page(c, FULL, 2.45)

    def at(n):
        return 1.0 + 11.8 * (n - 1) / 168

    y = 3.3
    c.circle((2.9, y), 2.35, fill=tint(PROTEIN, 0.9), color=PROTEIN, width=1.0, n=100, layer=BACK)
    words(c, 2.9, 4.6, "ball of casein", color=PROTEIN)
    c.path([(at(n), y + 0.07 * math.sin(n / 1.5)) for n in np.linspace(1, 169, 500)], color=PROTEIN, width=2.4)
    a, b = at(97), at(112)
    c.polygon([(a - 0.45, y + 0.38), (a - 0.45, y - 0.55), (a - 0.1, y - 1.05), (b + 0.1, y - 1.05), (b + 0.45, y - 0.55), (b + 0.45, y + 0.38), (b + 0.1, y + 0.38), (b + 0.02, y - 0.24),
               (a - 0.02, y - 0.24), (a - 0.1, y + 0.38)], fill=tint("#1D4ED8", 0.75), color="#1D4ED8", width=1.2)
    words(c, (a + b) / 2, y - 0.65, "chymosin", color="#1D4ED8", size="footnotesize")
    m = at(105.5)
    c.segment((m, y - 0.2), (m, y + 1.15), color=WRONG, width=1.5, dash="dashed")
    words(c, m, y + 1.45, "105 | 106", color=WRONG)
    for n in (120, 131, 142, 153, 164):
        words(c, at(n), y + 0.42, r"$-$", color=WATER)
    words(c, at(144), y - 0.62, "charges, in the water", color=WATER)
    for n, d in ((1, 0), (169, 0), (97, -0.12), (112, 0.12)):
        words(c, at(n) + d, 1.5 if n in (97, 112) else y - 0.45, f"{n}", color=PALE, size="footnotesize")
    c.segment((at(1), 0.95), (m - 0.05, 0.95), color=PROTEIN, width=1.4)
    c.segment((m + 0.05, 0.95), (at(169), 0.95), color=WATER, width=1.4)
    words(c, (at(1) + m) / 2, 0.5, "stays in the curd")
    words(c, (at(169) + m) / 2, 0.5, "goes with the whey")


@figure("e3-06-cheese-over-months", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Three fields with a piece of cheese above each. Curd: long chains. After weeks: chains of half the length and some small dots. After many months: short pieces, many dots, and "
            "waves of smell over the cheese.")
def months(c):
    """E3, Chapter 6, fig:cut-cheese."""
    page(c, FULL, 2.6)
    q = random.Random(11)
    for k, (t, tone) in enumerate((("curd", "#FFFBEB"), ("after weeks", "#FDE68A"), ("after many months", "#F5C451"))):
        x = 2.15 + 4.58 * k
        c.polygon([(x - 0.9, 5.0), (x + 0.9, 5.0), (x + 0.9, 5.55), (x - 0.9, 5.85)], fill=tone, color=INK, width=1.0)
        if k == 2:
            for d in (-0.4, 0, 0.4):
                c.path([(x + d + 0.05 * math.sin(s / 2.2), 5.9 + 0.03 * s) for s in range(14)], color=GREY, width=1.0)
        c.rounded_rect(x - 2.0, 1.0, x + 2.0, 4.6, 0.12, color=GREY, fill="white", width=0.8, layer=BACK)
        words(c, x, 0.5, t)
        if k == 0:
            for j in range(5):
                strand(c, x + (0.1 if j % 2 else -0.1), 1.45 + 0.66 * j, 3.4, 3 * (-1) ** j, 0.1, 6)
        elif k == 1:
            for j in range(5):
                for s in (-0.95, 0.9):
                    strand(c, x + s + q.uniform(-0.1, 0.1), 1.45 + 0.66 * j, 1.45, q.uniform(-14, 14), 0.1, 3)
        else:
            for j in range(5):
                for s in (-1.45, -0.5, 0.5, 1.45):
                    strand(c, x + s + q.uniform(-0.1, 0.1), 1.45 + 0.66 * j, 0.5, q.uniform(-60, 60), 0.08, 1)
        for _ in range((0, 7, 26)[k]):
            c.circle((x + q.uniform(-1.8, 1.8), q.uniform(1.2, 4.4)), 0.06, fill=RIGHT, color=RIGHT, width=0.4, layer=MARK)
        if k < 2:
            way(c, (x + 2.05, 2.8), (x + 2.53, 2.8), width=1.1)


# ---------------------------------------------------------------------------------------------------------- the labs
def scale_(c, x, y, w=1.9, h=0.32):
    greys = ("#FFFFFF", "#E3E3E3", "#C4C4C4", "#A3A3A3", "#7F7F7F", "#5A5A5A", "#343434")
    for k, g in enumerate(greys):
        a = x - w / 2 + w * k / 7
        c.polygon([(a, y), (a + w / 7, y), (a + w / 7, y + h), (a, y + h)], fill=g, color=INK, width=0.6)


@figure("e3-06-lab-three-places", size=(FULL, 2.75), aspect="auto", kind="apparatus",
        alt="Three plates with three slices of apple each: in the fridge, on the table and on a high shelf. Beside each plate lie a grey scale, a thermometer and a sheet with the words LAB, DO NOT "
            "EAT. A telephone on a stack of books is above the plate on the table.")
def places(c):
    """E3, Chapter 6, fig:cut-lab-places."""
    page(c, FULL, 2.75)
    for k, (name, temp, step) in enumerate((("the fridge", 0.25, 0.5), ("a table in the shade", 0.5, 1.8), ("a warmer place", 0.68, 2.8))):
        x = 2.2 + 4.53 * k
        card(c, x - 2.13, 0.95, x + 2.13, 6.75)
        words(c, x, 0.45, name)
        c.polygon([(x - 0.2 + 1.45 * math.cos(t), 3.1 + 0.5 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 60)], fill="white", color=INK, width=1.1)
        for d in (-0.88, 0, 0.88):
            slice_(c, x - 0.2 + d, 3.23, 0.8, step, 0.28)
        scale_(c, x - 0.35, 2.05)
        c.rounded_rect(x + 1.55, 1.5, x + 1.77, 4.1, 0.1, fill="white", color=INK, width=0.9)
        c.segment((x + 1.66, 1.6), (x + 1.66, 1.6 + 2.3 * temp), color=WRONG, width=2.4)
        c.rounded_rect(x - 1.95, 1.2, x + 1.1, 1.75, 0.06, fill="#FEF9C3", color=INK, width=0.8)
        words(c, x - 0.42, 1.47, "LAB, DO NOT EAT", size="footnotesize")
        c.rounded_rect(x - 0.95, 5.15, x + 0.55, 5.4, 0.08, fill="#374151", color=INK, width=0.8)
        for s in (-1, 1):
            c.segment((x - 0.2 + 0.25 * s, 5.05), (x - 0.2 + 0.95 * s, 3.8), color=GREY, width=0.8, dash="dashed")
        words(c, x - 0.2, 5.85, "every 5 minutes" if k == 1 else "the same height", color=PALE, size="footnotesize")


def cup(c, x, y, tilt=0.0, known=True, name="", w=1.7, h=2.0):
    """A clear cup with a label. If its state is not known, there is a question mark in it."""
    a = math.radians(tilt)

    def turn(u, v):
        return (x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a))

    def side(v):
        return w * (0.38 + 0.12 * v / h)

    f = 0.55 * h
    if known:
        c.polygon([turn(-side(0), 0), turn(side(0), 0), turn(side(f), f), turn(-side(f), f)], fill="#FCE7F3", color=None, layer=BACK)
        c.segment(turn(-side(f), f), turn(side(f), f), color=GELATINE, width=1.0)
    else:
        words(c, *turn(0, 1.3), r"\textbf{?}", size="Large", color=WRONG)
    c.path([turn(-side(h), h), turn(-side(0), 0), turn(side(0), 0), turn(side(h), h)], color=INK, width=1.3)
    for u, v in ((-0.35, 0.2), (0.05, 0.18), (0.4, 0.25)):
        p = turn(u, v)
        c.polygon([(p[0] + 0.13 * math.cos(a + math.pi * (k / 2 + 0.25)), p[1] + 0.13 * math.sin(a + math.pi * (k / 2 + 0.25))) for k in range(4)], fill="#FDE68A", color=SUGAR, width=0.9)
    if name:
        words(c, *turn(0, 0.7), name, size="footnotesize")


@figure("e3-06-lab-two-jellies", size=(FULL, 3.3), aspect="auto", kind="apparatus",
        alt="Above, the first day: one liquid of gelatine goes into two cups with the names FRESH and TIN, and both stand in a closed box with a label in the fridge. Below, the next day: both "
            "cups are tilted over a plate, with a question mark in each.")
def jellies(c):
    """E3, Chapter 6, fig:cut-lab-jellies."""
    page(c, FULL, 3.3)
    words(c, 0.1, 6.6, "first day", pos="right", color=PALE)
    jug = (2.6, 5.2)
    c.path([(jug[0] - 0.75, jug[1] + 1.7), (jug[0] - 0.75, jug[1]), (jug[0] + 0.75, jug[1]), (jug[0] + 0.75, jug[1] + 1.7)], color=INK, width=1.3)
    c.polygon([(jug[0] - 0.75, jug[1]), (jug[0] + 0.75, jug[1]), (jug[0] + 0.75, jug[1] + 1.1), (jug[0] - 0.75, jug[1] + 1.1)], fill="#FCE7F3", color=None, layer=BACK)
    words(c, jug[0], jug[1] + 0.55, "30 °C", size="footnotesize")
    words(c, jug[0], jug[1] - 0.45, "gelatine in water")
    way(c, (3.65, 6.0), (4.85, 6.0))
    words(c, 4.25, 6.35, "100 mL", color=PALE, size="footnotesize")
    words(c, 4.25, 5.6, "each", color=PALE, size="footnotesize")
    cup(c, 6.0, 5.2, name="FRESH")
    cup(c, 8.1, 5.2, name="TIN")
    way(c, (9.2, 6.0), (10.0, 6.0))
    c.rounded_rect(10.2, 5.1, 13.3, 7.6, 0.12, fill="#EFF6FF", color=WATER, width=1.4, layer=BACK)
    c.segment((10.2, 7.25), (13.3, 7.25), color=WATER, width=1.0)
    for y, t in ((6.75, "LAB"), (6.25, "DO NOT EAT"), (5.75, "DO NOT DRINK")):
        words(c, 11.75, y, t, size="footnotesize")
    words(c, 11.75, 4.75, "one night in the fridge")
    c.segment((0.1, 4.15), (W - 0.1, 4.15), color="light", width=0.9)
    words(c, 0.1, 3.6, "next day", pos="right", color=PALE)
    for x, name in ((5.0, "FRESH"), (9.6, "TIN")):
        cup(c, x, 1.15, 24, False, name)
        c.polygon([(x - 0.15 + 1.9 * math.cos(t), 0.95 + 0.17 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 50)], fill="white", color=GREY, width=0.9, layer=BACK)
    words(c, 7.3, 0.4, "tilt a little, over a plate")


@figure("e3-06-error-only-air", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Four slices: inside a whole apple with air and no cut, a cut slice in air, a blanched slice in air, and a slice under nitrogen. The idea says brown, brown, brown and pale. What one sees is pale, "
            "brown, pale and pale. The first and the third do not agree.")
def error(c):
    """E3, Chapter 6, fig:cut-error-air."""
    page(c, FULL, 2.7)
    x = [4.0 + 2.75 * k for k in range(4)]
    heads = (("inside a", "whole apple"), ("cut,", "in air"), ("heated, cut,", "in air"), ("cut, in", "nitrogen"))
    seen, idea = (0, 3.2, 0, 0), (1, 1, 1, 0)
    apple(c, x[0], 4.45, 0.72)
    for k in (1, 2, 3):
        slice_(c, x[k], 4.5, 1.7, seen[k], 0.6)
    for k in range(4):
        lines(c, x[k], 6.4, heads[k], 0.42, pos="center")
        words(c, x[k], 2.75, "brown" if idea[k] else "pale", color=CORK if idea[k] else PALE)
        words(c, x[k], 1.85, "brown" if seen[k] else "pale", color=CORK if seen[k] else PALE)
        good = bool(seen[k]) == bool(idea[k])
        (hook if good else cross)(c, x[k], 0.9, 0.2)
    words(c, 0.1, 2.75, "the idea says", pos="right")
    words(c, 0.1, 1.85, "one sees", pos="right")
    words(c, 0.1, 0.9, "do they agree?", pos="right")
    for y in (3.3, 2.3, 1.4):
        c.segment((0.1, y), (W - 0.1, y), color="light", width=0.8)


@figure("e3-06-summary-enzymes", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Left, a cell with its rooms, and a knife that opens them. In the middle, an enzyme makes a product out of a substrate, and four words stand around it: no oxygen, cold, acid, heat. Right, a "
            "hill of activity against the temperature, with the words faster on its left side and lost on its right side.")
def summary(c):
    """E3, Chapter 6, fig:cut-summary."""
    page(c, FULL, 3.4)
    cell(c, 1.75, 5.3, 2.6, 2.6, seed=2)
    words(c, 1.75, 3.55, "whole: walls", color=PALE)
    way(c, (1.75, 3.2), (1.75, 2.65), width=1.2)
    words(c, 2.0, 2.95, "the knife", pos="right")
    puddle(c, 0.45, 0.85, 3.05, 2.5, 6, (2, 3, 3, 1))
    words(c, 1.75, 0.45, "one film", color=PALE)
    way(c, (3.35, 3.9), (4.05, 3.9))
    x, y = 6.2, 4.1
    enzyme(c, x, y, 0.75, 0)
    phenol(c, x + 0.42, y, 0.17)
    bent(c, (x + 1.35, y + 0.55), (x + 1.35, y - 0.55), 0.35, INK, 1.2)
    phenol(c, x + 1.3, y + 0.95, 0.15)
    quinone(c, x + 1.3, y - 0.95, 0.15)
    for (u, v), t, s in (((-1.15, 1.75), "no oxygen", "a partner"), ((1.05, 2.45), "cold", "speed"), ((-1.15, -1.45), "acid", "charge"), ((1.05, -2.1), "heat", "shape")):
        words(c, x + u, y + v, rf"\textbf{{{t}}}", color=WRONG)
        words(c, x + u, y + v - 0.42, s, color=PALE)
    x0, x1, y0, top = 9.3, 13.2, 2.1, 5.6
    c.arrow((x0, y0), (x1 + 0.1, y0), color=INK, width=1.0)
    c.arrow((x0, y0), (x0, 6.6), color=INK, width=1.0)
    t = np.linspace(25, 88, 200)
    c.path([(x0 + (x1 - x0) * (u - 25) / 65, y0 + (top - y0) * float(hill(u, 10))) for u in t], color=PROTEIN, width=2.2)
    m = x0 + (x1 - x0) * (best(10) - 25) / 65
    c.segment((m, y0), (m, top), color=GREY, width=0.9, dash="dashed")
    words(c, x0 + 1.05, 4.2, "faster", color=SUGAR)
    words(c, 12.75, 4.9, "lost", color=WATER)
    words(c, (x0 + x1) / 2, 1.65, "temperature")
    words(c, x0 + 0.1, 6.85, "activity", pos="right")
    words(c, (x0 + x1) / 2, 0.95, "a longer test:", color=PALE)
    words(c, (x0 + x1) / 2, 0.5, "the top moves left", color=PALE)
