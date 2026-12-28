"""P9, Chapter 2: the energy maps. Heights are drawn and not to scale. T1 lies below S1 and stands to the side."""

from _p9_jab import (
    BAD,
    DONE,
    FULL,
    GLOW,
    GREY,
    HEAT,
    INK,
    LIGHT,
    PALE,
    SPIN,
    ball,
    bold,
    card,
    dot,
    figure,
    heat,
    light,
    math,
    page,
    ring,
    state,
    tint,
    turn,
    words,
)

COLOURS = "real"

S0, T1, S1, S2 = 0.8, 3.25, 4.45, 6.45   # heights in centimetres on the large map
FEW = (0.3, 0.58, 0.84)
HIGH = (0.3, 0.6, 0.9, 1.2, 1.5, 1.8, 2.0)


@figure("p9-02-map-drawn-step-by-step", size=(FULL, 3.3), aspect="auto", kind="drawing",
        alt="An energy map with three heavy lines above one another, S0, S1 and S2, and T1 at the side below S1. Thin rungs stand above each line. A straight arrow goes up to S2. A wavy arrow goes sideways to a high rung of S1, "
            "another one down to its lowest rung. From there go a straight arrow down for the glow, a wavy arrow down for heat, and a dashed arrow to the side to T1.")
def whole(c):
    """P9, Chapter 2, fig:jab-map, the last of the six steps."""
    page(c, FULL, 3.3)
    c.arrow((0.55, 0.6), (0.55, 7.9), color="muted", width=0.9)
    words(c, 0.35, 8.12, "energy", pos="right")
    state(c, 1.8, 9.0, S0, "S$_0$", rungs=FEW)
    state(c, 1.8, 9.0, S1, "S$_1$", rungs=FEW[:2])
    for d in HIGH[2:]:
        c.segment((4.9, S1 + d), (9.0, S1 + d), color=INK, width=0.6)
    state(c, 1.8, 4.3, S2, "S$_2$", rungs=FEW)
    state(c, 10.7, 13.0, T1, "T$_1$", color=SPIN, rungs=(0.3, 0.6, 0.9, 1.2))
    light(c, (2.5, S0), (2.5, S2), color=LIGHT)
    words(c, 2.7, 2.5, "light goes in", pos="right", color=LIGHT)
    heat(c, (4.3, S2), (5.05, S2), turns=2)
    words(c, 5.1, 6.78, "internal conversion", pos="right", color=HEAT)
    heat(c, (5.75, S2 - 0.1), (5.75, S1 + 0.05), turns=5)
    words(c, 9.2, 5.75, "heat goes out", pos="right", color=HEAT)
    dot(c, 6.75, S1, r=0.16)
    light(c, (6.35, S1 - 0.05), (6.35, S0 + 0.03))
    words(c, 6.15, 2.5, "glow", pos="left", color=GLOW)
    heat(c, (7.35, S1 - 0.05), (7.35, S0 + 0.03), turns=9)
    words(c, 7.6, 2.5, "heat", pos="right", color=HEAT)
    turn(c, (9.0, S1), (10.7, S1))
    words(c, 9.85, S1 + 0.36, "spin", color=SPIN)
    words(c, 11.85, 2.8, "other spin", color=SPIN)


