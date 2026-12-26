"""B2, Chapter 6: the four cups of the home lab with their graphs, the wrong place of the ATP, and three fermentations for a problem."""

from _b2_06 import (
    ALCOHOL,
    ELECTRON,
    FOAM,
    FULL,
    GAS,
    GONE,
    GREY,
    HEAT,
    INK,
    LACTATE,
    LIMIT,
    MINUTES,
    PHOSPHATE,
    RIGHT,
    SUGAR,
    WRONG,
    YEAST,
    Plot,
    atp,
    card,
    cross,
    cup,
    figure,
    hook,
    near,
    page,
    rect,
    tint,
    tray,
    words,
)


@figure("b2-06-lab-four-cups", size=(FULL, 2.7), kind="drawing",
        alt="Four open clear cups on one tray, without lids. Each has a paper label: lab, do not drink. Under them stands what is in them: water; sugar; starch; sugar and salt. All have yeast. A ruler stands beside the first cup.")
def four_cups(c):
    page(c, FULL, 2.7)
    c.path([(0.2, 2.05), (0.45, 1.7), (13.0, 1.7), (13.25, 2.05)], color=GREY, width=2.0)
    for k, (said, foam) in enumerate((("water", 0.0), ("sugar", 0.0), ("starch", 0.0), ("sugar and salt", 0.0))):
        x = 2.35 + 3.05 * k
        cup(c, x, 1.78, 2.2, 3.6, 1.45, foam)
        rect(c, x - 0.72, 3.72, x + 0.72, 4.72, "white", GREY, 0.8)
        words(c, x, 4.45, "LAB", HEAT, size="footnotesize")
        words(c, x, 4.02, "do not drink", HEAT, size="tiny")
        words(c, x, 1.2, f"cup {k + 1}")
        words(c, x, 0.7, said, SUGAR if k else INK)
    words(c, 6.9, 0.2, "the same warm water and 5 g of yeast in each cup", GREY, size="footnotesize")
    rect(c, 0.62, 1.78, 0.98, 5.6, "#FEF3C7", YEAST, 0.8)
    for k in range(19):
        c.segment((0.62, 1.88 + 0.2 * k), (0.74 if k % 5 else 0.84, 1.88 + 0.2 * k), color=YEAST, width=0.6)
    words(c, 7.0, 6.2, "all cups stay open, all the time", RIGHT)


@figure("b2-06-lab-foam-curves", size=(FULL, 2.7), kind="graph",
        alt="Left: an empty graph with the height of the foam in centimetres against the time from 0 to 60 minutes. Right: an empty bar for the loss of mass with a line at 5.1 grams, the most that 10 grams of sugar can give.")
def empty(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.2, 1.25, 8.3, 5.8), (0, 60), (0, 8))
    p.axes(range(0, 61, 10), (0, 2, 4, 6, 8), "time, min", "foam, cm", grid=True)
    for x in range(10, 61, 10):
        p.upright(x, color=tint(GREY, 0.7), width=0.4, dash="solid")
    q = Plot(c, (10.2, 1.25, 12.9, 5.8), (0, 2), (0, 6))
    q.axes((), (0, 1, 2, 3, 4, 5, 6), "your gas", r"$\mathrm{CO_2}$, g", grid=True)
    q.level(LIMIT, color=HEAT, width=1.6)
    q.text(1.0, LIMIT + 0.38, "at most 5.1 g", HEAT)
    rect(c, q.u(0.6), q.v(0), q.u(1.4), q.v(2.6), "white", GREY, 1.0, dash="dashed")
    words(c, q.u(1.0), q.v(1.3), "?", GREY)


@figure("b2-06-data-mass-lost", size=(FULL, 2.7), kind="graph",
        alt="Two graphs against the time in minutes. Left, the foam: 0, 1.0, 3.2, 5.0, 5.6, 5.4 and 5.0 centimetres. Right, the gas that has gone: it rises all the time to 1.0 gram at 40 minutes and 1.8 grams at 60. "
            "A dashed line stands at 5.1 grams.")
