"""E3, Chapter 13, Sections 5 and 6 and the summary: the four words, the ways into a food, arsenic in rice, two kinds of plants."""

from _e3_13 import (
    ACID,
    COLD,
    COMPUTED,
    FULL,
    GREY,
    GUARD,
    HEAT,
    INK,
    LEAF,
    SMALL,
    SUGAR,
    WATER,
    YELLOW,
    cob,
    dashed,
    dot,
    figure,
    graph,
    honeys,
    lines,
    math,
    mould,
    np,
    page,
    panel,
    tint,
    way,
    words,
)


@figure("e3-13-four-words", size=(FULL, 2.9), aspect="auto", kind="story",
        alt="A table with two questions. Across: was it put there on purpose? Yes, into the food; yes, but earlier and in another place; no. "
            "Down: does the buyer get what he was told? In the row yes stand additive, residue and contaminant. In the row no stands one "
            "long field over all three columns, fraud: somebody adds, swaps or hides something for money.")
def four_words(c):
    page(c, FULL, 2.9)
    words(c, 7.95, 6.95, r"\textbf{Was it put there on purpose?}")
    lines(c, 1.35, 3.0, [r"\textbf{Does the}", r"\textbf{buyer get}", r"\textbf{what he}", r"\textbf{was told?}"])
    xs = ((3.5, 6.4), (6.6, 9.8), (10.0, 13.2))
    for (a, b), t in zip(xs, (["yes, into", "the food"], ["yes, but earlier and", "in another place"], ["no"]), strict=True):
        lines(c, (a + b) / 2, 6.0, t)
    for (a, b), name, more, color in zip(xs, ("additive", "residue", "contaminant"), (["has a job", "in the food"], ["had a job on the field", "or in the stable"], ["grown, made or", "picked up"]), (GUARD, COLD, SUGAR), strict=True):
        panel(c, a, 3.1, b, 5.35, color, 0.86, 1.3)
        words(c, (a + b) / 2, 4.85, rf"\textbf{{{name}}}", color=color)
        lines(c, (a + b) / 2, 3.9, more)
    panel(c, 3.5, 0.5, 13.2, 2.6, HEAT, 0.9, 1.3)
    words(c, 8.35, 2.1, r"\textbf{fraud}", color=HEAT)
    lines(c, 8.35, 1.2, ["somebody adds, swaps or hides something for money,", "and the buyer is told another story"])
    words(c, 3.2, 4.2, "yes", pos="left")
    words(c, 3.2, 1.55, "no", pos="left")


@figure("e3-13-ways-into-food", size=(FULL, 3.0), aspect="auto", kind="story",
        alt="Four panels. Soil and water: a rice plant in a flooded field with arrows into its roots; choose the field and the kind of rice. A mould on a "
            "cob of maize; keep the grain dry and sort it. Heat: a pan with brown slices and rising waves; golden, not dark. The pack: "
            "a cup with small dots that move from its wall into the food; test the pack.")
