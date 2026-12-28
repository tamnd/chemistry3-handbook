"""P8, Chapter 12: foams and their borders (sections 12.4 and 12.8 to 12.10, the problems, the history)."""

from _p8_12 import (BACK, BLUE, EDGE, FILL, FULL, HEAD, MAIN, MARK, ORANGE, RED, WATER, Paper, arrow, dot, figure, foam, math, page, polar, random, rows, says, scatter, tint, tumbler, words)

GAS = "#F4F9FD"


@figure("p8-12-wet-to-dry-foam", size=(FULL, 3.0), kind="drawing",
        alt="A glass with foam. At the bottom the bubbles are round balls with much blue liquid between them, and towards the top they become boxes with straight thin walls. Two larger pictures show boxes with "
            "blue corners above, and balls that swim in liquid below.")
def wet_dry(c):
    page(c, FULL, 3.0)
    rnd = random.Random(11)
    box = (0.6, 0.55, 5.4, 6.7)
    foam(c, box, scatter(rnd, 125, box, 0.46), wall=lambda h: 0.012 + 0.05 * max(0, (3.6 - h) / 3) ** 1.3, corner=lambda h: 0.03 + 0.25 * max(0.0, (6.4 - h) / 6) ** 1.6, relax=6)
    tumbler(c, 0.6, 0.55, 4.8, 6.75)
    for y, big, w, k, n, t, u in ((3.95, 4, 0.02, 0.09, 11, "boxes", "a few percent of liquid"), (0.55, 5, 0.09, 0.6, 14, "balls", "more than about a third")):
        r = (7.0, y, 10.2, y + 2.85)
        c.path([(r[0], r[1]), (r[2], r[1]), (r[2], r[3]), (r[0], r[3])], closed=True, color=None, fill=tint(WATER, 0.35), layer=BACK)
        foam(c, r, scatter(random.Random(big), n, r, 0.72), wall=w, corner=k, relax=8, width=0.8)
        c.path([(r[0], r[1]), (r[2], r[1]), (r[2], r[3]), (r[0], r[3])], closed=True, color="muted", width=0.9)
        q = 5.6 if big == 4 else 1.35
        c.circle((4.4, q), 0.45, color=ORANGE, width=1.4, layer=MARK)
        c.segment((4.85, q), (7.0, y + 1.42), color=ORANGE, width=0.9, dash="dashed", layer=MARK)
        words(c, 10.45, y + 1.75, t, pos="right")
        words(c, 10.45, y + 1.25, [u.split(" of ")[0] if big == 4 else "more than about"], pos="right", colour="mutedtext", size="small")
        words(c, 10.45, y + 0.87, "of liquid" if big == 4 else "a third of liquid", pos="right", colour="mutedtext", size="small")


def border(c, x, y, r, w, long, light=0.35, start=90, air=True):
    """A border cut across: three films with the half thickness w, and three faces with the radius r. Gives the size of its body."""
    d = (r + w) / math.sin(math.radians(60))
    out = []
    for k in range(3):
        f = start - 120 * k                  # the film
        m = polar((x, y), f - 60, d)         # the middle of the face to the right of it
        a, b = polar((x, y), f, long), f + 90
        out += [polar(a, b, w), polar(a, b - 180, w)]
        out += [polar(m, f + 90 + 60 * i / 14, r) for i in range(15)]
    c.path(out, closed=True, color=EDGE, width=1.2, fill=tint(WATER, light), layer=FILL)
    return d


@figure("p8-12-rules-of-plateau", size=(FULL, 2.45), kind="drawing",
        alt="Left, three flat films in space meet in one upright line with 120 degrees between them. Middle, the line cut across: a blue body with three hollow sides, and a film at each of its three corners. Right, "
            "four lines run from one point to the corners of a tetrahedron, with 109.5 degrees between them.")