def lost(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.1, 1.25, 6.2, 5.8), (0, 60), (0, 6))
    p.axes(range(0, 61, 20), (0, 2, 4, 6), "time, min", "foam, cm", grid=True)
    p.points(MINUTES, FOAM, YEAST, 1.8)
    p.dots(MINUTES, FOAM, 2.4, YEAST)
    q = Plot(c, (8.0, 1.25, 13.1, 5.8), (0, 60), (0, 6))
    q.axes(range(0, 61, 20), (0, 2, 4, 6), "time, min", "gas gone, g", grid=True)
    q.points(MINUTES, GONE, GAS, 1.8)
    q.dots(MINUTES, GONE, 2.4, GAS)
    q.level(LIMIT, color=HEAT, width=1.6)
    q.text(2, LIMIT + 0.4, "limit of the books, 5.1 g", HEAT, "right")
    for k, t in ((4, "1.0"), (6, "1.8")):
        near(GONE[k], float(t), 1)
        q.text(MINUTES[k] - 1, GONE[k] + 0.5, t, GAS)
    words(c, 13.3, 6.45, "invented for this page", GREY, "left")


@figure("b2-06-error-fermentation-makes-atp", size=(FULL, 2.7), kind="drawing",
        alt="Two columns with glucose, pyruvate and lactate. Left, with a red cross: two ATP stand beside the last step. Right, with a hook: two ATP stand beside glycolysis, and beside the last step stand two trays that are emptied.")
def wrong_place(c):
    page(c, FULL, 2.7)
    for x0, good in ((0.1, False), (6.9, True)):
        ink = RIGHT if good else WRONG
        card(c, x0, 0.15, x0 + 6.4, 6.65, ink, tint(ink, 0.97))
        (hook if good else cross)(c, x0 + 0.5, 6.2, 0.2)
        x = x0 + 2.2
        for y, said, col in ((5.7, "glucose", SUGAR), (3.35, "2 pyruvate", INK), (1.0, "2 lactate", LACTATE)):
            c.rounded_rect(x - 1.15, y - 0.36, x + 1.15, y + 0.36, 0.12, fill="white", color=col, width=1.1)
            words(c, x, y, said, col)
        for y in (5.7, 3.35):
            c.arrow((x, y - 0.42), (x, y - 1.93), color=INK, width=1.6)
        y = 4.55 if good else 2.2
        for s in (0, 0.75):
            atp(c, x + 1.0 + s, y, 0.3, "")
        words(c, x + 2.25, y, "2 ATP", PHOSPHATE, "right")
        if good:
            for s in (0, 0.75):
                tray(c, x + 1.0 + s, 2.2, False, r=0.28, words="")
            words(c, x + 2.25, 2.42, "2 trays", ELECTRON, "right")
            words(c, x + 2.25, 1.98, "emptied", ELECTRON, "right")


@figure("b2-06-problem-other-fermentations", size=(FULL, 2.4), kind="drawing",
        alt="Three rows, each from 10 millimoles of glucose. First: 20 lactate. Second: 10 lactate, 10 ethanol and 10 carbon dioxide. Third: 14 ethanol, 6 acetate, 20 carbon dioxide and an empty box with a question mark.")
def three(c):
    page(c, FULL, 2.4)
    rows = (((20, "lactate", LACTATE),), ((10, "lactate", LACTATE), (10, "ethanol", ALCOHOL), (10, r"$\mathrm{CO_2}$", GAS)),
            ((14, "ethanol", ALCOHOL), (6, "acetate", YEAST), (20, r"$\mathrm{CO_2}$", GAS), (None, "?", WRONG)))
    for k, row in enumerate(rows):
        y = 5.05 - 1.95 * k
        words(c, 0.2, y, f"{k + 1}")
        c.rounded_rect(0.6, y - 0.4, 3.0, y + 0.4, 0.12, fill=tint(SUGAR, 0.85), color=SUGAR, width=1.1)
        words(c, 1.8, y, "10 glucose", SUGAR)
        c.arrow((3.1, y), (3.95, y), color=INK, width=1.5)
        for i, (n, said, ink) in enumerate(row):
            x = 5.15 + 2.35 * i
            c.rounded_rect(x - 1.1, y - 0.4, x + 1.1, y + 0.4, 0.12, fill="white" if n is None else tint(ink, 0.88), color=ink, width=1.1)
            words(c, x, y, "?" if n is None else f"{n} {said}", ink)