def ways(c):
    page(c, FULL, 3.0)
    for k, (name, against, color) in enumerate((("soil and water", ["choose the field", "and the kind of rice"], COLD), ("a mould", ["dry the grain fast,", "and sort it"], LEAF),
                                               ("the heat", ["golden and", "not dark brown"], HEAT), ("the pack", ["test what the pack", "gives off"], ACID))):
        a = 0.2 + 3.32 * k
        x = a + 1.55
        panel(c, a, 1.9, a + 3.1, 6.6, color, 0.95, 1.0)
        words(c, x, 7.05, rf"\textbf{{{name}}}", color=color)
        lines(c, x, 1.0, against)
        if k == 0:
            c.polygon([(a + 0.1, 2.0), (a + 3.0, 2.0), (a + 3.0, 3.3), (a + 0.1, 3.3)], fill="#D6B48C", color=None)
            c.polygon([(a + 0.1, 3.3), (a + 3.0, 3.3), (a + 3.0, 3.85), (a + 0.1, 3.85)], fill=tint(WATER, 0.7), color=None)
            for s in (-0.28, 0.0, 0.28):
                c.path([(x, 3.3), (x + s, 4.7), (x + 2.3 * s, 5.8)], color=LEAF, width=2.0)
                for d in range(4):
                    c.circle((x + 2.3 * s - 0.05 * s * d + (0.07 if d % 2 else -0.07), 5.9 - 0.15 * d), 0.055, fill="#FDE68A", color=YELLOW, width=0.6)
                c.path([(x, 3.3), (x + s, 2.9), (x + 1.9 * s, 2.35)], color="#78350F", width=1.4)
            for s in (-1, 1):
                way(c, (x + s * 1.25, 2.55), (x + s * 0.65, 2.65), color=HEAT, width=1.6)
            words(c, a + 0.45, 2.98, "As", color=HEAT, size=SMALL)
        elif k == 1:
            cob(c, x, 2.5, 3.4, 0.6)
            for dx, dy in ((0.1, 4.6), (-0.15, 4.1), (0.25, 4.0)):
                mould(c, x + dx, dy, 0.75, INK)
        elif k == 2:
            c.path([(x - 1.0, 3.3), (x - 0.9, 2.8), (x + 0.7, 2.8), (x + 0.8, 3.3)], color=INK, width=2.2)
            c.segment((x + 0.8, 3.25), (x + 1.4, 3.45), color=INK, width=2.6)
            for dx, shade in ((-0.65, "#D97706"), (-0.12, "#92400E"), (0.4, "#D97706")):
                c.polygon([(x + dx - 0.2, 2.9), (x + dx + 0.2, 2.9), (x + dx + 0.24, 3.2), (x + dx - 0.24, 3.2)], fill=shade, color="#78350F", width=0.8)
            for dx in (-0.6, -0.1, 0.4):
                c.path([(x + dx + 0.09 * math.sin(6 * t), 3.6 + 1.3 * t) for t in np.linspace(0, 1, 30)], color=GREY, width=1.3)
            for dx in (-0.5, 0.0, 0.5):
                c.polygon([(x - 0.1 + dx - 0.12, 2.15), (x - 0.1 + dx + 0.12, 2.15), (x - 0.1 + dx, 2.65)], fill=tint(HEAT, 0.4), color=HEAT, width=0.8)
        else:
            c.polygon([(x - 0.75, 2.5), (x + 0.75, 2.5), (x + 0.98, 4.2), (x - 0.98, 4.2)], fill="#FEF3C7", color=None)
            c.path([(x - 1.15, 5.3), (x - 0.75, 2.4), (x + 0.75, 2.4), (x + 1.15, 5.3)], color=ACID, width=5.0)
            for dx, dy in ((-0.93, 3.8), (-0.84, 3.1), (0.93, 3.8), (0.84, 3.1), (-0.45, 3.7), (0.35, 3.35), (0.5, 2.8), (-0.3, 2.85)):
                c.circle((x + dx, dy), 0.07, fill=INK, color="white", width=0.5)
            way(c, (x - 0.8, 3.45), (x - 0.35, 3.3), color=INK, width=1.1)
            way(c, (x + 0.8, 3.6), (x + 0.4, 3.65), color=INK, width=1.1)


@figure("e3-13-arsenic-in-rice", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three dots with bars on a scale of inorganic arsenic from 0 to 200 microgram for each kilogram. Rice grown in Saudi Arabia 43 plus or minus 5. "
            "Rice brought into Saudi Arabia 73 plus or minus 8. Fifty samples from Myanmar 86, the middle half from 58 to 113. A dashed "
            "line at 150 is the limit of the European Union for white rice.")