def plateau(c):
    page(c, FULL, 2.45)

    def at(x, y, z, o):
        return o[0] + x + 0.12 * y, o[1] + z + 0.42 * y
    o, r, h = (2.15, 1.75), 1.75, 2.9
    walls = []
    for a in (75, 195, 315):
        p = (r * math.cos(math.radians(a)), r * math.sin(math.radians(a)))
        walls.append((p[1], [at(0, 0, 0, o), at(*p, 0, o), at(*p, h, o), at(0, 0, h, o)]))
    for _, w in sorted(walls, reverse=True):
        c.path(w, closed=True, color=EDGE, width=0.9, fill=tint(WATER, 0.6), opacity=0.8, layer=FILL)
    c.segment(at(0, 0, 0, o), at(0, 0, h, o), color=WATER, width=4.0, layer=MAIN)
    words(c, 2.15, 0.35, "three films, 120°")
    border(c, 6.65, 3.3, 1.3, 0.05, 2.0)
    words(c, 6.65, 0.35, "the border, cut")
    # four borders in a corner
    o = (11.2, 3.25)
    s = 2.0
    ends = [(0, 0, 1)] + [(math.sqrt(8) / 3 * math.cos(math.radians(a)), math.sqrt(8) / 3 * math.sin(math.radians(a)), -1 / 3) for a in (20, 140, 260)]
    pts = [at(*(s * v for v in e), o) for e in ends]
    for i in range(4):
        for j in range(i):
            c.path([o, pts[i], pts[j]], closed=True, color=None, fill=tint(WATER, 0.7), opacity=0.45, layer=BACK)
    for p in pts:
        c.segment(o, p, color=WATER, width=4.0)
    c.circle(o, 0.11, color=WATER, width=1, fill=WATER)
    words(c, 11.2, 0.35, "four borders, 109.5°")


@figure("p8-12-border-drinks", size=(FULL, 2.8), kind="drawing",
        alt="A border cut across, with three hollow sides and three thin walls. Words give the pressure: in the wall that of the gas, in the border 60 Pa less. Blue arrows go from the walls into the border. The radius "
            "of a face, 0.5 mm, is marked.")
def border_drinks(c):
    page(c, FULL, 2.8)
    x, y, r = 6.3, 3.1, 2.3
    d = border(c, x, y, r, 0.1, 3.7, start=90)
    for a in (90, 210, 330):
        arrow(c, polar((x, y), a, 3.4), polar((x, y), a, 1.7), BLUE, 2.4, layer=MARK)
    m = polar((x, y), 30, d)
    c.arrow(m, polar(m, 180 + 38, r), width=1.0)
    c.circle(m, 0.05, color="ink", fill="ink", width=0.5)
    words(c, m[0] + 0.15, m[1] + 0.1, "radius 0.5 mm", pos="right")
    words(c, x, y, "−60 Pa", colour="ink")
    words(c, 0.3, 5.3, "gas: we call it 0 Pa", pos="right")
    words(c, 0.3, 4.75, "wall: 0 Pa, too", pos="right", colour=BLUE)
    c.segment((3.6, 4.75), (x - 0.12, 5.6), color=BLUE, width=0.7)
    words(c, 0.3, 0.3, "border: 60 Pa lower, so the water goes in", pos="right")


def _start(seed=5, n=58, box=(0, 0, 2.6, 4.0)):
    return scatter(random.Random(seed), n, box, 0.33, 8000)


@figure("p8-12-three-ways-to-die", size=(FULL, 2.6), kind="drawing",
        alt="Four glasses. First, a foam of small wet bubbles. Drains: the same bubbles with thin walls, and more liquid below. Coarsens: few large bubbles, and the top at the same height. Breaks: the top has sunk and is "
            "torn, and some bubbles are gone.")
