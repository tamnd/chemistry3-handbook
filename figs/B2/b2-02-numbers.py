"""B2, Chapter 2: the opening, the three views, Q and K' on one line, three mixtures, and what the prime holds fixed."""

from _b2_02 import (
    COOL, FULL, GREY, INK, PRODUCT, QUOTIENT, RED, REST, RIGHT, START, WARM, WRONG, Plot, ball, bar, card, disc, figure, flask, math, model, near, page, rect, scale,
    slope, tint, words,
)

STANDARD = 1.67
CELL = RED["F6P"] / RED["G6P"]
near(CELL, 0.17, 2)
near(math.exp(-STANDARD / COOL), 0.51, 2)
near(slope(STANDARD, CELL), -2.9, 1)


@figure("b2-02-opening-never-stops", size=(FULL, 2.7), kind="story",
        alt="Left: a flask with nine molecules, six of glucose 6-phosphate and three of fructose 6-phosphate. Words: at rest, one third. Right: a red blood cell with fourteen molecules, twelve and two. An arrow goes into the cell and one goes out. Words: it goes on, one seventh.")
def opening(c):
    page(c, FULL, 2.7)
    flask(c, 3.1, 1.75, 3.7, 0.48, 1.75)
    for k, (x, y) in enumerate(((1.9, 2.1), (2.5, 2.1), (3.1, 2.1), (3.7, 2.1), (4.3, 2.1), (2.35, 2.85), (2.85, 2.85), (3.35, 2.85), (3.85, 2.85))):
        ball(c, x, y, PRODUCT if k in (1, 4, 6) else START, k in (1, 4, 6))
    c.polygon([(9.75 + 2.35 * math.cos(math.radians(a)), 3.2 + 1.45 * math.sin(math.radians(a))) for a in range(0, 360, 4)], color=WRONG, fill=tint(WRONG, 0.88), width=1.6)
    for k in range(14):
        x, y = 8.35 + 0.7 * (k % 5), 3.95 - 0.75 * (k // 5)
        ball(c, x, y, PRODUCT if k in (3, 11) else START, k in (3, 11))
    c.arrow((6.3, 3.2), (7.3, 3.2), color=INK, width=1.8)
    c.arrow((12.2, 3.2), (13.2, 3.2), color=INK, width=1.8)
    words(c, 3.1, 6.35, "in a flask")
    words(c, 9.75, 6.35, "in a red blood cell")
    words(c, 3.1, 1.2, "one third, and at rest", REST)
    words(c, 9.75, 1.2, "one seventh, and it goes on", QUOTIENT)
    ball(c, 2.0, 0.45, START, False)
    words(c, 2.25, 0.45, "glucose 6-phosphate", START, pos="right")
    ball(c, 7.5, 0.45, PRODUCT)
    words(c, 7.75, 0.45, "fructose 6-phosphate", PRODUCT, pos="right")


@figure("b2-02-three-views-uphill", size=(FULL, 2.5), kind="three-views",
        alt="Three panels. What you see: a red drop. What the particles do: twelve molecules on the left, two on the right, an arrow to the right. What one writes: two levels. In the table the second one is higher by 1.67 kilojoules per mole, in the cell it is lower by 2.9.")
def three(c):
    page(c, FULL, 2.5)
    for k, name in enumerate(("what you see", "what the particles do", "what one writes")):
        x0 = 0.15 + 4.42 * k
        card(c, x0, 0.15, x0 + 4.3, 5.5)
        words(c, x0 + 2.15, 5.9, name)
    x, y, r = 2.3, 2.45, 0.8
    pts = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(155, 386, 5)]
    c.polygon([(x, y + 2.05), *pts], fill="#B91C1C", color="#7F1D1D", width=1.2)
    words(c, x, 0.75, "a drop of blood")
    for k in range(12):
        ball(c, 5.0 + 0.45 * (k % 3), 4.4 - 0.55 * (k // 3), START, False)
    for k in range(2):
        ball(c, 7.8 + 0.45 * k, 3.6, PRODUCT)
    c.arrow((6.25, 3.55), (7.4, 3.55), color=INK, width=1.6)
    words(c, 5.45, 2.1, "many", START)
    words(c, 8.02, 2.1, "few", PRODUCT)
    words(c, 6.72, 0.75, "a crowd and a few")
    x = 9.05
    for y, g, said, ink in ((3.6, STANDARD, "in the table", GREY), (1.7, slope(STANDARD, CELL), "in the cell", QUOTIENT)):
        c.segment((x + 0.3, y), (x + 1.2, y), color=ink, width=2.2)
        c.segment((x + 1.9, y + 0.32 * g), (x + 2.8, y + 0.32 * g), color=ink, width=2.2)
        c.arrow((x + 1.25, y), (x + 1.85, y + 0.32 * g), color=ink, width=1.4)
    words(c, x + 2.95, 4.13, "$+$1.67", GREY, pos="right")
    words(c, x + 0.3, 4.8, "in the table", GREY, pos="right")
    words(c, x + 2.95, 0.77, "$-$2.9", QUOTIENT, pos="right")
    words(c, x + 0.3, 2.25, "in the cell", QUOTIENT, pos="right")


@figure("b2-02-where-is-the-mixture", size=(FULL, 1.35), kind="graph",
        alt="A line of powers of ten from 0.01 to 100. A disc marks Q at 0.17, a bar marks K prime at 0.51. An arrow goes from the disc to the bar. Left of the bar stands: runs forward, right of it: runs backward.")
def where(c):
    page(c, FULL, 1.35)
    y = 1.6
    at = scale(c, 0.8, 12.7, y, -2, 2)
    q, k = at(CELL), at(0.51)
    rect(c, 0.8, y + 0.02, k, y + 0.9, tint(RIGHT, 0.88), None)
    rect(c, k, y + 0.02, 12.7, y + 0.9, tint(GREY, 0.85), None)
    bar(c, k, y + 0.35, 0.6)
    disc(c, q, y)
    c.arrow((q + 0.2, y + 0.3), (k - 0.1, y + 0.3), color=QUOTIENT, width=1.8)
    words(c, q, y + 1.3, "$Q$ = 0.17, the cell", QUOTIENT)
    words(c, k + 0.15, y + 1.3, "$K'$ = 0.51, at rest", REST, pos="right")
    words(c, 2.0, y + 0.5, "runs forward", RIGHT)
    words(c, 9.9, y + 0.5, "runs backward", GREY)
    words(c, 6.75, 0.55, "product divided by start")


@figure("b2-02-standard-and-real-hill", size=(FULL, 2.75), kind="graph",
        alt="Three panels for one reaction with plus 1.67 kilojoules per mole in the table. For Q of 0.17 the slope falls by 2.9. For Q of 1 it rises by 1.67. For Q of 5 it rises by 5.8. Below each slope there are balls of start and product in this ratio.")
def hill(c):
    page(c, FULL, 2.75)
    near(slope(STANDARD, 5), 5.8, 1)
    for n, (q, said, a, b, ink) in enumerate(((CELL, "$Q$ = 0.17", 6, 1, RIGHT), (1.0, "$Q$ = 1", 3, 3, GREY), (5.0, "$Q$ = 5", 1, 5, WRONG))):
        x0 = 0.15 + 4.42 * n
        card(c, x0, 0.15, x0 + 4.3, 6.85, GREY)
        g = slope(STANDARD, q)
        y = 3.75
        h = 0.33 * g
        c.segment((x0 + 0.3, y), (x0 + 1.3, y), color=START, width=2.6)
        c.segment((x0 + 2.9, y + h), (x0 + 3.9, y + h), color=PRODUCT, width=2.6)
        c.segment((x0 + 1.3, y), (x0 + 3.9, y), color=GREY, width=0.7, dash="dashed")
        c.arrow((x0 + 1.4, y), (x0 + 2.8, y + h), color=ink, width=2.0)
        words(c, x0 + 2.15, 6.4, said, QUOTIENT)
        words(c, x0 + 3.4, y + h + (0.32 if h > 0 else -0.38), f"$-${-g:.1f}" if g < 0 else f"$+${g:.2f}" if q == 1 else f"$+${g:.1f}", ink)
        for j in range(a + b):
            ball(c, x0 + 2.15 + 0.45 * (j - (a + b - 1) / 2), 1.75, START if j < a else PRODUCT, j >= a)
        words(c, x0 + 2.15, 1.05, ("little product", "the same of both", "much product")[n])
        if n == 1:
            words(c, x0 + 2.15, 0.55, "(the table)", GREY)


ROWS = (("A", 10, 100), ("B", 0.1, 0.0001), ("C", 0.01, 0.1))


@figure("b2-02-check-which-way", size=(FULL, 2.4), kind="graph",
        alt="Three lines of powers of ten from 0.0001 to 1000. Step A: disc at 100, bar at 10. Step B: disc at 0.0001, bar at 0.1. Step C: disc at 0.1, bar at 0.01.")
def which(c):
    page(c, FULL, 2.4)
    near(WARM * math.log(0.0001 / 0.1), -17.8, 1)
    for n, (name, k, q) in enumerate(ROWS):
        y = 4.75 - 1.45 * n
        at = scale(c, 1.6, 12.9, y, -4, 3, numbers=n == 2)
        words(c, 0.8, y, name, size="Large")
        bar(c, at(k), y, 0.22)
        disc(c, at(q), y)
    disc(c, 4.0, 0.55)
    words(c, 4.3, 0.55, "$Q$", QUOTIENT, pos="right")
    bar(c, 6.0, 0.55, 0.22)
    words(c, 6.2, 0.55, "$K'$", REST, pos="right")
    model(c, 12.9, 0.55)


@figure("b2-02-what-stands-still", size=(FULL, 2.6), kind="drawing",
        alt="Two rows of cards. Upper row, held fixed by the table: pH 7, water counted as 1, one choice of magnesium and salt, 25 degrees Celsius. Lower row, you bring it: the concentrations in the cell, the temperature of the cell.")
def still(c):
    page(c, FULL, 2.6)
    words(c, 0.2, 6.2, "the table holds fixed:", REST, pos="right")
    for n, (a, b) in enumerate((("pH 7", r"$10^{-7}$ mol/L $\mathrm{H^+}$"), ("water", "counted as 1"), ("magnesium, salt", "one choice"), ("25 °C", "warmth"))):
        x = 0.2 + 3.3 * n
        card(c, x, 3.95, x + 3.1, 5.75, REST, tint(REST, 0.92), 1.3)
        words(c, x + 1.55, 5.2, a, REST, size="Large" if n in (0, 3) else "normalsize")
        words(c, x + 1.55, 4.5, b)
    words(c, 0.2, 3.1, "you still have to bring:", QUOTIENT, pos="right")
    for n, (a, b) in enumerate((("the concentrations of the cell", "in mol/L, for $Q$"), ("the warmth of the cell", "for the factor $RT$"))):
        x = 0.2 + 6.6 * n
        card(c, x, 0.85, x + 6.4, 2.65, QUOTIENT, tint(QUOTIENT, 0.92), 1.3)
        words(c, x + 3.2, 2.1, a, QUOTIENT)
        words(c, x + 3.2, 1.4, b)


@figure("b2-02-ph-tips-it", size=(FULL, 2.6), kind="graph",
        alt="A graph of the standard value in kilojoules per mole against the pH from 6 to 9. A straight line falls from 12.0 to minus 5.1. A dot marks pH 7 with 6.30. The line crosses zero at pH 8.1.")
def tips(c):
    page(c, FULL, 2.6)
    ten = COOL * math.log(10)
    p = Plot(c, (1.5, 1.25, 12.9, 5.75), (6, 9), (-6, 14))
    p.axes((6, 7, 8, 9), (-5, 0, 5, 10), "pH", "standard value, kJ/mol")
    p.level(0, dash="solid", width=0.7)
    p.points([6, 9], [6.30 + ten, 6.30 - 2 * ten], REST, 2.2)
    near(7 + 6.30 / ten, 8.1, 1)
    p.dots([7], [6.30], 3.4, QUOTIENT)
    p.text(7.08, 7.6, "the table: pH 7, $+$6.30", QUOTIENT, pos="right")
    p.dots([7 + 6.30 / ten], [0], 2.6, INK, hollow=True)
    p.text(8.14, 1.2, "pH 8.1", INK, pos="right")
    p.text(6.1, -3, "each step of 1 in pH: 5.71 kJ/mol", GREY, pos="right")


@figure("b2-02-check-the-prime", size=(FULL, 1.9), kind="drawing",
        alt="Four cards. One: the product gets ten times thicker. Two: the pH goes from 7.0 to 7.4. Three: the cell makes twice as much enzyme. Four: the flask is warmed from 25 to 37 degrees Celsius.")
def prime(c):
    page(c, FULL, 1.9)
    said = (("ten times", "more product"), ("the pH goes", "from 7.0 to 7.4"), ("twice as much", "enzyme"), ("from 25 °C", "to 37 °C"))
    for n, (a, b) in enumerate(said):
        x = 0.2 + 3.3 * n
        card(c, x, 0.5, x + 3.1, 4.2, GREY, tint(GREY, 0.95), 1.2)
        c.circle((x + 1.55, 3.45), 0.36, fill="white", color=INK, width=1.2)
        words(c, x + 1.55, 3.45, str(n + 1))
        words(c, x + 1.55, 2.2, a)
        words(c, x + 1.55, 1.55, b)
