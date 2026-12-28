"""P9, Chapter 7: strings of DNA with two dyes, and the test of twenty laboratories. The numbers come from data/P9/twenty-laboratories."""

from _p9_07 import BACK, FULL, GIVER, GREY, INK, RISE, TAKER, Plot, W, arrow, bold, card, dna, figure, giver, lines, math, measure, page, table, taker, tint, words

STRINGS = {(int(r["pair"]), int(r["base_pairs"])): r for r in table("twenty-laboratories", "strings.csv")}


def arms(c, x, y, pairs, s, far, up=1):
    """The two dyes of a string with `pairs` pairs between them, at the distance `far` in nm. The first one hangs below, the second one above."""
    wide = RISE * pairs
    high = math.sqrt(far**2 - wide**2) / 2
    p, q = (x, y - up * s * high), (x + s * wide, y + up * s * high)
    c.segment((p[0], y - up * s * 0.9), p, color=GREY, width=1.2)
    c.segment((q[0], y + up * s * 0.9), q, color=GREY, width=1.2)
    assert abs(math.dist(p, q) / s - far) < 1e-6
    return p, q


@figure("p9-07-opening-two-dyes-on-a-string", size=(FULL, 2.95), aspect="auto", kind="drawing",
        alt="Two strings of DNA drawn to the same scale, each with a blue giver below and an ochre taker above. On the upper string 23 base pairs lie between them, they are 8.3 nanometres apart, and 15 of 100 portions of energy arrive. "
            "On the lower string there are 15 base pairs and 6.0 nanometres, and 56 of 100 arrive.")
def opening(c):
    """P9, Chapter 7, fig:rul-opening."""
    page(c, 2.95)
    s = 0.62
    for y, n in ((5.75, 23), (2.3, 15)):
        r = STRINGS[1, n]
        far, part = float(r["distance_nm"]), float(r["share"])
        assert (round(far, 1), part) == ((8.3, 0.15) if n == 23 else (6.0, 0.56))
        x = 1.5
        dna(c, x, y, n, s, before=3, after=4, turn=0.6)
        p, q = arms(c, x, y, n, s, far)
        giver(c, *p)
        taker(c, *q)
        words(c, p[0] + 0.35, p[1], "giver", "right", color=GIVER)
        words(c, q[0] + 0.4, q[1], "taker", "right", color=TAKER)
        c.segment(p, q, color=INK, width=0.9, dash="dashed")
        words(c, 8.6, y + 0.45, bold(f"{n} base pairs"), "right")
        words(c, 8.6, y - 0.03, f"{far:.1f} nm from dye to dye", "right")
        words(c, 8.6, y - 0.51, bold(f"{100 * part:.0f} of 100") + " jump", "right")
    measure(c, (9.6, 0.35), (9.6 + 2 * s, 0.35), "")
    words(c, 9.7 + 2 * s, 0.35, "2 nm", "right")


@figure("p9-07-twenty-laboratories", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="On the left one laboratory with a note that it knows the places of the dyes. An arrow with tubes goes to a group of nineteen small laboratories in the middle, each with a tube and a question mark. From them an arrow goes to a list of shares on the right.")
def twenty(c):
    """P9, Chapter 7, fig:rul-twenty."""
    page(c, 2.9)

    def house(x, y, k, color):
        c.polygon([(x - 0.42 * k, y), (x + 0.42 * k, y), (x + 0.42 * k, y + 0.55 * k), (x, y + 0.95 * k), (x - 0.42 * k, y + 0.55 * k)], fill=tint(color, 0.8), color=color, width=1.1)

    def tube(x, y, h=0.55, color=TAKER):
        c.rounded_rect(x - 0.08, y, x + 0.08, y + h, 0.07, fill=tint(color, 0.6), color=INK, width=0.9)

    house(1.6, 3.7, 1.9, GIVER)
    lines(c, 1.6, 3.2, ("one laboratory", "makes the strings"))
    lines(c, 1.6, 2.1, (bold("knows the"), bold("places"), bold("of the dyes")), color=GIVER)
    for k in range(4):
        tube(3.15 + 0.28 * k, 4.75)
    arrow(c, (3.0, 4.45), (4.45, 4.45))
    words(c, 3.7, 4.05, "tubes")
    n = 0
    for row in range(4):
        for col in range(5):
            if n == 19:
                break
            house(5.2 + 0.85 * col, 5.35 - 1.05 * row, 0.78, GREY)
            words(c, 5.2 + 0.85 * col, 5.57 - 1.05 * row, "?")
            n += 1
    assert n + 1 == 20
    lines(c, 6.9, 1.5, ("nineteen others", "measure and"), color=INK)
    words(c, 6.9, 0.62, bold("do not know"), color=GREY)
    arrow(c, (9.25, 4.45), (10.35, 4.45))
    words(c, 9.8, 4.05, "shares")
    card(c, 10.55, 2.35, W - 0.15, 6.35, TAKER, 0.95)
    for k, v in enumerate(("share from lab 1", "share from lab 2", "share from lab 3", "share from lab 4")):
        words(c, 11.95, 5.95 - 0.55 * k, v)
    words(c, 11.95, 2.75, "and more", color=GREY)
    lines(c, 11.95, 1.9, ("Do they agree?", "Is it the length", "of the model?"))