def three_ways(c):
    page(c, FULL, 2.6)
    w, top = 2.6, 5.4
    for k, t in enumerate(("at first", "drains", "coarsens", "breaks")):
        x = 0.35 + 3.4 * k
        low = (1.35, 2.15, 1.75, 1.75)[k]
        c.path([(x, 0.85), (x + w, 0.85), (x + w, low + 0.03), (x, low + 0.03)], closed=True, color=None, fill=tint(WATER, 0.35), layer=BACK)
        sites = [(x + u, low + v * (top - low) / 4.0) for u, v in _start()]
        box = (x, low, x + w, top)
        if k == 0:
            foam(c, box, sites, wall=0.028, corner=0.13, relax=3)
        elif k == 1:
            foam(c, box, sites, wall=0.008, corner=0.025, relax=3)
        elif k == 2:
            foam(c, box, scatter(random.Random(8), 13, box, 0.7), wall=0.016, corner=0.09, relax=4, width=0.6)
        else:
            foam(c, box, sites, wall=0.016, corner=0.07, relax=3, keep=lambda u, v, x=x: v < 3.55 + 0.45 * math.sin(3.1 * (u - x) + 0.4) + 0.25 * math.sin(7 * (u - x)))
        c.segment((x - 0.12, top), (x + w + 0.12, top), color=RED, width=0.9, dash="dashed", layer=MARK)
        tumbler(c, x, 0.85, w, 5.1)
        words(c, x + w / 2, 0.4, t)
    words(c, 13.35, 6.35, "The dashed line is the top at the start.", pos="left", colour="mutedtext", size="small")


@figure("p8-12-check-beer", size=(FULL, 2.55), kind="drawing",
        alt="Three glasses. In the left one the liquid is high, the top of the foam is at the dashed line, and the bubbles have thin walls and corners. In the middle one some large bubbles stand among many small ones, "
            "with the top near the dashed line. In the right one the top has fallen and is torn.")
def check_beer(c):
    page(c, FULL, 2.55)
    w, top = 3.2, 5.55
    for k in range(3):
        x = 0.75 + 4.4 * k
        low = (2.7, 1.8, 1.8)[k]
        beer = "#D9A441"
        c.path([(x, 0.6), (x + w, 0.6), (x + w, low + 0.03), (x, low + 0.03)], closed=True, color=None, fill=tint(beer, 0.35), layer=BACK)
        c.segment((x, low), (x + w, low), color="#8A6414", width=0.8, layer=BACK)
        box = (x, low, x + w, top)
        if k == 0:
            foam(c, box, scatter(random.Random(3), 60, box, 0.32), wall=0.009, corner=0.02, relax=4)
        elif k == 1:
            big = [(x + 0.75, 3.0), (x + 2.35, 4.4), (x + 2.3, 2.6), (x + 0.8, 4.65)]
            small = [p for p in scatter(random.Random(4), 90, box, 0.3) if all(math.dist(p, q) > 0.72 for q in big)]
            foam(c, box, big + small, wall=0.018, corner=0.1, relax=0, weights=[0.42] * 4 + [0.0] * len(small))
        else:
            foam(c, box, scatter(random.Random(6), 75, box, 0.32), wall=0.02, corner=0.09, relax=3,
                 keep=lambda u, v, x=x: v < 3.35 + 0.5 * math.sin(2.6 * (u - x) + 2.4) + 0.25 * math.sin(8 * (u - x)))
        c.segment((x - 0.15, top), (x + w + 0.15, top), color=RED, width=0.9, dash="dashed", layer=MARK)
        tumbler(c, x, 0.6, w, 5.5)
    words(c, 6.73, 0.2, "The dashed line is the top of the foam at the start.", colour="mutedtext", size="small")


# ------------------------------------------------------------------------------------------------------ the home lab
def cup(c, x, y, low, high, h):
    """A clear plastic cup from the side: half widths low and high."""
    c.path([(x - high, y + h), (x - low, y), (x + low, y), (x + high, y + h)], color="#57606B", width=1.5, layer=MARK)


@figure("p8-12-lab-foam", size=(FULL, 3.25), kind="apparatus",
        alt="A flat tray with two clear cups. One has the label PLAIN, the other the label SUGAR, and both say LAB, DO NOT DRINK. In each cup there is liquid below and foam above, with a pen mark at the top of the liquid and "
            "one at the top of the foam. A coin leans at the outside of the first cup.")
