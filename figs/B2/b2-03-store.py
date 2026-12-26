"""B2, Chapter 3: phosphocreatine and ATP in the first seconds, computed with the three rules of the text."""

from _b2_03 import (
    ATP0,
    FULL,
    GREY,
    HEAT,
    INK,
    LESS,
    PCR0,
    PHOSPHATE,
    STORE,
    Plot,
    adp,
    atp,
    figure,
    model,
    muscle,
    near,
    page,
    rect,
    tint,
    words,
)


@figure("b2-03-store-and-coin", size=(LESS, 2.4), kind="drawing",
        alt="On the left a full jar with the word phosphocreatine, on the right an empty jar with the word creatine. An arrow in work leads from left to right and takes an ADP "
            "in and gives an ATP out. An arrow in rest leads back and does the opposite.")
def jars(c):
    page(c, LESS, 2.4)
    for x, full, said in ((1.7, 6, "phosphocreatine"), (11.1, 0, "creatine")):
        rect(c, x - 1.0, 1.5, x + 1.0, 4.4, "#F8FAFC", STORE, 1.3)
        rect(c, x - 0.7, 4.4, x + 0.7, 4.65, "white", STORE, 1.1)
        for k in range(6):
            u, v = x - 0.5 + 1.0 * (k % 2), 2.0 + 0.85 * (k // 2)
            c.rounded_rect(u - 0.36, v - 0.22, u + 0.2, v + 0.22, 0.08, fill=tint(STORE, 0.7), color=STORE, width=0.9)
            c.circle((u + 0.32, v), 0.12, fill=PHOSPHATE if k < full else "white", color=PHOSPHATE, width=0.9)
        words(c, x, 1.1, said, STORE)
    c.path([(3.0, 3.6), (4.6, 4.05), (6.4, 4.2), (8.2, 4.05), (9.8, 3.6)], color=HEAT, width=2.0, smooth=True, arrow="->")
    c.path([(9.8, 2.2), (8.2, 1.75), (6.4, 1.6), (4.6, 1.75), (3.0, 2.2)], color=GREY, width=1.4, smooth=True, arrow="->")
    words(c, 6.4, 3.75, "work: the store fills the coin", HEAT)
    words(c, 6.4, 2.1, "rest: the coin fills the store", GREY)
    for y, a, b in ((5.3, adp, atp), (0.75, atp, adp)):
        a(c, 4.9, y, 0.3, "")
        b(c, 7.9, y, 0.3, "")
    for y, s in ((5.35, HEAT), (0.8, GREY)):
        c.arrow((5.45, y), (7.35, y), color=s, width=1.0)
    for y, a, b in ((5.3, "ADP", "ATP"), (0.75, "ATP", "ADP")):
        words(c, 4.45, y, a, pos="left")
        words(c, 8.35, y, b, pos="right")


def course(use, end, n=240):
    """Times and the two lines of a muscle that uses `use` mmol/L in each second."""
    ts = [end * k / n for k in range(n + 1)]
    ps = [muscle(use * t) for t in ts]
    return ts, [p[0] for p in ps], [p[2] for p in ps]


@figure("b2-03-first-ten-seconds", size=(FULL, 2.9), kind="graph",
        alt="A graph over ten seconds. Phosphocreatine falls in a nearly straight line from 35.7 to 6.0 millimoles for one litre. ATP stays near 8. A dashed line falls from 8.2 to "
            "zero in less than three seconds: ATP without the store.")
def ten(c):
    page(c, FULL, 2.9)
    p = Plot(c, (1.4, 1.25, 12.4, 6.5), (0, 10), (0, 40))
    p.axes(range(11), range(0, 41, 10), "time in hard work, s", "mmol/L", grid=True)
    t, a, s = course(3, 10)
    near(s[-1], 6.0, 1)
    p.points(t, s, STORE, 2.0)
    p.points(t, a, PHOSPHATE, 2.0)
    p.points([0, ATP0 / 3], [ATP0, 0], PHOSPHATE, 1.3, "dashed")
    p.text(3.4, 28.5, "phosphocreatine", STORE, pos="right")
    p.text(5.6, 10.4, "ATP", PHOSPHATE, pos="right")
    p.text(2.6, 2.6, "ATP without the store", PHOSPHATE, pos="right")
    model(c, 12.4, 6.75, "computed for an invented muscle")


@figure("b2-03-check-the-store", size=(FULL, 2.6), kind="graph",
        alt="Two graphs over ten seconds. In muscle 1 one line falls straight from 8.2 to zero in about two seconds. In muscle 2 one line falls from 35.7 towards zero in "
            "about nine seconds, and a second line stays at 8 until about eight seconds and then falls.")
def check(c):
    page(c, FULL, 2.6)
    for k, x in enumerate((1.2, 7.7)):
        p = Plot(c, (x, 1.25, x + 5.3, 5.5), (0, 10), (0, 40))
        p.axes(range(0, 11, 2), range(0, 41, 10), "time, s", "mmol/L", grid=True)
        if k:
            t, a, s = course(4, 10)
            p.points(t, s, INK, 1.7)
            p.points(t, a, INK, 1.7)
        else:
            near(ATP0 / 4, 2.0, 1)
            p.points([0, ATP0 / 4, 10], [ATP0, 0, 0], INK, 1.7)
        words(c, x + 5.3, 5.8, f"muscle {k + 1}", pos="left")


def used(t):
    """The phosphate groups used in the muscle of the problem."""
    return 2.5 * t if t <= 8 else 20 + 1.25 * (t - 8)


for _t, _a, _s in ((0, 8.20, 35.7), (8, 8.13, 15.8), (12, 8.07, 10.8)):
    near(muscle(used(_t))[0], _a, 2)
    near(muscle(used(_t))[2], _s, 1)


@figure("b2-03-problem-two-curves", size=(LESS, 2.7), kind="graph",
        alt="A graph over twelve seconds. One line starts at 35.7 millimoles for one litre, falls straight to 15.8 at eight seconds and then less steeply to 10.8 at twelve seconds. "
            "The other one stays a little above 8.")
def two(c):
    page(c, LESS, 2.7)
    p = Plot(c, (1.3, 1.25, 11.9, 6.1), (0, 12), (0, 40))
    p.axes(range(0, 13, 2), range(0, 41, 5), "time, s", "mmol/L", grid=True)
    ts = [k / 10 for k in range(121)]
    ps = [muscle(used(t)) for t in ts]
    p.points(ts, [q[2] for q in ps], INK, 1.8)
    p.points(ts, [q[0] for q in ps], INK, 1.8)
    p.dots([0, 8, 12], [PCR0, muscle(20)[2], muscle(25)[2]], 2.0)
