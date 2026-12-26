"""B2, Chapter 2: the ten steps with both values, how sure a ratio is, the wrong rule, the map, a problem and the summary."""

from _b2 import phosphate
from _b2_02 import (
    FULL, GREY, INK, LAST, PRODUCT, QUOTIENT, REST, RIGHT, START, STEPS, THIRD, WARM, WRONG, Plot, ball, bar, card, disc, figure, math, model, near,
    page, rect, scale, step, tint, tub, words,
)
from _b2_map import HEIGHT, WIDTH, Map

TABLE = [s[2] for s in STEPS]
CELL = [step(n) for n in range(1, 11)]


@figure("b2-02-ten-bars", size=(FULL, 3.2), kind="graph",
        alt="A bar chart of the ten steps of glycolysis from minus 40 to plus 30 kilojoules per mole. For each step an open bar shows the standard value and a full bar the value in a red blood cell. The open bars of steps 2, 4, 5, 6, 8 and 9 point up. The full bars of steps 1, 3 and 10 go far down, and the other seven are close to zero.")
def ten(c):
    page(c, FULL, 3.2)
    p = Plot(c, (1.4, 0.5, 13.0, 7.15), (0.4, 10.6), (-40, 30))
    p.axes((), (-40, -20, 0, 20), "", "kJ/mol", bottom=False, grid=True)
    for n in range(10):
        for x, g, full in ((n + 0.81, TABLE[n], False), (n + 1.19, CELL[n], True)):
            a, b = p.at(x - 0.17, min(g, 0)), p.at(x + 0.17, max(g, 0))
            ink = QUOTIENT if full else GREY
            rect(c, *a, *b, ink if full else "white", ink, 1.1)
        words(c, p.u(n + 1), p.v(-38), str(n + 1))
    p.level(0, dash="solid", color=INK, width=0.8)
    rect(c, 5.6, 1.55, 5.9, 1.85, "white", GREY, 1.1)
    words(c, 6.05, 1.7, "table", GREY, pos="right")
    rect(c, 7.4, 1.55, 7.7, 1.85, QUOTIENT, QUOTIENT, 1.1)
    words(c, 7.85, 1.7, "red blood cell", QUOTIENT, pos="right")


@figure("b2-02-how-sure-is-a-ratio", size=(FULL, 2.5), kind="graph",
        alt="The delta G of step 5, plus 2.4 kilojoules per mole, with four bars of doubt. For 10 percent on each concentration the bar goes from 1.9 to 2.9, for 20 percent from 1.4 to 3.5, for a factor of 1.5 from 0.3 to 4.5, for a factor of 2 from minus 1.2 to 6.0.")
def sure(c):
    page(c, FULL, 2.5)
    g = CELL[4]
    near(g, 2.4, 1)
    p = Plot(c, (1.4, 0.95, 13.0, 5.5), (0, 4), (-2, 7))
    p.axes((), (-2, 0, 2, 4, 6), "", "step 5, kJ/mol", bottom=False)
    rect(c, *p.at(0, -2), *p.at(4, 0), tint(RIGHT, 0.88), None)
    p.level(0, dash="solid", color=INK, width=0.8)
    for k, (f, said) in enumerate(((1.1 / 0.9, "10 percent"), (1.2 / 0.8, "20 percent"), (1.5**2, "factor 1.5"), (4.0, "factor 2"))):
        d = WARM * math.log(f)
        near(d, (0.5, 1.0, 2.1, 3.6)[k], 1)
        u = k + 0.5
        c.segment(p.at(u, g - d), p.at(u, g + d), color=QUOTIENT, width=2.4)
        for s in (-1, 1):
            c.segment(p.at(u - 0.09, g + s * d), p.at(u + 0.09, g + s * d), color=QUOTIENT, width=2.4)
        c.circle(p.at(u, g), 0.12, fill="white", color=QUOTIENT, width=1.6)
        words(c, p.u(u), 0.5, said)
    p.text(0.1, -1.0, "below zero: it can run", RIGHT, pos="right")


@figure("b2-02-check-liar", size=(FULL, 1.8), kind="drawing",
        alt="Four circles in a row. A 1.0, B 0.50, C 0.90, D 0.20 millimoles per litre. The arrows between them have the constants 2.0, 0.50 and 4.0.")