def lab_foam(c):
    page(c, FULL, 3.25)
    c.path([(0.5, 1.45), (0.75, 0.95), (12.7, 0.95), (12.95, 1.45)], color="ink", width=2.0)
    words(c, 6.73, 0.45, "a flat tray with an edge")
    h = 5.9
    for x, t, liquid, top in ((3.6, "PLAIN", 17, 78), (9.6, "SUGAR", 13, 73)):
        y = 1.0
        low, high = 1.3, 1.75
        mm = 0.062

        def half(z, low=low, high=high):
            return low + (high - low) * z / h
        zl, zt = liquid * mm, top * mm
        c.path([(x - low, y), (x + low, y), (x + half(zl), y + zl), (x - half(zl), y + zl)], closed=True, color=EDGE, width=0.8, fill=tint(WATER, 0.6), layer=BACK)
        box = (x - half(zt), y + zl, x + half(zt), y + zt)
        foam(c, box, scatter(random.Random(9), 125, box, 0.27, 9000), wall=0.012, corner=0.05, relax=3, width=0.4,
             cut=[(s, -(high - low) / h, s * x + low - 0.03 - y * (high - low) / h) for s in (1, -1)])
        cup(c, x, y, low, high, h)
        # the label
        c.path([(x - 1.12, y + 2.05), (x + 1.12, y + 2.05), (x + 1.12, y + 3.75), (x - 1.12, y + 3.75)], closed=True, color="ink", width=0.9, fill="white", layer=MARK)
        words(c, x, y + 2.9, [t, "LAB, DO", "NOT DRINK"], line=0.47, size="small")
        for z, say in ((zl, "top of the liquid"), (zt, "top of the foam")):
            c.segment((x + half(z) - 0.45, y + z), (x + half(z) + 0.12, y + z), color=HEAD, width=2.2, layer=MARK)
            if x < 5:
                words(c, 5.62, y + z, say, pos="right", size="small")
                c.segment((x + half(z) + 0.18, y + z), (5.55, y + z), color="muted", width=0.6)
    # the coin leans at the cup
    a = [(1.72 + 0.17 * math.cos(math.radians(q)) + 0.12 * math.sin(math.radians(q)), 1.52 + 0.5 * math.sin(math.radians(q))) for q in range(0, 360, 10)]
    c.path(a, closed=True, color="ink", width=1.0, fill="#D9B44A", layer=MARK)
    words(c, 1.0, 2.45, "a coin")
    c.segment((1.2, 2.25), (1.6, 1.95), color="muted", width=0.6)


PLAIN = ((0, 6, 79), (2, 13, 78), (4, 17, 78), (8, 21, 76), (16, 24, 73), (30, 25, 68))
SUGAR = ((0, 5, 74), (2, 10, 74), (4, 13, 73), (8, 18, 72), (16, 22, 70), (30, 25, 66))


def when(pts, goal):
    """The time at which the liquid of an invented run reaches the height `goal`, on straight lines between the marks."""
    for (a, p, _), (b, q, _) in zip(pts, pts[1:], strict=False):
        if p <= goal <= q:
            return a + (b - a) * (goal - p) / (q - p)
    raise ValueError(goal)


assert (round(when(PLAIN, 16.5), 2), round(when(SUGAR, 17.5), 1)) == (3.75, 7.6)


@figure("p8-12-foam-over-an-hour", size=(FULL, 2.7), kind="graph",
        alt="A graph of height in millimetres against time from 0 to 30 minutes. Two upper lines, the tops of the foams, sink slowly from 79 and 74 to 68 and 66. Two lower lines, the liquids, rise fast from 6 and 5 and "
            "flatten at 25. The half times 3.8 and 7.6 minutes are marked.")
def over_an_hour(c):
    page(c, FULL, 2.7)
    p = Paper(c, (1.4, 11.3), (1.2, 6.0), (0, 30), (0, 90))
    p.left([0, 30, 60, 90], "height in the cup, in mm")
    p.bottom([0, 5, 10, 15, 20, 25, 30], "time, in min")
    for pts, k, mark in ((PLAIN, BLUE, "ring"), (SUGAR, ORANGE, "square")):
        for j in (1, 2):
            c.path([p.at(q[0], q[j]) for q in pts], color=k, width=1.8)
            for q in pts:
                dot(c, p.at(q[0], q[j]), mark, k)
    for pts, goal, k, t in ((PLAIN, 16.5, BLUE, "3.8"), (SUGAR, 17.5, ORANGE, "7.6")):
        u = when(pts, goal)
        c.segment(p.at(u, goal), p.at(u, 0), color=k, width=1.0, dash="dashed")
    words(c, *p.at(9.5, 6), "half back after 3.8 and 7.6 min", pos="right", size="small")
    words(c, 11.5, p.at(0, 71)[1], ["foam, PLAIN"], pos="right", colour=BLUE, size="small")
    words(c, 11.5, p.at(0, 62)[1], ["foam, SUGAR"], pos="right", colour=ORANGE, size="small")
    words(c, 11.5, p.at(0, 28)[1], ["liquids"], pos="right", size="small")
    says(c, 13.35, 6.4, "invented")


