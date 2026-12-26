"""A3, Chapter 13, Sections 5, 7 and 8, and the summary: a line and a tea, a known addition, what three papers tested, a claim
without a test, an empty list, a machine with a gold star, and which test finds which fault."""

from _a3_13 import (
    ANALYTE,
    DISTURB,
    FULL,
    GREY,
    INK,
    NARROW,
    PART,
    RIGHT,
    WRONG,
    Plot,
    card,
    cross,
    cup,
    figure,
    hook,
    math,
    model,
    np,
    page,
    rect,
    table,
    tint,
    words,
)

TEA = "#C98A3C"                           # the colour of tea on paper


@figure("a3-13-line-is-not-truth", size=(FULL, 2.8), kind="graph",
        alt="Left: six standards of caffeine from 0 to 50 milligrams in a litre lie on a straight line, with R squared 0.9999. Right: two bars for one tea. It holds 30 milligrams in a litre, and the method reads 27.")
def line(c):
    page(c, FULL, 2.8)
    p = Plot(c, (1.2, 1.25, 7.0, 6.0), (0, 54), (0, 110))
    x = np.array([0, 10, 20, 30, 40, 50.0])
    y = 2 * x + np.array([0.3, -0.4, 0.2, 0.4, -0.5, 0.1])
    slope, cut = np.polyfit(x, y, 1)
    r2 = 1 - ((y - slope * x - cut) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    assert round(r2, 4) == 0.9999, r2
    p.points((0, 53), (cut, cut + 53 * slope), ANALYTE, 1.4)
    p.dots(x, np.maximum(y, 0), 2.6, ANALYTE)
    p.axes(range(0, 51, 10), (0, 50, 100), "pure caffeine in water, mg/L", "")
    words(c, 1.3, 6.4, "area of the peak", pos="right")
    words(c, 1.75, 5.5, r"$R^2 = 0.9999$", ANALYTE, pos="right")
    q = Plot(c, (8.7, 1.25, 13.1, 6.0), (0, 2), (0, 36))
    q.axes((), range(0, 31, 10), "", "")
    words(c, 8.8, 6.4, "one tea, mg/L", pos="right")
    for k, (v, col, s) in enumerate(((30, TEA, "in the cup"), (27, WRONG, "on the screen"))):
        u = q.u(0.5 + k)
        rect(c, u - 0.6, 1.25, u + 0.6, q.v(v), tint(col, 0.35), col, 1.0)
        words(c, u, q.v(v) + 0.32, rf"\textbf{{{v}}}", col)
        words(c, u, 0.85, s, size="footnotesize")
    assert round(30 * 0.9) == 27
    model(c, 13.3, 0.3)


def flask(c, x, y, fill):
    """A flask of a laboratory that stands on y, a third full."""
    c.polygon([(x - 0.7, y), (x + 0.7, y), (x + 0.4, y + 0.6), (x - 0.4, y + 0.6)], fill=fill, color=None)
    c.path([(x - 0.2, y + 1.45), (x - 0.2, y + 1.0), (x - 0.7, y), (x + 0.7, y), (x + 0.2, y + 1.0), (x + 0.2, y + 1.45)], color=INK, width=1.3)
    c.segment((x - 0.28, y + 1.45), (x + 0.28, y + 1.45), color=INK, width=1.6)


@figure("a3-13-known-amount-comes-back", size=(NARROW, 2.6), kind="drawing",
        alt="Two flasks with the same tea. Nothing is added to the first one, and 10 milligrams in a litre of caffeine are added to the second one. Both go through all steps, drawn as a filter. The results are 27 and 36. Under them stands: 9 of 10 came back.")
def back(c):
    page(c, NARROW, 2.6)
    for k, (say, got) in enumerate((("the tea", 27), ("the tea and 10 mg/L more", 36))):
        y = 4.15 - 2.55 * k
        flask(c, 1.4, y, tint(TEA, 0.45))
        words(c, 0.3, y + 1.75, say, pos="right")
        if k:
            for a, b in ((1.1, 0.2), (1.65, 0.22), (1.4, 0.42)):
                c.circle((a, y + b), 0.09, fill=ANALYTE, color=ANALYTE, width=0.5)
        c.arrow((2.35, y + 0.6), (3.5, y + 0.6), color=INK, width=1.1)
        x = 4.9
        c.polygon([(x - 0.8, y + 1.2), (x + 0.8, y + 1.2), (x + 0.12, y + 0.35), (x + 0.12, y - 0.05), (x - 0.12, y - 0.05), (x - 0.12, y + 0.35)], fill="white", color=INK, width=1.2)
        c.path([(x - 0.62, y + 1.12), (x, y + 0.45), (x + 0.62, y + 1.12)], color=DISTURB, width=1.6)
        c.arrow((6.2, y + 0.6), (7.35, y + 0.6), color=INK, width=1.1)
        words(c, 8.1, y + 0.6, rf"\Large\textbf{{{got}}}", ANALYTE)
    words(c, 4.9, 5.75, "all steps")
    words(c, 8.1, 5.75, "found, mg/L")
    c.segment((8.1, 2.65), (8.1, 4.3), color=RIGHT, width=1.2, arrow="<->")
    words(c, 8.35, 3.75, "9 more, and", RIGHT, pos="right")
    words(c, 8.35, 3.25, "10 were added", RIGHT, pos="right")
    assert (36 - 27) / 10 == 0.9
    words(c, 6.0, 0.6, "nine tenths of the addition came back: $R = 0.90$", RIGHT)
    model(c, 11.9, 6.25)


TESTS = ("selectivity", "linear range", "limit of detection", "trueness", "recovery", "repeatability", "reproducibility", "robustness")
# h: shown on the real drink; p: shown on the pure substance in water; x: the text says not done, or we found no word
SHOWN = {"68 teas, 2025": "hppxxhxx", "tea, 2024": "hppxppxx", "coffee, 2025": "hppxhpxp"}


@figure("a3-13-what-was-tested", size=(FULL, 2.9), kind="graph",
        alt="A table with eight tests and three papers. The paper on 68 teas shows selectivity and repeatability on tea, and the linear range and the limit of detection on pure caffeine; trueness, recovery, reproducibility and robustness are missing. The paper on tea from 2024 shows selectivity on tea, and the linear range, the limit of detection, the recovery and the repeatability on pure caffeine. The paper on coffee shows selectivity and recovery on coffee, and the linear range, the limit of detection, the repeatability and the robustness on pure solutions; trueness and reproducibility are missing.")
def tested(c):
    page(c, FULL, 2.9)

    def draw(kind):
        if kind == "h":
            return lambda x, y: (hook(c, x - 0.45, y, 0.17), words(c, x - 0.15, y, "drink", RIGHT, pos="right"))
        if kind == "p":
            return lambda x, y: (c.circle((x - 0.45, y), 0.13, fill="white", color=DISTURB, width=1.4), words(c, x - 0.15, y, "pure", DISTURB, pos="right"))
        return lambda x, y: cross(c, x - 0.45, y, 0.12)

    rows = [["Test", *SHOWN]]
    rows += [[t, *(draw(v[i]) for v in SHOWN.values())] for i, t in enumerate(TESTS)]
    table(c, 0.4, 7.2, (4.0, 2.9, 2.9, 2.9), rows, h=0.76)


CLAIMS = (("1", "The line holds from 5 to 100 mg/L."), ("2", "It sees 0.5 mg/L."), ("3", "It repeats to 2 percent."), ("4", "It is right for all juices."))
FOUND = ("six repeats of one orange juice", "five standards in water", "ten blanks")


@figure("a3-13-check-missing-test", size=(FULL, 2.4), kind="drawing",
        alt="Two cards. The left one is the summary of a method for vitamin C in juice, with four claims: the line holds from 5 to 100 milligrams in a litre; it sees 0.5; it repeats to 2 percent; it is right for all juices. The right one lists the tests in the text: six repeats of one orange juice, five standards in water, ten blanks.")
def missing(c):
    page(c, FULL, 2.4)
    card(c, 0.2, 0.25, 7.0, 5.85, ANALYTE, tint(ANALYTE, 0.95))
    words(c, 0.5, 5.35, r"\textbf{The summary says}", ANALYTE, pos="right")
    words(c, 0.5, 4.75, "Vitamin C in juice, a new method:", "mutedtext", pos="right")
    for k, (n, t) in enumerate(CLAIMS):
        words(c, 0.5, 3.95 - 0.9 * k, rf"\textbf{{{n}}}", ANALYTE, pos="right")
        words(c, 1.0, 3.95 - 0.9 * k, t, pos="right")
    card(c, 7.5, 0.25, 13.25, 5.85, GREY, "white")
    words(c, 7.8, 5.35, r"\textbf{The text describes}", pos="right")
    for k, t in enumerate(FOUND):
        y = 4.2 - 1.25 * k
        c.circle((7.98, y), 0.08, fill=INK, color=INK, width=0.4)
        words(c, 8.25, y, t, pos="right")


@figure("a3-13-lab-paper-list", size=(FULL, 3.4), kind="graph",
        alt="An empty table. The rows are the eight tests: selectivity, linear range, limit of detection, trueness, recovery, repeatability, reproducibility, robustness. The columns are: number in the paper, on which sample, does it touch my question.")
def listing(c):
    page(c, FULL, 3.4)
    words(c, 0.4, 8.2, "My question, with a number:", pos="right")
    c.segment((5.2, 8.0), (13.1, 8.0), color=GREY, width=0.6)
    rows = [["Test", "Number", "On which sample?", "Touches it?"]] + [[t, "", "", ""] for t in TESTS]
    w, h, top = (3.7, 2.7, 3.8, 2.5), 0.78, 7.5
    table(c, 0.4, top, w, rows, h=h)
    x = 0.4
    for a in w[:-1]:
        x += a
        c.segment((x, top), (x, top - 9 * h), color=tint(GREY, 0.5), width=0.5)


@figure("a3-13-misconception-good-name", size=(NARROW, 2.3), kind="drawing",
        alt="Left: a cup of tea with 30 milligrams in a litre. In the middle a filter that keeps blue dots back. Right: a machine with a gold star and a straight line on its screen. Its number is 27, with a cross.")
def name(c):
    page(c, NARROW, 2.3)
    cup(c, 1.3, 2.0, tint(TEA, 0.45), 1.5, 1.4)
    words(c, 1.3, 1.5, "30 mg/L")
    c.arrow((2.3, 2.7), (3.05, 2.7), color=INK, width=1.1)
    x, y = 4.2, 2.0
    c.polygon([(x - 0.95, y + 1.6), (x + 0.95, y + 1.6), (x + 0.14, y + 0.55), (x + 0.14, y), (x - 0.14, y), (x - 0.14, y + 0.55)], fill="white", color=INK, width=1.2)
    c.path([(x - 0.75, y + 1.5), (x, y + 0.65), (x + 0.75, y + 1.5)], color=DISTURB, width=1.8)
    for a, b in ((-0.25, 1.1), (0.18, 1.0), (0.0, 1.32)):
        c.circle((x + a, y + b), 0.09, fill=ANALYTE, color=ANALYTE, width=0.5)
    words(c, x, 1.5, "3 stay here", DISTURB)
    c.arrow((5.35, 2.7), (6.1, 2.7), color=INK, width=1.1)
    ink = PART["detector"]
    c.rounded_rect(6.3, 2.0, 9.5, 4.2, 0.12, color=ink, width=1.5, fill=tint(ink, 0.82))
    rect(c, 6.6, 2.35, 8.5, 3.85, "white", ink)
    c.segment((6.75, 2.5), (8.3, 3.7), color=ANALYTE, width=1.4)
    for k in range(5):
        c.circle((6.85 + 0.33 * k, 2.58 + 0.255 * k), 0.07, fill=ANALYTE, color=ANALYTE, width=0.4)
    star = [(9.0 + r * math.sin(math.pi * j / 5), 3.55 + r * math.cos(math.pi * j / 5)) for j in range(10) for r in ((0.36, 0.15)[j % 2],)]
    c.polygon(star, fill="#F2C230", color="#A16207", width=0.9)
    words(c, 7.9, 1.5, "a perfect line")
    c.arrow((9.65, 2.95), (10.35, 2.95), color=INK, width=1.1)
    words(c, 11.1, 2.95, r"\Large\textbf{27}", WRONG)
    cross(c, 11.1, 2.25, 0.18)
    words(c, 6.0, 5.1, "The error came in here, before the machine.", DISTURB)
    c.arrow((x, 4.8), (x, 3.85), color=DISTURB, width=1.2)
    model(c, 11.9, 0.5)


FAULTS = ("the column is old", "a weak standard", "a loss on the filter", "a hot room")
FINDS = (("the test of the morning", "1001"), ("repeats by one person", "0000"), ("many groups, two samples", "0100"), ("a known addition", "0010"), ("seven changes in eight runs", "0011"))


@figure("a3-13-summary-tests", size=(FULL, 2.6), kind="graph",
        alt="A table with five tests and four faults. The test of the morning finds an old column and a hot room. Repeats by one person find none of the four. Many groups with two samples find a weak standard. A known addition finds a loss on the filter. Seven changes in eight runs find a loss on the filter and a hot room.")
def summary(c):
    page(c, FULL, 2.6)

    def mark(on):
        return lambda x, y: c.circle((x, y), 0.16 if on else 0.13, fill=RIGHT if on else "white", color=RIGHT if on else GREY, width=1.3)

    two = {"the column is old": ("an old", "column"), "a weak standard": ("a weak", "standard"), "a loss on the filter": ("a loss on", "the filter"), "a hot room": ("a hot", "room")}
    w = (5.1, 1.95, 1.95, 1.95, 1.95)
    for k, f in enumerate(FAULTS):
        x = 0.3 + w[0] + 1.95 * (k + 0.5)
        words(c, x, 6.2, two[f][0], WRONG)
        words(c, x, 5.75, two[f][1], WRONG)
    c.segment((0.3, 5.35), (0.3 + sum(w), 5.35), color=INK, width=0.9)
    rows = [[t, *(mark(v == "1") for v in s)] for t, s in FINDS]
    table(c, 0.3, 5.35, w, rows, h=0.98, head=False)
