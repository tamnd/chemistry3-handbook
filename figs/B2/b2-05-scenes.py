"""B2, Chapter 5: the scenes. A cell without a power house, the cut in three views, the phosphate that keeps the sugar in, the jobs, the map."""

from _b2_05 import CARBON, FINE, FULL, GIBBS, GREY, INK, NARROW, PHOSPHATE, WRONG, atp, card, cross, figure, math, np, page, pee, tint, tray, words
from _b2_map import Map
from _b2_numbers import STEPS, step

RED, WALL = "#B91C1C", "#B45309"


def six(c, x, y, n=6, r=0.13, gap=0.3):
    """A chain of n carbon atoms with its middle at (x, y)."""
    a = x - (n - 1) * gap / 2
    c.segment((a, y), (a + (n - 1) * gap, y), color=CARBON, width=1.2)
    for k in range(n):
        c.circle((a + k * gap, y), r, fill=CARBON, color=CARBON, width=0.6)


def hexagon(c, x, y, r=0.27, colour=CARBON):
    """A glucose molecule."""
    c.polygon([(x + r * math.cos(math.radians(60 * k)), y + r * math.sin(math.radians(60 * k))) for k in range(6)], fill=tint(colour, 0.8), color=colour, width=1.1)


@figure("b2-05-opening-cell-without-power-house", size=(FULL, 2.9), kind="drawing",
        alt="A flat red cell. At the left glucose, a chain of six carbon atoms, comes in by a door. Inside it is cut into two chains of three, pyruvate, which leave by a door at the "
            "right. Above the way two ATP go in and four ATP come out. Oxygen molecules sit in a field of their own at the bottom, and no arrow touches them.")
def opening(c):
    page(c, FULL, 2.9)
    round_edge = []
    for x, y, start in ((9.05, 5.45, 0), (4.4, 5.45, 90), (4.4, 1.85, 180), (9.05, 1.85, 270)):
        for k in range(16):
            a = math.radians(start + 6 * k)
            round_edge.append((x + 1.5 * math.cos(a), y + 1.5 * math.sin(a)))
    c.polygon(round_edge, fill=tint(RED, 0.92), color=RED, width=1.8)
    for x in (2.9, 10.55):
        c.rounded_rect(x - 0.2, 2.95, x + 0.2, 4.05, 0.1, fill="white", color=WALL, width=1.6)
    words(c, 6.72, 6.5, "a red blood cell", RED)
    six(c, 1.2, 3.5)
    words(c, 1.2, 2.95, "glucose")
    c.arrow((2.15, 3.5), (3.75, 3.5), color=INK, width=1.6)
    six(c, 4.7, 3.5)
    c.arrow((5.65, 3.5), (7.85, 3.5), color=INK, width=1.6)
    for y in (3.75, 3.25):
        six(c, 8.45, y, 3)
        six(c, 12.2, y, 3)
    c.arrow((9.1, 3.5), (11.55, 3.5), color=INK, width=1.6)
    words(c, 12.2, 2.7, "2 pyruvate")
    for x in (4.35, 5.05):
        atp(c, x, 5.35, 0.3, "")
    words(c, 4.7, 4.75, "2 ATP paid", PHOSPHATE)
    c.arrow((5.7, 5.05), (6.1, 3.75), color=PHOSPHATE, width=1.4)
    for k in range(4):
        atp(c, 7.55 + 0.7 * k, 5.35, 0.3, "")
    words(c, 8.6, 4.75, "4 ATP made", PHOSPHATE)
    c.arrow((7.05, 3.75), (7.35, 4.85), color=PHOSPHATE, width=1.4)
    card(c, 4.7, 0.85, 8.75, 2.2, GREY, "white")
    for x in (5.3, 6.72, 8.15):
        for d in (-0.13, 0.13):
            c.circle((x + d, 1.78), 0.17, fill=tint(RED, 0.6), color=RED, width=0.9)
    words(c, 6.72, 1.2, "oxygen: only carried", GREY)


@figure("b2-05-three-views-cut-sugar", size=(FULL, 2.55), kind="three-views",
        alt="Three fields. Left: round red cells with a pale middle in a drop. Middle: a chain of six carbon atoms, and under it two chains of three. "
            "Right: a stairway of the Gibbs energy that goes down with three deep steps.")