def liar(c):
    page(c, FULL, 1.8)
    xs = (1.4, 4.95, 8.5, 12.05)
    for x, name, v, ink in zip(xs, "ABCD", ("1.0", "0.50", "0.90", "0.20"), (START, PRODUCT, THIRD, LAST), strict=True):
        c.circle((x, 2.75), 0.55, fill=tint(ink, 0.85), color=ink, width=1.6)
        words(c, x, 2.75, name, ink, size="Large")
        words(c, x, 1.75, v)
    for a, b, k in zip(xs, xs[1:], ("2.0", "0.50", "4.0"), strict=False):
        c.arrow((a + 0.75, 2.75), (b - 0.75, 2.75), color=INK, width=1.8)
        words(c, (a + b) / 2, 3.25, f"$K'$ = {k}", REST)
    words(c, 0.6, 0.85, "below the circles: mmol/L", GREY, pos="right")
    model(c, 13.0, 0.85)


@figure("b2-02-map-four-steps", size=(WIDTH, HEIGHT), kind="drawing",
        alt="The map of this volume. The street from glucose 6-phosphate over two trioses to pyruvate is dark. Beside it stand four numbers: 2 and 5 on its upper part, 8 and 10 on its lower part. All the other streets are pale.")
def where(c):
    page(c, WIDTH, HEIGHT)
    m = Map(c, seen=("glycolysis",))
    for n, part, at, off in ((2, 0, 0.35, 0.42), (5, 0, 0.75, -0.42), (8, 1, 0.3, 0.42), (10, 1, 0.75, -0.42)):
        x, y = m.spot("glycolysis", part, at, off)
        c.circle((x, y), 0.2, fill="white", color=QUOTIENT, width=1.4)
        words(c, x, y, str(n), QUOTIENT, size="small")


@figure("b2-02-error-sign-decides", size=(FULL, 3.2), kind="graph",
        alt="Ten numbered points. To the right the standard value from minus 35 to 30, upward the real value from minus 40 to 10 kilojoules per mole. Two fields are shaded, left below and right above. Steps 1, 3 and 10 are full grey points inside them. Steps 2, 4 and 6 are full red points outside. Steps 5, 7, 8 and 9 are empty circles a little above zero.")
def wrong(c):
    page(c, FULL, 3.2)
    p = Plot(c, (1.5, 1.25, 12.9, 7.3), (-35, 30), (-40, 10))
    rect(c, *p.at(-35, -40), *p.at(0, 0), tint(GREY, 0.86), None)
    rect(c, *p.at(0, 0), *p.at(30, 10), tint(GREY, 0.86), None)
    p.axes((-30, -20, -10, 0, 10, 20, 30), (-40, -30, -20, -10, 0, 10), "in the table, kJ/mol", "in the cell, kJ/mol")
    p.level(0, dash="solid", width=0.7)
    p.upright(0, dash="solid", width=0.7)
    side = {1: (0, 1), 2: (0, -1), 3: (0, 1), 4: (0, -1), 5: (0, 1), 6: (0, -1), 7: (0, 1), 8: (0, 1), 9: (0, 1), 10: (0, 1)}
    out, unsure = set(), set()
    for n, (a, b) in enumerate(zip(TABLE, CELL, strict=True), 1):
        open_sign = b > 0                       # the path runs, so no real value can be above zero: this sign is false or not sure
        bad = not open_sign and a > 0
        out |= {n} if bad else set()
        unsure |= {n} if open_sign else set()
        x, y = p.at(a, b)
        c.circle((x, y), 0.11, fill="white" if open_sign else WRONG if bad else GREY, color=WRONG if bad else GREY, width=1.0)
        words(c, x + 0.36 * side[n][0], y + 0.36 * side[n][1], str(n), WRONG if bad else GREY)
    assert (out, unsure) == ({2, 4, 6}, {5, 7, 8, 9})
    p.text(-34, -37, "the rule is right here", GREY, pos="right")
    p.text(2, -20, "outside: the rule is wrong", WRONG, pos="right")
    p.text(2, -26, "empty circle: sign not sure", GREY, pos="right")


