"""E3, Chapter 14: people who are watched. Four kinds of studies, the cohort, the invented town with coffee, the arrows of a confounder,
the three pairs of the check, and the umbrellas in the rain."""

from _e3_14 import (
    AMBER,
    CALM,
    FULL,
    GREY,
    ILL,
    INK,
    MORE,
    SMOKE,
    SUGAR,
    W,
    WATER,
    arrow,
    bold,
    card,
    cross,
    cup,
    figure,
    graph,
    lines,
    math,
    page,
    panel,
    person,
    tint,
    words,
)

TOWN = {"with": ((500, 0.10), (500, 0.01)), "without": ((100, 0.10), (900, 0.01))}      # (people, share ill): smokers, others
ILLS = {k: tuple(n * p for n, p in v) for k, v in TOWN.items()}
assert [round(sum(v)) for v in ILLS.values()] == [55, 19]


@figure("e3-14-four-kinds-of-studies", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="Four columns from left to right: cells in a dish, a mouse, people who are watched, people who draw a lot. Under each stands what it "
            "can show and what stays open. Cells: what happens inside; the meal and the body stay open. Animals: what one change does; "
            "whether it holds for people. Watched: what goes together, for many years; what is the cause. Lot: the cause; the long run.")
def four(c):
    page(c, FULL, 3.0)
    step = W / 4
    for k, (t, shows, opens) in enumerate((("cells", ("what happens", "inside a cell"), ("a real meal,", "a whole body")),
                                           ("animals", ("what one change", "does in a body"), ("whether it holds", "for people")),
                                           ("people, watched", ("what goes together,", "for many years"), ("what the", "cause is")),
                                           ("people, by lot", ("what the", "cause is"), ("the slow things,", "after many years")))):
        x = (k + 0.5) * step
        panel(c, k * step + 0.08, 0.75, (k + 1) * step - 0.08, 7.0, CALM if k == 3 else GREY, 0.95)
        words(c, x, 6.6, bold(t))
        y = 5.35
        if k == 0:
            c.path([(x + 1.0 * math.cos(a), y + 0.45 * math.sin(a)) for a in [math.pi * j / 24 for j in range(49)]], color=INK, width=1.3)
            for a, b in ((-0.5, 0.08), (-0.1, -0.17), (0.2, 0.14), (0.55, -0.08), (-0.2, 0.25)):
                c.circle((x + a, y + b), 0.12, fill=tint(AMBER, 0.5), color=AMBER, width=0.9)
        elif k == 1:
            c.polygon([(x + 0.8 * math.cos(a) * (1.0 if math.cos(a) > 0 else 0.85), y + (0.5 if math.sin(a) > 0 else 0.22) * math.sin(a)) for a in [math.pi * j / 24 for j in range(48)]],
                      fill="#D6D3D1", color=INK, width=1.2)
            c.circle((x + 0.42, y + 0.45), 0.17, fill="#E7D3CF", color=INK, width=1.0)
            c.circle((x + 0.56, y + 0.14), 0.045, fill=INK, color=INK, width=0.5)
            c.path([(x - 0.67, y), (x - 0.95, y + 0.1), (x - 1.15, y - 0.05), (x - 1.35, y + 0.12)], color=INK, width=1.6)
        elif k == 2:
            for a in (-0.75, 0, 0.75):
                person(c, x + a, y + 0.3, 0.22, "white", INK, 1.2)
        else:
            for a, col in ((-1.05, CALM), (-0.5, CALM), (0.5, AMBER), (1.05, AMBER)):
                person(c, x + a, y + 0.3, 0.19, tint(col, 0.5), col, 1.2)
            c.segment((x, y - 0.4), (x, y + 0.6), color=GREY, width=0.9, dash="dashed")
        words(c, x, 4.2, "it can show", color=CALM)
        lines(c, x, 3.5, shows)
        c.segment((x - 1.2, 2.8), (x + 1.2, 2.8), color=GREY, width=0.6)
        words(c, x, 2.4, "open", color=MORE)
        lines(c, x, 1.7, opens)
    arrow(c, (3.4, 0.3), (10.0, 0.3), GREY, 1.6)
    words(c, 3.2, 0.3, "less work", pos="left", color=GREY)
    words(c, 10.2, 0.3, "more work", pos="right", color=GREY)