@figure("p9-02-straight-and-wavy", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Four arrows in four fields. A straight arrow up: a photon is taken. A straight arrow down: a photon is given. A wavy arrow: heat, no photon. A dashed arrow to the side: a spin turns, no photon.")
def arrows(c):
    """P9, Chapter 2, fig:jab-arrows."""
    page(c, FULL, 2.35)
    text = (("a photon", "is taken"), ("a photon", "is given"), ("no photon,", "heat or shaking"), ("no photon,", "a spin turns"))
    heads = (("straight, up", LIGHT), ("straight, down", GLOW), ("wavy", HEAT), ("dashed, sideways", SPIN))
    for k in range(4):
        x = 0.1 + 3.33 * k
        card(c, x, 0.15, x + 3.2, 5.8, fill="white")
        m = x + 1.6
        words(c, m, 5.35, bold(heads[k][0]), color=heads[k][1])
        for j, s in enumerate(text[k]):
            words(c, m, 1.25 - 0.52 * j, s)
        if k < 3:
            c.segment((x + 0.6, 2.05), (x + 2.6, 2.05), color=INK, width=2.0)
            c.segment((x + 0.6, 4.65), (x + 2.6, 4.65), color=INK, width=2.0)
        if k == 0:
            light(c, (m, 2.05), (m, 4.62), color=LIGHT)
        elif k == 1:
            light(c, (m, 4.65), (m, 2.08))
        elif k == 2:
            heat(c, (m, 4.65), (m, 2.08), turns=6)
        else:
            c.segment((x + 0.3, 3.4), (x + 1.1, 3.4), color=INK, width=2.0)
            c.segment((x + 2.15, 3.4), (x + 2.95, 3.4), color=SPIN, width=2.0)
            turn(c, (x + 1.1, 3.4), (x + 2.15, 3.4))


@figure("p9-02-check-read-the-map", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="An energy map with S0, S1 and S2. Arrow A is straight and goes up from S0 to S2. Arrow B is wavy and goes sideways from S2 to a high rung of S1. Arrow C is wavy and goes down to the lowest rung of S1. Arrow D is straight and goes down to S0.")
def nameless(c):
    """P9, Chapter 2, fig:jab-check-map."""
    page(c, FULL, 2.7)
    a, b, d = 0.6, 3.6, 5.5
    state(c, 1.6, 11.6, a, "S$_0$", rungs=FEW)
    state(c, 1.6, 11.6, b, "S$_1$", rungs=FEW[:2])
    for h in (0.9, 1.2, 1.5, 1.9):
        c.segment((6.2, b + h), (11.6, b + h), color=INK, width=0.6)
    state(c, 1.6, 5.2, d, "S$_2$", rungs=FEW)
    light(c, (2.9, a), (2.9, d))
    heat(c, (5.2, d), (6.45, d), turns=3)
    heat(c, (7.6, d - 0.1), (7.6, b + 0.05), turns=5)
    light(c, (9.6, b - 0.03), (9.6, a + 0.03))
    for s, x, y in (("A", 2.45, 2.5), ("B", 5.8, 5.95), ("C", 7.6, 5.95), ("D", 10.05, 2.5)):
        words(c, x, y, bold(s), size="large")


@figure("p9-02-many-molecules-one-map", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="A map with S1 at the top, S0 at the bottom and T1 at the side. Three arrows leave S1. Beside the arrow of the glow stand 12 blue dots, beside the arrow of heat 17 grey dots, and at the triplet one orange dot.")
def thirty(c):
    """P9, Chapter 2, fig:jab-many. Thirty times 0.39, 0.59 and 0.02, rounded: 12, 17 and 1."""
    page(c, FULL, 3.0)
    s0, s1, t1 = 0.7, 6.2, 4.3
    state(c, 1.2, 9.2, s0, "S$_0$")
    state(c, 1.2, 9.2, s1, "S$_1$")
    state(c, 10.6, 12.7, t1, "T$_1$", color=SPIN)
    words(c, 5.2, 7.0, "thirty molecules begin here")
    light(c, (2.1, s1), (2.1, s0 + 0.03))
    heat(c, (5.6, s1), (5.6, s0 + 0.03), turns=10)
    turn(c, (9.2, s1), (11.6, t1 + 0.55))
    for k in range(12):
        ball(c, 2.85 + 0.55 * (k % 3), 4.7 - 0.62 * (k // 3), 0.2, color=GLOW)
    words(c, 2.65, 2.05, bold("12 as light"), pos="right", color=GLOW)
    for k in range(17):
        ball(c, 6.35 + 0.55 * (k % 5), 4.7 - 0.62 * (k // 5), 0.2, color=GREY)
    words(c, 6.15, 2.05, bold("17 as heat"), pos="right", color=HEAT)
    ball(c, 11.65, t1 + 0.27, 0.2, color=SPIN)
    words(c, 11.65, 3.75, bold("1 as a triplet"), color=SPIN)


@figure("p9-02-error-one-molecule-visits-all", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Left, crossed out: one numbered path that goes from S0 up to S2, down to S1, down to S0 as a glow and then on to T1. Right: three arrows that leave S1, the one for heat thick, the one for the glow a little thinner, the one to T1 a hair.")
def story(c):
    """P9, Chapter 2, fig:jab-story-or-set. The widths on the right are as 0.59, 0.39 and 0.02."""
    page(c, FULL, 2.7)
    card(c, 0.1, 0.1, 6.55, 6.75)
    card(c, 6.85, 0.1, 13.35, 6.75)
    words(c, 3.3, 6.35, bold("read as a story: wrong"), color=BAD)
    words(c, 10.1, 6.35, bold("read as a set of ways"), color=DONE)
    a, t, b, d = 0.7, 2.6, 3.7, 5.3
    state(c, 1.0, 4.4, a, "S$_0$")
    state(c, 1.0, 4.4, b, "S$_1$")
    state(c, 1.0, 2.4, d, "S$_2$")
    state(c, 5.3, 6.3, t, color=SPIN)
    words(c, 5.8, t - 0.38, "T$_1$", color=SPIN)
    for n, (p, q) in enumerate((((1.4, a), (1.4, d)), ((2.3, d), (2.6, b + 0.04)), ((3.2, b), (3.2, a + 0.04)), ((4.4, a + 0.05), (5.5, t - 0.05)))):
        c.arrow(p, q, color=GREY, width=1.6)
        x, y = (p[0] + q[0]) / 2 + (0.32 if n < 3 else 0.35), (p[1] + q[1]) / 2 - (0.25 if n == 3 else 0.0)
        words(c, x, y if n else 2.1, str(n + 1), color=GREY)
    c.segment((0.9, 0.9), (6.1, 5.7), color=BAD, width=2.2)
    state(c, 7.8, 11.3, a, "S$_0$")
    state(c, 7.8, 11.3, b, "S$_1$")
    state(c, 12.1, 13.1, t, color=SPIN)
    words(c, 12.6, t - 0.38, "T$_1$", color=SPIN)
    for x, w, hue, s in ((8.7, 0.39, GLOW, "39"), (10.2, 0.59, GREY, "59")):
        c.polygon([(x - w / 2, b), (x + w / 2, b), (x + w / 2, a + 0.45), (x - w / 2, a + 0.45)], fill=tint(hue, 0.5), color=hue, width=0.8)
        c.polygon([(x - w / 2 - 0.13, a + 0.45), (x + w / 2 + 0.13, a + 0.45), (x, a + 0.04)], fill=tint(hue, 0.5), color=hue, width=0.8)
        words(c, x, 4.1, s, color=hue)
    c.segment((11.3, b), (12.35, t + 0.25), color=SPIN, width=0.7)
    c.arrow((12.2, t + 0.41), (12.4, t + 0.2), color=SPIN, width=0.7)
    words(c, 12.15, 3.45, "2", color=SPIN)
    words(c, 9.7, 4.95, "of a hundred")


@figure("p9-02-what-the-map-hides", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three cards. No place: T1 stands to the side, but no atom goes to the right. No shape: two different molecules beside one and the same small map. No neighbour: a molecule with another one close to it that is not on the map.")
def hides(c):
    """P9, Chapter 2, fig:jab-hides."""
    page(c, FULL, 2.5)
    heads = ("no place", "no shape", "no neighbour")
    text = (("To the side means other", "spin. Nothing goes there."), ("Two molecules can have", "the same map."), ("Who stands beside it", "is not drawn."))
    for k in range(3):
        x = 0.1 + 4.45 * k
        card(c, x, 0.1, x + 4.3, 6.2)
        words(c, x + 2.15, 5.8, bold(heads[k]))
        for j, s in enumerate(text[k]):
            words(c, x + 2.15, 1.15 - 0.52 * j, s)
    state(c, 0.9, 2.3, 2.1, rungs=(0.2, 0.4))
    state(c, 0.9, 2.3, 4.5, rungs=(0.2, 0.4))
    state(c, 3.1, 4.1, 3.8, color=SPIN, rungs=(0.2, 0.4))
    c.arrow((0.9, 2.75), (4.1, 2.75), color=BAD, width=1.2)
    c.segment((2.95, 2.5), (3.4, 3.0), color=BAD, width=1.8)
    c.segment((2.95, 3.0), (3.4, 2.5), color=BAD, width=1.8)
    x = 4.55
    for y in (2.3, 4.2):
        c.segment((x + 2.75, y), (x + 3.9, y), color=INK, width=2.0)
    pts = [(x + 0.55, 4.6), (x + 1.1, 4.95), (x + 1.65, 4.6), (x + 2.2, 4.95)]
    c.path(pts, color=GREY, width=1.6)
    for p in pts:
        c.circle(p, 0.17, fill=tint(GREY, 0.6), color=INK, width=0.8)
    pts = [(x + 0.9, 2.35), (x + 0.9, 3.05), (x + 1.6, 3.05), (x + 1.6, 2.35)]
    c.path([*pts, pts[0]], color=GREY, width=1.6)
    for p in pts:
        c.circle(p, 0.17, fill=tint(GREY, 0.6), color=INK, width=0.8)
    for y in (4.6, 2.75):
        c.arrow((x + 2.4 if y > 4 else x + 1.95, y), (x + 2.75, 3.75 if y > 4 else 2.95), color="muted", width=0.9)
    x = 9.0
    ball(c, x + 1.5, 3.4, 0.42, excited=True)
    ball(c, x + 2.75, 3.75, 0.34, color=DONE)
    words(c, x + 2.75, 4.45, "?", color=DONE, size="large")
    words(c, x + 1.5, 2.55, "on the map", color=INK)


@figure("p9-02-stairs-to-the-lowest", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Two photons lift two molecules, the first to S2 and the second to a high rung of S1. Small grey arrows go down the rungs from both. Both dots then sit on the lowest rung of S1. The words say that the heat goes out within about 10 ps. "
            "From there a blue arrow goes down after some nanoseconds.")
def stairs(c):
    """P9, Chapter 2, fig:jab-stairs."""
    page(c, FULL, 3.0)
    a, b, d = 0.6, 3.5, 5.5
    state(c, 1.3, 12.9, a, "S$_0$")
    state(c, 1.3, 12.9, b, "S$_1$", rungs=(0.3, 0.6, 0.9))
    for h in (1.2, 1.5, 1.8, 2.0):
        c.segment((4.1, b + h), (12.9, b + h), color=INK, width=0.6)
    state(c, 1.3, 3.5, d, "S$_2$", rungs=(0.3, 0.6))
    light(c, (2.0, a), (2.0, d), color=LIGHT)
    words(c, 2.2, 2.1, "photon 1", pos="right", color=LIGHT)
    ring(c, 2.0, d)
    heat(c, (3.5, d), (4.4, d), turns=2)
    y = d
    x = 4.7
    for h in (1.5, 1.2, 0.9, 0.6, 0.3, 0.0):
        c.arrow((x, y), (x + 0.12, b + h + 0.02), color=HEAT, width=1.2)
        y, x = b + h, x + 0.28
    dot(c, 6.6, b, r=0.17)
    light(c, (8.6, a), (8.6, b + 0.9), color="#0E7490")
    words(c, 8.4, 2.1, "photon 2", pos="left", color="#0E7490")
    ring(c, 8.6, b + 0.9)
    y, x = b + 0.9, 8.9
    for h in (0.6, 0.3, 0.0):
        c.arrow((x, y), (x + 0.12, b + h + 0.02), color=HEAT, width=1.2)
        y, x = b + h, x + 0.28
    dot(c, 9.95, b, r=0.17)
    light(c, (11.6, b), (11.6, a + 0.03))
    words(c, 11.4, 2.3, "the glow,", pos="left", color=GLOW)
    words(c, 11.4, 1.8, "nanoseconds", pos="left", color=GLOW)
    words(c, 8.2, 6.6, "heat goes out within about 10 ps", color=HEAT)
    words(c, 8.2, 7.1, "both end on the same rung")


@figure("p9-02-problem-map-without-numbers", size=(0.95 * FULL, 2.4), aspect="auto", kind="drawing",
        alt="A map with S1, S0 and T1. Three arrows leave S1. The blue one down to S0 is two units thick. The grey one down to S0 is one unit thick. The orange one to T1 is one unit thick. A bar at the side shows one unit.")
def unnamed(c):
    """P9, Chapter 2, fig:jab-problem-map. Widths 2, 1 and 1 with 0.45 cm for one unit."""
    page(c, 0.95 * FULL, 2.4)
    u, a, b, t = 0.45, 0.6, 4.9, 3.3
    state(c, 1.2, 8.3, a, "S$_0$")
    state(c, 1.2, 8.3, b, "S$_1$")
    state(c, 10.2, 12.2, t, "", color=SPIN)
    words(c, 11.2, t - 0.4, "T$_1$", color=SPIN)
    for x, w, hue, s in ((3.0, 2 * u, GLOW, "light"), (5.9, u, GREY, "heat")):
        c.polygon([(x - w / 2, b), (x + w / 2, b), (x + w / 2, a + 0.6), (x - w / 2, a + 0.6)], fill=tint(hue, 0.5), color=hue, width=0.8)
        c.polygon([(x - w / 2 - 0.2, a + 0.6), (x + w / 2 + 0.2, a + 0.6), (x, a + 0.05)], fill=tint(hue, 0.5), color=hue, width=0.8)
        words(c, x + w / 2 + 0.25, 2.9, s, pos="right", color=hue)
    c.polygon([(8.3, b - u / 2), (10.5, b - u / 2), (10.5, b + u / 2), (8.3, b + u / 2)], fill=tint(SPIN, 0.5), color=SPIN, width=0.8)
    c.polygon([(10.5, b - u / 2 - 0.2), (10.5, b + u / 2 + 0.2), (11.05, b)], fill=tint(SPIN, 0.5), color=SPIN, width=0.8)
    c.segment((11.2, b - 0.1), (11.2, t + 0.05), color=PALE, width=0.8)
    words(c, 9.4, b + 0.55, "spin", color=SPIN)
    c.segment((10.2, 1.1), (10.2 + u, 1.1), color=INK, width=2.4)
    words(c, 10.8, 1.1, "one unit", pos="right")
    words(c, 4.75, 5.55, "3.0 ns")


@figure("p9-02-three-views-after-the-flash", size=(FULL, 2.7), aspect="auto", kind="three-views",
        alt="Three fields. In the glass: many grey molecules and two with a star. In one molecule: a flat ring whose cloud has a new shape. On the map: a dot has gone from S0 up to a high rung of S1.")
def views(c):
    """P9, Chapter 2, fig:jab-three-views."""
    page(c, FULL, 2.7)
    for k, s in enumerate(("in the glass", "in one molecule", "on the map")):
        x = 0.1 + 4.45 * k
        card(c, x, 0.1, x + 4.3, 6.75)
        words(c, x + 2.15, 6.35, bold(s))
    c.path([(0.8, 5.6), (0.8, 1.2), (3.7, 1.2), (3.7, 5.6)], color=INK, width=1.6)
    c.polygon([(0.85, 1.25), (3.65, 1.25), (3.65, 5.0), (0.85, 5.0)], fill="#EAF3FB", color=None, layer=0)
    spots = ((1.25, 1.7), (2.05, 1.65), (2.85, 1.75), (3.3, 2.4), (1.5, 2.5), (2.35, 2.45), (1.2, 3.25), (2.0, 3.2), (2.8, 3.15), (3.3, 3.9), (1.5, 4.1), (2.35, 3.95), (1.15, 4.65), (2.9, 4.6))
    for n, (x, y) in enumerate(spots):
        ball(c, x, y, 0.2, excited=n in (5, 9))
    words(c, 2.25, 0.65, "two of many are excited")
    o = (6.7, 3.7)
    c.polygon([(o[0] + 1.55 * math.cos(math.radians(a)), o[1] + 0.95 * math.sin(math.radians(a))) for a in range(0, 360, 6)], fill=tint(LIGHT, 0.82), color=LIGHT, width=1.1)
    ringpts = [(o[0] + 0.72 * x, o[1] + 0.72 * y) for x, y in ((0, 1), (0.87, 0.5), (0.87, -0.5), (0, -1), (-0.87, -0.5), (-0.87, 0.5))]
    c.path([*ringpts, ringpts[0]], color=GREY, width=2.0)
    for p in ringpts:
        c.circle(p, 0.16, fill=tint(GREY, 0.5), color=INK, width=0.8)
    words(c, 6.7, 1.2, "new cloud,", color=LIGHT)
    words(c, 6.7, 0.7, "atoms as before")
    x = 9.7
    state(c, x + 0.5, x + 3.0, 1.5, rungs=(0.3, 0.6))
    state(c, x + 0.5, x + 3.0, 4.2, rungs=(0.3, 0.6, 0.9))
    words(c, x, 1.5, "S$_0$")
    words(c, x, 4.2, "S$_1$")
    light(c, (x + 1.6, 1.5), (x + 1.6, 4.93), color=LIGHT)
    ring(c, x + 1.6, 1.5)
    dot(c, x + 1.6, 5.1)
    words(c, x + 1.6, 0.7, "a dot has gone up")