# ------------------------------------------------------------------------------------------------------ the film that drains
EDGES = [(float(q["time_s"]), float(q["thickness_um"])) for q in rows("P8/soap-film-drains/extract/thickness.csv") if q["place"] == "edge"]
assert len(EDGES) == 23


@figure("p8-12-film-gets-thinner", size=(FULL, 2.9), kind="graph",
        alt="A graph with both scales in steps of ten. 23 measured points fall from 3.8 micrometres at 9 s to 0.7 micrometres at 530 s. A computed line goes through them and is flat at early times.")
def film_thinner(c):
    page(c, FULL, 2.9)
    p = Paper(c, (1.6, 12.8), (1.25, 6.4), (1, 1000), (0.1, 10), xlog=True, ylog=True)
    p.left([0.1, 0.3, 1, 3, 10], "thickness, in µm", grid=True)
    p.bottom([1, 10, 100, 1000], "time, in s", grid=True)
    p.curve(lambda t: (0.034 + 0.00313 * t) ** -0.5, 1, 1000, color=ORANGE, width=1.8)
    for q in EDGES:
        dot(c, p.at(*q), "dot", EDGE, 0.08)
    words(c, *p.at(1.4, 3.2), "the line of step 5", pos="right", colour=ORANGE)
    words(c, *p.at(12, 1.0), "23 points, measured", pos="right", colour=EDGE)


SIX = ((9.3, 3.8), (22.2, 2.8), (45.6, 2.3), (126.9, 1.6), (263.0, 1.1), (529.5, 0.7))
assert all(q in EDGES for q in SIX)


@figure("p8-12-problem-film-and-root", size=(FULL, 2.6), kind="graph",
        alt="Six points of the thickness from 0.7 to 3.8 micrometres against one over the root of the time from 0 to 0.35. The points rise, first steeply and then less so.")
def root(c):
    page(c, FULL, 2.6)
    p = Paper(c, (1.6, 12.6), (1.3, 5.8), (0, 0.35), (0, 4))
    p.left([0, 1, 2, 3, 4], "thickness, in µm", grid=True)
    p.bottom([0, 0.1, 0.2, 0.3], "one over the root of the time in seconds, $t^{-1/2}$", grid=True)
    for t, h in SIX:
        dot(c, p.at(t ** -0.5, h), "dot", EDGE)
    words(c, *p.at(9.3 ** -0.5, 3.55), "9.3 s", size="small")
    words(c, *p.at(529.5 ** -0.5 + 0.004, 0.5), "529.5 s", pos="right", size="small")
    says(c, 13.3, 6.2, "measured")


HEADS = {"A": ((0, 5, 90), (1, 14, 90), (2, 19, 89), (4, 24, 88), (8, 27, 85), (16, 29, 80)), "B": ((0, 5, 90), (1, 8, 80), (2, 11, 71), (4, 16, 57), (8, 22, 43), (16, 28, 34))}


@figure("p8-12-problem-two-heads", size=(FULL, 2.6), kind="graph",
        alt="Two graphs of height against time from 0 to 16 minutes. In glass A the liquid rises fast to 29 mm and the top of the foam sinks from 90 to 80 mm. In glass B the liquid rises slowly to 28 mm and the top falls "
            "from 90 to 34 mm.")