@figure("p9-07-three-strings", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="Three strings of DNA under each other at one scale. Between the dyes lie 23, 15 and 11 base pairs, which are 7.8, 5.1 and 3.7 nanometres of string. The model distances are 8.35 nanometres for the first and 5.87 for the second. For the third one no value was read.")
def strings(c):
    """P9, Chapter 7, fig:rul-strings."""
    page(c, 3.6)
    s = 0.62
    words(c, 11.75, 8.85, "distance of the dyes")
    words(c, 11.75, 8.4, "in the model of the string")
    for y, n in ((7.05, 23), (4.3, 15), (1.55, 11)):
        r = STRINGS.get((1, n))
        far = float(r["model_nm"]) if r else 4.7
        x = 1.35
        dna(c, x, y, n, s, before=3, after=30 - n, turn=0.6)
        p, q = arms(c, x, y, n, s, far)
        giver(c, *p, r=0.17)
        taker(c, *q, r=0.17)
        measure(c, (x, y - 1.36), (x + s * RISE * n, y - 1.36), "")
        words(c, x + s * RISE * n + 0.2, y - 1.36, f"{n} pairs, {RISE * n:.1f} nm", "right")
        words(c, 11.75, y, bold(f"{far:.2f} nm") if r else "not read by us", color=INK if r else GREY)
    assert [round(RISE * n, 1) for n in (23, 15, 11)] == [7.8, 5.1, 3.7]


@figure("p9-07-spread-of-a-share", size=(FULL, 3.2), aspect="auto", kind="graph",
        alt="Eight horizontal bands with a dot in the middle on a scale of the share from 0 to 0.7. With 23 base pairs the four dots lie at 0.15, 0.21, 0.04 and 0.13. With 15 base pairs they lie at 0.56, 0.60, 0.24 and 0.41. The bands are 0.02 to 0.06 to each side.")
def spread(c):
    """P9, Chapter 7, fig:rul-spread."""
    page(c, 3.2)
    f = Plot(c, (3.9, 1.15, 11.3, 7.3), (0, 0.7), (0, 8.4))
    f.axes((0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7), (), "share that jumps")
    words(c, 12.35, 7.75, "values")
    y = 7.75
    for n, color in ((23, GIVER), (15, TAKER)):
        words(c, 0.1, f.at(0, y - 1.5)[1] + 0.24, bold(f"{n} base"), "right", color=color)
        words(c, 0.1, f.at(0, y - 1.5)[1] - 0.2, bold("pairs"), "right", color=color)
        for pair in (1, 2, 3, 4):
            r = STRINGS[pair, n]
            v, d = float(r["share"]), float(r["share_spread"])
            a, b = f.at(v - d, y), f.at(v + d, y)
            c.polygon([(a[0], a[1] - 0.17), (b[0], a[1] - 0.17), (b[0], a[1] + 0.17), (a[0], a[1] + 0.17)], fill=tint(color, 0.6), color=color, width=0.8)
            f.mark(v, y, color)
            words(c, 3.7, a[1], f"pair {pair}", "left")
            words(c, 12.35, a[1], r["values"])
            y -= 1.0
        y -= 0.1
    c.segment((0.1, f.at(0, 4.2)[1]), (12.9, f.at(0, 4.2)[1]), color=GREY, width=0.6, layer=BACK)


@figure("p9-07-problem-hinge-protein", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A protein of two long parts with a hinge between them, drawn twice to one scale. When it is closed, the giver and the taker at its two ends are 4.0 nanometres apart. When it is open, they are 7.0 nanometres apart.")
def hinge(c):
    """P9, Chapter 7, fig:rul-hinge. The two parts have the same length in both forms."""
    page(c, 2.6)
    s, part = 0.62, 4.6
    for x, far, name in ((3.3, 4.0, "closed"), (9.7, 7.0, "open")):
        half = far / 2
        high = math.sqrt(part**2 - half**2)
        assert high > 0
        foot = (x, 4.3 - s * high)
        for sign in (-1, 1):
            q = (x + sign * s * half, 4.3)
            c.path([foot, q], color=tint(GREY, 0.45), width=17)
        c.circle(foot, 0.3, fill="white", color=INK, width=1.2)
        a, b = (x - s * half, 4.3), (x + s * half, 4.3)
        giver(c, *a, r=0.22)
        taker(c, *b, r=0.22)
        measure(c, (a[0], 4.95), (b[0], 4.95), f"{far:.1f} nm", dy=0.35)
        words(c, x, 0.65, bold(name))
    words(c, 6.5, 2.0, "hinge", color=GREY)
    arrow(c, (5.95, 2.0), (3.85, 2.0), color=GREY, width=0.9)