@figure("b2-02-problem-three-in-a-row", size=(4.2, 2.4), kind="graph",
        alt="Three bars on a scale from 0 to 1 millimole per litre with a mark at each tenth. A is 0.8, B is 0.1, C is 0.3.")
def row(c):
    page(c, 4.2, 2.4)
    p = Plot(c, (1.5, 0.85, 10.3, 5.35), (0, 3), (0, 1))
    p.axes((), [k / 5 for k in range(6)], "", "concentration, mmol/L", grid=True)
    for k in range(5):
        p.level(0.1 + 0.2 * k, color=tint(GREY, 0.8), width=0.4, dash="solid")
    for k, (name, v, ink) in enumerate((("A", 0.8, START), ("B", 0.1, PRODUCT), ("C", 0.3, THIRD))):
        rect(c, *p.at(k + 0.28, 0), *p.at(k + 0.72, v), tint(ink, 0.35), ink, 0.9)
        words(c, p.u(k + 0.5), 0.45, name, ink)


@figure("b2-02-summary-q-and-k", size=(FULL, 3.3), kind="drawing",
        alt="Four panels. The distance: a disc Q and a bar K prime on one line, with an arrow from Q to K prime. A partner: X with a phosphate goes on to Y. A pull: one molecule of B, and an arrow that takes it to C. A flow: a tub with water that comes in and goes out.")
def summary(c):
    page(c, FULL, 3.3)
    for n, (name, ink) in enumerate((("the distance", QUOTIENT), ("a partner", LAST), ("a pull", RIGHT), ("a flow", "#2563EB"))):
        x, y = 0.15 + 6.65 * (n % 2), 4.3 - 4.15 * (n // 2)
        card(c, x, y, x + 6.45, y + 3.95, ink, tint(ink, 0.96), 1.3)
        words(c, x + 3.22, y + 3.5, name, ink)
    at = scale(c, 0.7, 6.0, 6.0, -2, 1, numbers=False)
    bar(c, at(0.51), 6.0, 0.4)
    disc(c, at(0.05), 6.0)
    c.arrow((at(0.05) + 0.25, 6.25), (at(0.51) - 0.12, 6.25), color=QUOTIENT, width=1.8)
    words(c, at(0.05), 6.7, "$Q$", QUOTIENT)
    words(c, at(0.51), 6.75, "$K'$", REST)
    words(c, 3.35, 4.95, r"$\Delta G = RT\,\ln(Q/K')$")
    for k, said in enumerate("XXY"):
        u = 7.75 + 2.1 * k
        c.circle((u, 6.4), 0.36, fill="white", color=INK, width=1.3)
        words(c, u, 6.4, said)
        if k < 2:
            c.arrow((u + (0.8 if k else 0.5), 6.4), (u + 1.62, 6.4), color=INK, width=1.8)
    phosphate(c, 7.75 + 2.1 + 0.51, 6.4, 0.15, "")
    words(c, 10.02, 4.95, "another reaction, another $K'$")
    for k in range(6):
        ball(c, 0.8 + 0.5 * (k % 3), 2.5 - 0.5 * (k // 3), START)
    ball(c, 3.45, 2.25, PRODUCT)
    for k in range(4):
        ball(c, 5.2 + 0.5 * (k % 2), 2.5 - 0.5 * (k // 2), THIRD)
    c.arrow((2.15, 2.25), (3.1, 2.25), color=INK, width=1.6)
    c.arrow((3.8, 2.25), (4.85, 2.25), color=INK, width=3.0)
    for x, said, ink in ((1.3, "A", START), (3.45, "B", PRODUCT), (5.45, "C", THIRD)):
        words(c, x, 1.4, said, ink)
    words(c, 3.35, 0.7, "the same $K'$, another $Q$")
    hole = tub(c, 7.9, 1.5, 3.4, 1.35, 0.8)
    c.arrow((8.4, 3.2), (8.4, 2.4), color="#2563EB", width=2.4)
    c.arrow((hole, 1.45), (hole, 0.75), color="#2563EB", width=2.4)
    words(c, 11.55, 2.3, "steady,", pos="right")
    words(c, 11.55, 1.75, "not at rest", pos="right")