def two_heads(c):
    page(c, FULL, 2.6)
    for x, (name, pts) in zip((1.3, 8.0), HEADS.items(), strict=True):
        p = Paper(c, (x, x + 5.0), (1.2, 5.55), (0, 16), (0, 100))
        p.left([0, 30, 60, 90], "height, in mm", grid=True)
        p.bottom([0, 4, 8, 12, 16], "time, in min")
        for j, k, mark, t in ((1, BLUE, "dot", "liquid"), (2, ORANGE, "ring", "top of the foam")):
            c.path([p.at(q[0], q[j]) for q in pts], color=k, width=1.7)
            for q in pts:
                dot(c, p.at(q[0], q[j]), mark, k)
            words(c, *p.at(16, 19 if j == 1 else 68 if name == "A" else 52), t, pos="left", colour=k, size="small")
        words(c, x + 4.9, 5.95, f"glass {name}", pos="left")
    says(c, 13.35, 0.35, "invented")


# ------------------------------------------------------------------------------------------------------ frames and walls
@figure("p8-12-problem-cross-or-two-forks", size=(FULL, 2.2), kind="drawing",
        alt="Two squares with a dot at each corner and the side s. Left, two diagonals form a cross. Right, a short line in the middle has a fork of two lines at each end that reach the four corners; the angles are 120 degrees.")
def cross_or_forks(c):
    page(c, FULL, 2.2)
    s, y = 3.8, 1.05
    for x, t in ((1.4, "a cross"), (8.1, "two forks")):
        q = [(x, y), (x + s, y), (x + s, y + s), (x, y + s)]
        c.path(q, closed=True, color="muted", width=0.8, dash="dashed")
        if x < 5:
            lines = [(q[0], q[2]), (q[1], q[3])]
        else:
            d = s / 2 * math.tan(math.radians(30))
            a, b = (x + d, y + s / 2), (x + s - d, y + s / 2)
            assert abs(2 * math.sqrt(2) - (1 + math.sqrt(3)) - (2 * math.sqrt(2) * s - 4 * math.dist(q[0], a) - math.dist(a, b)) / s) < 1e-9
            lines = [(q[0], a), (q[3], a), (a, b), (b, q[1]), (b, q[2])]
            c.path([polar(a, 120 - 120 * i / 20, 0.45) for i in range(21)], color="ink", width=0.8)
            words(c, a[0] + 0.72, a[1] + 0.42, "120°", size="small")
        for g in lines:
            c.segment(*g, color=WATER, width=2.6)
        for p in q:
            c.circle(p, 0.12, color="ink", width=0.8, fill="ink", layer=MARK)
        c.arrow((x, y - 0.32), (x + s, y - 0.32), both=True)
        c.text((x + s / 2, y - 0.58), "$s$")
        words(c, x + s / 2, y + s + 0.4, t)


def walls(c, x, y, n, side, out=0.75):
    """A bubble with n equal walls that meet at 120° at each corner: an arc on each side of a regular polygon."""
    big = side / (2 * math.sin(math.pi / n))
    turn = math.radians((120 - (180 - 360 / n)) / 2)          # between the straight side and the wall at the corner
    pts = [polar((x, y), 360 * k / n + 180 / n + 90, big) for k in range(n)]
    way = []
    for a, b in zip(pts, pts[1:] + pts[:1], strict=True):
        m = ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        u = math.atan2(m[1] - y, m[0] - x)
        for i in range(20):
            t = 2 * i / 20 - 1
            if abs(turn) < 1e-9:
                h = 0.0
            else:
                r = side / 2 / math.sin(turn)
                h = math.copysign(math.sqrt(r * r - (t * side / 2) ** 2), r) - r * math.cos(turn)
            q = (m[0] + (b[0] - a[0]) / 2 * t, m[1] + (b[1] - a[1]) / 2 * t)
            way.append((q[0] + h * math.cos(u), q[1] + h * math.sin(u)))
    c.path(way, closed=True, color=WATER, width=2.4, fill=GAS, layer=FILL)
    for p in pts:
        a = math.degrees(math.atan2(p[1] - y, p[0] - x))
        c.segment(p, polar(p, a, out), color=WATER, width=2.4)


@figure("p8-12-problem-six-sides", size=(FULL, 2.0), kind="drawing",
        alt="Three bubbles seen from above. The one with four walls has walls that bulge outwards, the one with six has straight walls, and the one with eight has walls that bend inwards. At each corner a third wall goes outwards.")