def rice(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 200), (0, 3), (5.2, 1.5, 12.9, 6.1), [0, 50, 100, 150, 200], [], "inorganic arsenic, µg/kg", "")
    for k, (name, more, mean, lo, hi, color) in enumerate((("grown in Saudi Arabia", "the paper's uncertainty", 43, 38, 48, SUGAR), ("brought into Saudi Arabia", "the paper's uncertainty", 73, 65, 81, SUGAR),
                                                         ("from Myanmar", "middle half of 50 samples", 86, 58, 113, COMPUTED))):
        y = 2.5 - k
        a, b, m = f.P((lo, y)), f.P((hi, y)), f.P((mean, y))
        c.segment(a, b, color=color, width=2.0)
        for q in (a, b):
            c.segment((q[0], q[1] - 0.14), (q[0], q[1] + 0.14), color=color, width=2.0)
        dot(c, m, color=color, r=0.13)
        words(c, m[0], m[1] + 0.42, str(mean), color=color)
        words(c, 4.95, m[1] + 0.22, name, pos="left")
        words(c, 4.95, m[1] - 0.24, more, pos="left", color=GREY, size=SMALL)
    dashed(c, f.P((150, 0)), f.P((150, 3)), color=GUARD, width=1.8)
    words(c, f.P((150, 0))[0], 6.4, "the limit for white rice, 150", color=GUARD)


@figure("e3-13-two-kinds-of-plants", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A scale of delta carbon-13 from minus 34 to minus 6 per thousand. Two bars at the top: flowers and trees from minus 32 to minus 22, "
            "maize and sugar cane from minus 16 to minus 8. Under them a row of 33 points for honeys, most between minus 27 and minus 24 and "
            "six between minus 19 and minus 11, and a row of points for the proteins, close together between minus 27 and minus 23.")
def plants(c):
    page(c, FULL, 3.0)
    f = graph(c, (-34, -6), (0, 4), (2.9, 1.4, 13.0, 6.9), [-30, -25, -20, -15, -10], [], r"$\delta^{13}\mathrm{C}$ in ‰", "", xl=["−30", "−25", "−20", "−15", "−10"])
    for a, b, name, color in ((-32, -22, "flowers and trees", LEAF), (-16, -8, "maize and cane", YELLOW)):
        p, q = f.P((a, 3.1)), f.P((b, 3.75))
        c.rounded_rect(p[0], p[1], q[0], q[1], 0.1, fill=tint(color, 0.65), color=color, width=1.2)
        words(c, (p[0] + q[0]) / 2, (p[1] + q[1]) / 2, name)
    table = honeys()
    for key, y, name, color in (("honey", 2.1, "33 honeys", SUGAR), ("protein", 0.72, "their protein", ACID)):
        stack = {}
        values = sorted(r[key] for r in table if r[key] is not None)
        assert len(values) == {"honey": 33, "protein": 31}[key]
        for v in values:
            place = round(v / 0.45)
            n = stack[place] = stack.get(place, 0) + 1
            u, w = f.P((v, y))
            c.circle((u, w + 0.15 * ((n // 2) * (1 if n % 2 else -1))), 0.072, fill=tint(color, 0.2), color="white", width=0.4)
        words(c, 2.7, f.P((0, y))[1], name, pos="left", color=color)
    words(c, 2.7, f.P((0, 3.42))[1], "two groups", pos="left")
    lines(c, *f.P((-14.5, 1.3)), ["six jars from the market,", "on the way to maize and cane"], color=GREY)


@figure("e3-13-summary-four-questions", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Four cards. What is it: a molecule with a job, wherever it comes from. How much of it: milligram for each kilogram of the body and day, against the "
            "limit. For whom: a child, somebody with an illness, everybody on each day of a life. Who says so: a study, a committee, a law with a date.")
def summary(c):
    page(c, FULL, 2.1)
    for k, (q, more, color) in enumerate(((["What", "is it?"], ["the molecule", "and its job,", "not its origin"], COMPUTED), (["How much", "of it?"], ["mg for each kg", "of the body,", "against a limit"], SUGAR),
                                         (["For", "whom?"], ["a child, an ill", "person, each", "day of a life"], ACID), (["Who", "says so?"], ["how many tests,", "which sample,", "which date"], GUARD))):
        a = 0.2 + 3.32 * k
        x = a + 1.55
        panel(c, a, 0.3, a + 3.1, 5.0, color, 0.9, 1.3)
        lines(c, x, 4.2, [rf"\textbf{{{t}}}" for t in q], color=color)
        c.segment((a + 0.4, 3.45), (a + 2.7, 3.45), color=color, width=1.0)
        lines(c, x, 1.85, more)
