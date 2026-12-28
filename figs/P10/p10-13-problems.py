"""P10, Chapter 13: the pictures of the problems, the wrong picture of the chapter and its summary."""

from _p10_pet import (BACK, BAD, BETA, CAPTURE, DARK, FILL, FULL, GAMMA, GREY, INK, LABEL, MARK, MOTHER, PALE, SHINE, Plot, W, atom, body, bold, card, cross, ellipse, field,
                      figure, left, lines, math, np, organs, page, rect, says, seat, spot, tint, wave, way, words)

BROWN = "#B45309"


@figure("p10-13-problem-three-nuclides", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Left three falling curves over 12 hours: one reaches a half after 1 hour, one after 4 hours, and one is still above 80 percent at the end. Right three fields of 16 places after 4 hours: in field 1 fifteen are full, in field 2 one, and in field 3 eight.")
def three_nuclides(c):
    """P10, Chapter 13, fig:pet-problem-three."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.5, 1.45, 7.6, 6.45), (0, 12), (0, 100))
    p.axes((0, 2, 4, 6, 8, 10, 12), (0, 25, 50, 75, 100), "hours", "left, percent")
    for tag, h, col, x, y in (("P", 1, BAD, 1.7, 40), ("Q", 4, MOTHER, 6.2, 41), ("R", 48, BETA, 9.4, 94)):
        p.curve(lambda t, h=h: 100 * left(t, h), color=col, width=1.9)
        p.text(x, y, r"\textbf{" + tag + "}", color=col)
    p.upright(4, 0, 100, color=GREY, width=0.8)
    for k, (h, tag) in enumerate(((48, "1"), (1, "2"), (4, "3"))):
        n = round(16 * float(left(4, h)))
        assert n == (15, 1, 8)[k]
        x, y = 9.6, 6.05 - 1.85 * k
        rng = np.random.default_rng(3 + k)
        full = set(rng.choice(16, n, replace=False).tolist())
        field(c, x, y, 8, 0.42, ["mother" if j in full else "daughter" for j in range(16)], r=0.15)
        bold(c, x - 0.75, y - 0.21, tag)
    words(c, 11.1, 1.05, "after 4 hours", color=GREY)
    says(c, "invented")


@figure("p10-13-problem-clicks-on-a-line", size=(FULL, 1.6), aspect="auto", kind="drawing",
        alt="A line of 60 centimetres between a left and a right detector. The right one clicks 300 picoseconds earlier than the left one. A question mark stands on the line.")
def clicks(c):
    """P10, Chapter 13, fig:pet-problem-clicks."""
    page(c, FULL, 1.6)
    y = 2.5
    for x, name, t in ((1.6, "left", "at 300 ps"), (11.9, "right", "at 0 ps")):
        rect(c, x - 0.25, y - 0.7, x + 0.25, y + 0.7, color=GAMMA, fill=tint(GAMMA, 0.6))
        words(c, x, y + 1.05, name)
        words(c, x, y - 1.1, t, color=GAMMA)
    c.segment((1.85, y), (11.65, y), color=INK, width=1.0, dash="dashed")
    c.segment((6.75, y - 0.18), (6.75, y + 0.18), color=INK, width=1.2)
    words(c, 6.75, y - 0.6, "the middle")
    c.text((7.6, y + 0.55), r"\textbf{?}", size="large", color=BROWN)
    words(c, 4.3, y + 0.5, "60 cm in all", color=GREY)
    says(c, "invented")


def dial(x, y, r, k):
    """The place of the detector k on a small ring of twelve, numbered like a clock."""
    a = math.radians(30 * k)
    return x + r * math.sin(a), y + r * math.cos(a)


@figure("p10-13-problem-twelve-detectors", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Left an empty ring of twelve detectors with the numbers of a clock. Right three possible pictures. A: one spot in the middle. B: two spots, one to the left and one to the right of the middle. C: two spots, one above and one below the middle.")
def twelve(c):
    """P10, Chapter 13, fig:pet-problem-twelve."""
    page(c, FULL, 2.4)
    x, y, r = 2.75, 3.1, 2.1
    c.circle((x, y), r, color=PALE, fill=None, width=1.0, layer=BACK)
    for k in range(1, 13):
        c.circle(dial(x, y, r, k), 0.13, color=GREY, fill="#E5E7EB", width=0.8, layer=MARK)
        words(c, *dial(x, y, r + 0.42, k), str(k))
    for j, (tag, spots) in enumerate((("A", ((0, 0),)), ("B", ((-0.55, 0), (0.55, 0))), ("C", ((0, 0.55), (0, -0.55))))):
        u, v, q = 6.9 + 2.55 * j, 3.1, 1.05
        c.circle((u, v), q, color=INK, fill=DARK, width=1.0, layer=FILL)
        for a, b in spots:
            spot(c, u + a * q, v + b * q, 0.17)
        bold(c, u, v + 1.5, tag)
    says(c, "invented")


@figure("p10-13-problem-pairs-and-rate", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Pairs per second against the activity in units of one doll. The true pairs rise on a straight line to 12000 at 6. The chance pairs rise on a bent curve and cross the line at 4.2.")
def pairs_and_rate(c):
    """P10, Chapter 13, fig:pet-problem-rate."""
    page(c, FULL, 2.7)
    p = Plot(c, (2.1, 1.45, 9.4, 6.05), (0, 6), (0, 18000))
    p.axes(range(7), (0, 5000, 10000, 15000), "activity in the doll, in units of the first test", "pairs per second", fy=lambda v: f"{v:,.0f}")
    p.curve(lambda a: 2000 * a, color=GAMMA, width=2.0)
    p.curve(lambda a: 480 * a * a, color=BAD, width=2.0)
    p.squares([1, 1], [2000, 480])
    words(c, 9.7, p.at(0, 12000)[1], "true pairs", pos="right", color=GAMMA)
    words(c, 9.7, p.at(0, 16900)[1], "chance pairs", pos="right", color=BAD)
    lines(c, 9.7, 3.6, ("The squares are", "the first test:", "2,000 and 480."), color=GREY)
    says(c, "computed")


@figure("p10-13-problem-two-addresses", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two graphs of the share of the portion against hours from 0 to 200. Left address U: the tumour begins at 5 percent and the kidneys at 3 percent. Right address V: the tumour begins at 4 percent and the kidneys at 1 percent. All curves fall by a half in 60 hours in the tumour, and in 40 or 30 hours in the kidneys.")
def two_addresses(c):
    """P10, Chapter 13, fig:pet-problem-addresses."""
    page(c, FULL, 2.7)
    for j, (tag, t0, t1, k0, k1) in enumerate((("address U", 5, 60, 3, 40), ("address V", 4, 60, 1, 30))):
        p = Plot(c, (1.2 + 6.6 * j, 1.45, 6.4 + 6.6 * j, 5.7), (0, 200), (0, 5))
        p.axes((0, 60, 120, 180), range(6), "hours", "percent of the portion")
        p.curve(lambda t: t0 * left(t, t1), color=MOTHER, width=2.0)
        p.curve(lambda t: k0 * left(t, k1), color=BROWN, width=2.0)
        p.text(84, 2.5, f"kidneys, half in {k1} h", color=BROWN, pos="right")
        p.text(84, 3.15, f"tumour, half in {t1} h", color=MOTHER, pos="right")
        bold(c, 5.4 + 6.6 * j, 5.3, tag)
    says(c, "invented")


def stays(size, way_):
    """The share of the energy of a straight way that ends inside a ball of the given diameter, if all places in the ball start with equal chance."""
    big = np.asarray(size, float) / 2
    return np.where(way_ < 2 * big, 1 - 3 * way_ / (8 * big) + way_**3 / (64 * big**3), 0.75 * big / way_)


@figure("p10-13-problem-lump-and-range", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The share of the energy that stays in a round lump against its diameter from 0.1 to 10 millimetres on an axis that grows by tens. For ways of 0.07 millimetres the share is 52 percent at 0.1 millimetres and near 100 at 1. For 0.28 millimetres it is 13 percent at 0.1 and 79 at 1. For 3.6 millimetres it is 10 percent at 1 and 74 at 10.")
def lump(c):
    """P10, Chapter 13, fig:pet-problem-lump."""
    page(c, FULL, 2.9)
    p = Plot(c, (1.5, 1.45, 9.6, 6.45), (-1, 1), (0, 100))
    for v in (0,):
        p.upright(v, 0, 100, color=PALE, width=0.8, dash="solid")
    p.axes((-1, 0, 1), (0, 25, 50, 75, 100), "diameter of the lump, mm", "energy that stays in the lump, percent", fx=lambda v: f"{10.0**v:g}")
    for w, col, name, y in ((0.07, "#A16207", r"$\alpha$, 0.07 mm", 6.3), (0.28, BETA, r"$^{177}$Lu, 0.28 mm", 5.6), (3.6, "#0E7490", r"$^{90}$Y, 3.6 mm", 4.9)):
        p.curve(lambda v, w=w: 100 * stays(10**v, w), color=col, width=2.0)
        p.squares([0], [100 * float(stays(1, w))], color=col)
        words(c, 9.95, y, name, color=col, pos="right")
    vals = [round(100 * float(stays(d, w))) for w in (0.07, 0.28, 3.6) for d in (0.1, 1, 10)]
    print(vals)
    lines(c, 9.95, 3.7, ("straight ways that", "begin everywhere", "in the lump"), color=GREY)
    says(c, "computed, a model")


@figure("p10-13-error-photo-of-the-organ", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Left, crossed out: a camera in front of a body takes a photograph of the brain. Right: marked molecules went in and out of cells, and the picture is a map of where they stayed.")
def error_photo(c):
    """P10, Chapter 13, fig:pet-error-photo."""
    page(c, FULL, 2.55)
    for x0, x1, head in ((0.1, 6.0, "a photograph of the organ"), (6.35, 13.35, "a map of what went in")):
        card(c, x0, 0.65, x1, 6.3, color=PALE)
        bold(c, (x0 + x1) / 2, 5.85, head)
    rect(c, 0.6, 2.7, 2.0, 3.7, color=INK, fill=tint(GREY, 0.5))
    c.circle((1.3, 3.2), 0.33, color=INK, fill="white", width=1.2, layer=MARK)
    rect(c, 1.0, 3.7, 1.5, 3.95, color=INK, fill=tint(GREY, 0.5))
    c.arrow((3.6, 3.7), (2.15, 3.25), color=GREY, width=1.1)
    body(c, 4.6, 1.0, 4.4, layer=MARK)
    spot(c, 4.6, 5.1, 0.19, 0.22, layer=LABEL)
    cross(c, 2.9, 2.0, 0.6)
    ellipse(c, 8.3, 3.2, 1.45, 1.75, color=BROWN, fill=tint(BROWN, 0.92), width=2.0, layer=FILL)
    rng = np.random.default_rng(8)
    n = 0
    while n < 11:
        a, r = rng.uniform(0, 2 * math.pi), math.sqrt(rng.uniform(0, 1))
        u, v = 8.3 + 1.15 * r * math.cos(a), 3.2 + 1.4 * r * math.sin(a)
        atom(c, u, v, 0.1)
        n += 1
    words(c, 8.3, 1.05, "stayed in the cell", color=GREY)
    way(c, (10.0, 3.2), (11.0, 3.2), color=GAMMA)
    ellipse(c, 12.15, 3.2, 0.85, 1.1, color=INK, fill=DARK, width=1.0, layer=FILL)
    spot(c, 12.15, 3.5, 0.3, 0.33)
    words(c, 12.15, 1.05, "shines", color=GREY)
    says(c, "drawn by us")


@figure("p10-13-summary-address-and-ray", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Four cards in a row. The molecule decides where. The place gives how much stays. The ray decides whether it shows or hurts. The time says how long. Two lines below: photons out give a picture, electrons near give a treatment.")
def summary(c):
    """P10, Chapter 13, fig:pet-summary."""
    page(c, FULL, 2.5)
    cards = (("the molecule", "where it goes", MOTHER), ("the place", "how much stays", BROWN), ("the ray", "what it does there", BETA), ("the half-life", "for how long", CAPTURE))
    for k, (head, text, col) in enumerate(cards):
        x = 0.1 + 3.4 * k
        card(c, x, 4.2, x + 3.05, 6.0, color=col, width=1.6)
        bold(c, x + 1.52, 5.45, head, color=col)
        words(c, x + 1.52, 4.75, text)
    for y, col, a, b in ((3.0, GAMMA, "photons leave the body", "a picture"), (1.65, BETA, "electrons stay near", "a treatment")):
        words(c, 5.0, y, a, pos="left", color=col)
        if col == GAMMA:
            wave(c, (5.3, y), (8.4, y), color=col)
        else:
            c.path([(5.3 + 0.16 * k, y + 0.12 * math.sin(2.1 * k) * (k < 9)) for k in range(10)], color=col, width=1.6)
            c.circle((5.3 + 0.16 * 9, y), 0.08, color=col, fill=col, layer=MARK)
        bold(c, 8.8, y, b, pos="right", color=col)
    says(c, "our picture")