def six_sides(c):
    page(c, FULL, 2.0)
    for x, n, side in ((2.0, 4, 1.35), (6.4, 6, 1.3), (11.1, 8, 1.2)):
        walls(c, x, 2.85, n, side, 0.6)
        words(c, x, 0.3, f"{('four', 'six', 'eight')[(n - 4) // 2]} walls")


@figure("p8-12-history-soap-films", size=(FULL, 2.9), kind="drawing",
        alt="A cube of thick wire on a handle over a bowl. Inside, films run from the twelve wires inwards and meet in a small square film in the middle. From each corner of the small square two lines go to corners of the cube.")
def history(c):
    page(c, FULL, 2.9)

    def at(x, y, z):
        return 6.7 + 1.75 * x + 0.75 * y, 3.75 + 1.75 * z + 0.42 * y
    k = 0.22
    corners = [(a, b, d) for a in (-1, 1) for b in (-1, 1) for d in (-1, 1)]
    # the small square lies upright in the plane y = 0
    inner = {(a, d): (k * a, 0.0, k * d) for a in (-1, 1) for d in (-1, 1)}
    sheets = []
    for a in (-1, 1):
        for d in (-1, 1):
            sheets.append((0.0, [(a, -1, d), (a, 1, d), inner[a, d]]))
    for b in (-1, 1):
        for d in (-1, 1):
            sheets.append((b, [(-1, b, d), (1, b, d), inner[1, d], inner[-1, d]]))
        for a in (-1, 1):
            sheets.append((b, [(a, b, -1), (a, b, 1), inner[a, 1], inner[a, -1]]))
    sheets.append((0.0, [inner[-1, -1], inner[1, -1], inner[1, 1], inner[-1, 1]]))
    assert len(sheets) == 13
    for _, s in sorted(sheets, key=lambda q: -q[0]):
        c.path([at(*p) for p in s], closed=True, color=None, fill=tint(WATER, 0.62), opacity=0.3, layer=FILL)
    for a, b, d in corners:
        c.segment(at(a, b, d), at(*inner[a, d]), color=WATER, width=1.8, layer=MAIN)
    sq = [at(*inner[q]) for q in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    c.path(sq, closed=True, color=WATER, width=2.0, fill=tint(WATER, 0.45), layer=MAIN)
    for p in corners:
        for q in corners:
            if p < q and sum(u != v for u, v in zip(p, q, strict=True)) == 1:
                back = p[1] == 1 and q[1] == 1
                c.segment(at(*p), at(*q), color="ink", width=2.0 if back else 3.0, layer=MAIN if back else MARK)
    c.path([at(-1, 1, 1), (6.7, 7.05), at(1, 1, 1)], color="ink", width=1.4, layer=BACK)
    c.path([at(-1, -1, 1), (6.7, 7.05), at(1, -1, 1)], color="ink", width=1.4, layer=MARK)
    c.path([(6.7, 7.05), (6.7, 7.36)], color="ink", width=2.4)
    c.path([(2.4, 1.15), (2.9, 0.45), (3.6, 0.15), (9.8, 0.15), (10.5, 0.45), (11.0, 1.15)], color="#57606B", width=1.6)
    c.path([(2.55, 0.93), (2.9, 0.45), (3.6, 0.15), (9.8, 0.15), (10.5, 0.45), (10.85, 0.93)], closed=True, color=None, fill=tint(WATER, 0.6), layer=BACK)
    words(c, 11.2, 0.55, "soap water", pos="right", size="small")
    q = at(*inner[1, 1])
    words(c, 11.0, 5.75, ["Four lines", "in a corner"], pos="right", size="small", line=0.36)
    c.segment((10.9, 5.7), (q[0] + 0.08, q[1] + 0.06), color="mutedtext", width=0.8, layer=MARK)
    q = at(-0.6, -0.5, 0.6)
    words(c, 2.5, 5.75, ["Three films", "in a line"], pos="left", size="small", line=0.36)
    c.segment((2.6, 5.7), q, color="mutedtext", width=0.8, layer=MARK)