@figure("e3-14-cohort", size=(FULL, 2.6), aspect="auto", kind="story",
        alt="A line of time with three stations. First, ask: a sheet with questions and a group of ten people, half of them marked as eaters of a "
            "food. Then wait: the years pass. Last, count: the same ten people in two groups; two of five are dark, that is ill, in the "
            "group with the food, and one of five in the other.")
def cohort(c):
    page(c, FULL, 2.6)
    c.segment((0.5, 1.5), (12.9, 1.5), color=INK, width=1.4, arrow="->")
    for x, t, s in ((2.2, "ask", "today"), (6.7, "wait", "some years"), (11.2, "count", "at the named time")):
        c.circle((x, 1.5), 0.13, fill=INK, color=INK, width=1.0)
        words(c, x, 6.15, bold(t))
        words(c, x, 0.85, s, color=GREY)
    c.polygon([(0.55, 2.3), (1.95, 2.3), (1.95, 5.3), (0.55, 5.3)], fill="white", color=INK, width=1.1)
    for k in range(5):
        y = 4.95 - 0.52 * k
        c.polygon([(0.72, y - 0.12), (0.96, y - 0.12), (0.96, y + 0.12), (0.72, y + 0.12)], fill=INK if k in (1, 3) else "white", color=INK, width=0.8)
        c.segment((1.12, y), (1.8, y), color="#C4C8CE", width=2.2)
    for k in range(10):
        person(c, 2.45 + 0.52 * (k % 3) + (0.52 if k == 9 else 0), 5.1 - 0.85 * (k // 3), 0.17, tint(SUGAR, 0.45) if k in (0, 2, 4, 7, 9) else "white", INK, 1.0)
    for k in range(5):
        x = 5.15 + 0.78 * k
        c.polygon([(x - 0.3, 3.3), (x + 0.3, 3.3), (x + 0.3, 4.1), (x - 0.3, 4.1)], fill="white", color=GREY, width=1.0)
        c.segment((x - 0.3, 3.88), (x + 0.3, 3.88), color=GREY, width=2.2)
        words(c, x, 3.57, str(k + 1), color=GREY)
    for x, t, ill, fill in ((10.1, "with", (1, 3), tint(SUGAR, 0.45)), (12.1, "without", (2,), "white")):
        for k in range(5):
            person(c, x - 0.3 + 0.6 * (k % 2), 5.1 - 0.85 * (k // 2), 0.17, ILL if k in ill else fill, INK, 1.0)
        words(c, x, 2.35, t)


@figure("e3-14-coffee-and-smoke", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="Two bar charts of the invented town. Left, all together: 55 of 1000 coffee drinkers are ill and 19 of 1000 others. Right, in two "
            "groups. Smokers: 50 of 500 with coffee and 10 of 100 without, both 10 percent. Others: 5 of 500 with coffee and 9 of 900 "
            "without, both 1 percent.")
def coffee(c):
    page(c, FULL, 2.9)
    COF, NO = "#7C4A21", "#D6C3AE"
    f = graph(c, (0, 2), (0, 8), (1.0, 1.75, 4.6, 6.15), [], [0, 2, 4, 6, 8], "", "percent ill", None, None, grid=True)
    g = graph(c, (0, 4), (0, 12), (6.4, 1.75, 13.0, 6.15), [], [0, 3, 6, 9, 12], "", "percent ill", None, None, grid=True)

    def bar(q, x, share, wide, col, t):
        a, b = q.P((x - wide, 0)), q.P((x + wide, share))
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=col, color=INK, width=1.0)
        words(c, (a[0] + b[0]) / 2, b[1] + 0.28, t)

    for x, k, col in ((0.55, "with", COF), (1.45, "without", NO)):
        s = sum(ILLS[k])
        bar(f, x, s / 10, 0.3, col, f"{s:.0f} of 1000")
        for j, x0 in ((0, 0.1), (1, 2.1)):
            n, p = TOWN[k][j]
            bar(g, x0 + (0.45 if k == "with" else 1.35), 100 * p, 0.3, col, f"{n * p:.0f} of {n}")
    words(c, 2.8, 1.3, bold("all together"))
    words(c, g.P((1.0, 0))[0], 1.3, bold("smokers"))
    words(c, g.P((3.0, 0))[0], 1.3, bold("others"))
    c.segment(g.P((2.0, 0)), g.P((2.0, 12)), color=GREY, width=0.9, dash="dashed")
    words(c, 10.4, 6.6, "the same people in two groups", color=CALM)
    words(c, 3.85, 6.6, "2.9 times as many", color=MORE, pos="center")
    for x, col, t in ((3.9, COF, "with coffee"), (7.4, NO, "without coffee")):
        c.polygon([(x, 0.35), (x + 0.45, 0.35), (x + 0.45, 0.75), (x, 0.75)], fill=col, color=INK, width=0.9)
        words(c, x + 0.6, 0.55, t, pos="right")


def cigarette(c, x, y):
    c.polygon([(x - 0.6, y - 0.1), (x + 0.45, y - 0.1), (x + 0.45, y + 0.1), (x - 0.6, y + 0.1)], fill="white", color=INK, width=1.1)
    c.polygon([(x - 0.6, y - 0.1), (x - 0.25, y - 0.1), (x - 0.25, y + 0.1), (x - 0.6, y + 0.1)], fill="#D9A066", color=INK, width=1.1)
    c.circle((x + 0.5, y), 0.1, fill="#DC2626", color=None)
    c.path([(x + 0.6 + 0.09 * math.sin(6 * t), y + 0.15 + 0.6 * t) for t in [j / 16 for j in range(17)]], color=GREY, width=1.3)


@figure("e3-14-arrows-of-a-confounder", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Three cards. Above, smoking. Below left, coffee, and below right, the illness. From smoking a line goes to coffee, goes together "
            "with, and an arrow goes to the illness, causes. Between coffee and the illness stands a dashed arrow with a red cross.")
def arrows(c):
    page(c, FULL, 2.4)
    for x, y, t in ((6.7, 4.95, "smoking"), (2.3, 1.45, "coffee"), (11.1, 1.45, "the illness")):
        card(c, x - 1.45, y - 0.85, x + 1.45, y + 0.85, SMOKE if y > 3 else GREY, "white", 1.4)
        words(c, x, y - 0.5, bold(t))
    cigarette(c, 6.7, 5.2)
    cup(c, 2.3, 1.4, 0.8, 0.6)
    person(c, 11.1, 1.95, 0.2, ILL, ILL, 1.0)
    arrow(c, (5.1, 4.5), (3.1, 2.45), SMOKE, 2.0)
    arrow(c, (3.1, 2.45), (5.1, 4.5), SMOKE, 2.0)
    arrow(c, (8.3, 4.5), (10.3, 2.45), SMOKE, 2.4)
    words(c, 3.75, 3.85, "goes together with", pos="left")
    words(c, 9.65, 3.85, "causes", pos="right")
    c.segment((4.0, 1.45), (9.4, 1.45), color=MORE, width=1.8, dash="dashed", arrow="->")
    cross(c, 6.7, 1.45, 0.3, MORE, 2.6)
    words(c, 6.7, 0.7, "this arrow does not exist in the town", color=MORE)


@figure("e3-14-check-find-the-third", size=(FULL, 2.3), aspect="auto", kind="drawing",
        alt="Three pairs of cards, each joined with a dashed line and with an empty card with a question mark above. Pair 1: more ice cream sold, more "
            "people drown. Pair 2: longer shoes, better reading, among the children of a school. Pair 3: vitamin pills, longer life.")
def third(c):
    page(c, FULL, 2.3)
    step = W / 3
    for k, (a, b) in enumerate(((("more ice", "cream sold"), ("more people", "drown")), (("longer", "shoes"), ("better at", "reading")), (("takes", "vitamin pills"), ("a longer", "life")))):
        x = (k + 0.5) * step
        words(c, k * step + 0.4, 5.4, bold(str(k + 1)))
        card(c, x - 0.6, 3.9, x + 0.6, 5.1, MORE, tint(MORE, 0.93), 1.4)
        c.text((x, 4.5), bold("?"), pos="center", gap=0, color=MORE, size="Large")
        for s, t in ((-1, a), (1, b)):
            card(c, x + 1.1 * s - 0.98, 0.7, x + 1.1 * s + 0.98, 2.1, GREY, "white", 1.2)
            lines(c, x + 1.1 * s, 1.4, t)
            c.segment((x + 0.35 * s, 3.8), (x + 1.05 * s, 2.25), color=GREY, width=1.3, dash="dashed")
        words(c, x, 0.3, ("over the weeks of a year", "among the children of a school", "among grown people")[k], color=GREY)


def umbrella(c, x, y, r=0.6, col="#7C3AED"):
    c.polygon([(x + r * math.cos(t), y + r * math.sin(t)) for t in [math.pi * j / 20 for j in range(21)]], fill=tint(col, 0.45), color=col, width=1.4)
    c.path([(x, y), (x, y - 0.75), (x + 0.1, y - 0.88), (x + 0.22, y - 0.75)], color=INK, width=1.6)


def street(c, x, y):
    c.polygon([(x - 0.95, y - 0.35), (x + 0.95, y - 0.35), (x + 0.6, y + 0.45), (x - 0.6, y + 0.45)], fill="#9CA3AF", color=INK, width=1.1)
    for a, b, q in ((-0.3, -0.1, 0.3), (0.35, 0.15, 0.22)):
        c.polygon([(x + a + q * math.cos(t), y + b + 0.35 * q * math.sin(t)) for t in [2 * math.pi * j / 20 for j in range(20)]], fill=tint(WATER, 0.45), color=WATER, width=1.0)


@figure("e3-14-error-with-is-because", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Left, a wrong picture: an arrow goes from an umbrella to a wet street, and a red cross lies over the arrow. Right, a better picture: a "
            "cloud with rain stands above, and one arrow goes from it to the umbrella and one to the wet street.")
def because(c):
    page(c, FULL, 2.6)
    panel(c, 0.1, 0.15, 6.55, 6.0, MORE, 0.96)
    panel(c, 6.9, 0.15, 13.35, 6.0, CALM, 0.96)
    words(c, 3.3, 6.3, "wrong", color=MORE)
    words(c, 10.1, 6.3, "better", color=CALM)
    umbrella(c, 1.5, 2.6)
    street(c, 5.1, 2.35)
    arrow(c, (2.5, 2.4), (3.95, 2.4), INK, 2.2)
    cross(c, 3.15, 2.4, 0.32, MORE, 2.8)
    umbrella(c, 8.3, 2.0)
    street(c, 11.9, 1.85)
    for a, b, q in ((-0.55, 0, 0.35), (0, 0.18, 0.48), (0.55, 0, 0.35)):
        c.circle((10.1 + a, 4.9 + b), q, fill="#CBD5E1", color=None)
    for a in (-0.6, -0.2, 0.2, 0.6):
        c.segment((10.1 + a, 4.45), (10.0 + a, 3.95), color=WATER, width=1.8)
    arrow(c, (9.35, 3.85), (8.6, 2.85), INK, 2.2)
    arrow(c, (10.85, 3.85), (11.6, 2.55), INK, 2.2)
    for x, y, t in ((1.5, 0.95, "umbrellas"), (5.1, 0.95, "a wet street"), (8.3, 0.6, "umbrellas"), (11.9, 0.95, "a wet street")):
        words(c, x, y, t)
    words(c, 11.35, 4.95, "rain", pos="right")