def three_views(c):
    page(c, FULL, 2.55)
    edge = [(0.1, 4.35), (4.6, 8.85), (9.1, 13.36)]
    for (a, b), t in zip(edge, ("what you see", "what the molecules do", "what you write"), strict=True):
        card(c, a, 0.1, b, 5.65, "muted")
        words(c, (a + b) / 2, 6.05, t)
    c.circle((2.22, 2.85), 1.95, fill=tint("#FACC15", 0.88), color=GREY, width=1.0)
    for x, y in ((1.35, 3.7), (2.45, 4.15), (3.35, 3.35), (2.1, 3.0), (1.0, 2.55), (3.0, 2.35), (1.75, 1.9), (2.65, 1.45)):
        c.circle((x, y), 0.38, fill=tint(RED, 0.45), color=RED, width=0.9)
        c.circle((x, y), 0.17, fill=tint(RED, 0.75), color=None)
    six(c, 6.72, 4.5, 6, 0.17, 0.42)
    c.arrow((6.72, 4.1), (6.72, 2.95), color=INK, width=1.4)
    words(c, 6.92, 3.52, "ten steps", GREY, "right", size=FINE)
    for x in (5.72, 7.72):
        six(c, x, 2.4, 3, 0.17, 0.42)
    words(c, 6.72, 1.3, "one six, two threes")
    h = [0.0, *np.cumsum([step(n) * STEPS[n - 1][3] for n in range(1, 11)])]
    x0, w, top, k = 9.75, 3.3 / 11, 4.9, 3.6 / 98
    pts = [p for n, g in enumerate(h) for p in ((x0 + n * w, top + k * float(g)), (x0 + (n + 1) * w, top + k * float(g)))]
    c.path(pts, color=GIBBS, width=2.2)
    c.arrow((9.45, 0.85), (9.45, 5.3), color=INK, width=0.9)
    words(c, 9.62, 5.33, "Gibbs energy", INK, "right", size=FINE)
    words(c, 11.3, 0.62, "step after step", GREY, size=FINE)


@figure("b2-05-phosphate-keeps-it-in", size=(FULL, 2.3), kind="particles",
        alt="Two cells side by side, each with a door in its wall. Left: glucose, drawn as hexagons, goes through the door in both directions. Right: inside the cell each "
            "hexagon has a purple phosphate disc with two minus signs, and an arrow to the door is crossed out.")
def keeps_in(c):
    page(c, FULL, 2.3)
    for x0, name in ((0.2, "glucose"), (6.95, "glucose 6-phosphate")):
        c.rounded_rect(x0, 0.75, x0 + 6.2, 5.65, 0.2, fill=tint("#0EA5E9", 0.93), color=None)
        c.segment((x0 + 2.35, 0.75), (x0 + 2.35, 2.6), color=WALL, width=3.2)
        c.segment((x0 + 2.35, 3.8), (x0 + 2.35, 5.65), color=WALL, width=3.2)
        words(c, x0 + 1.15, 5.25, "outside", GREY, size=FINE)
        words(c, x0 + 4.3, 5.25, "inside the cell", GREY, size=FINE)
        words(c, x0 + 3.1, 0.35, name)
        for x, y in ((0.55, 4.3), (1.3, 3.45), (0.6, 2.55), (1.45, 1.6)):
            hexagon(c, x0 + x, y)
    for x, y in ((3.4, 4.2), (4.6, 4.5), (5.4, 3.3), (4.2, 2.5), (5.1, 1.5)):
        hexagon(c, 0.2 + x, y)
    c.arrow((1.9, 3.4), (3.35, 3.4), color=GIBBS, width=1.8)
    c.arrow((3.35, 3.0), (1.9, 3.0), color=GIBBS, width=1.8)
    for x, y in ((4.0, 4.35), (5.2, 4.3), (5.0, 3.15), (3.75, 1.75), (5.1, 1.7)):
        hexagon(c, 6.95 + x, y)
        c.segment((6.95 + x + 0.27, y), (6.95 + x + 0.4, y), color=INK, width=1.0)
        pee(c, 6.95 + x + 0.57, y)
        words(c, 6.95 + x + 0.62, y + 0.33, "$2-$", WRONG, size=FINE)
    c.arrow((10.95, 3.2), (9.65, 3.2), color=GREY, width=1.6)
    cross(c, 10.25, 3.2, 0.2)


@figure("b2-05-check-what-for", size=(NARROW, 2.4), kind="drawing",
        alt="Left five jobs. A: the sugar cannot leave. B: a cut gives two equal lengths. C: from here on one kind only. D: a free phosphate gets a good seat. "
            "E: the phosphate sits on a locked molecule. Right five steps in the order 9, 5, 1, 6, 2.")
def what_for(c):
    page(c, NARROW, 2.4)
    jobs = ("the sugar cannot leave", "a cut gives two equal lengths", "from here on one kind only", "a free phosphate gets a good seat", "the phosphate sits on a locked molecule")
    for k, (job, n) in enumerate(zip(jobs, (9, 5, 1, 6, 2), strict=True)):
        y = 5.45 - 1.17 * k
        card(c, 0.3, y - 0.42, 8.3, y + 0.42, GIBBS, tint(GIBBS, 0.94))
        words(c, 0.6, y, rf"\textbf{{{'ABCDE'[k]}}}", GIBBS, "right")
        words(c, 1.2, y, job, INK, "right")
        card(c, 10.2, y - 0.42, 12.3, y + 0.42, GREY, "white")
        words(c, 11.25, y, f"step {n}")


@figure("b2-05-map-glycolysis", size=(FULL, 3.5), kind="map",
        alt="The map of the volume. The street from glucose 6-phosphate over two trioses to pyruvate is wide and black, with a loaded round tray beside its second part. "
            "The streets of food into the cell are dark, all others pale. The mark of the reader stands at pyruvate.")
def on_the_map(c):
    page(c, FULL, 3.5)
    m = Map(c, lit=("glycolysis",), seen=(1,), here="pyruvate")
    x, y = m.spot("glycolysis", 1, 0.5, 0.45)
    for d in (-0.15, 0.15):
        tray(c, x - 0.05 + d, y + 0.05, True, False, 0.13, "")
