"""F5, Chapter 8, opening and Section 1: from a list of steps to equations."""

from _f5_08 import (
    BAD,
    CHOSEN,
    FINE,
    GOOD,
    LOST,
    RAW,
    SUB_A,
    SUB_B,
    SUB_C,
    THREE,
    Axes,
    box,
    card,
    coin,
    cross,
    long_run,
    marks,
    np,
    num,
    page,
    plain,
    powers,
    row,
    say,
    table,
    tick,
    tint,
)
from chb.figlib import FULL, figure

LIST = ("A -> B ; 0.04", "2 B -> B + C ; 3e7", "B + C -> A + C ; 1e4")
COLOR = {"A": SUB_A, "B": SUB_B, "C": SUB_C}


@figure("f5-08-opening-storm-and-calm", size=(FULL, 2.35), kind="graph",
        alt="The amount of B in one invented reaction, computed twice. On the left it swings up and down in a dark band that grows, falls below zero and shoots out of the picture at about 9.4 seconds. "
            "On the right, on a time axis with powers of ten, it rises to about 0.00004 and then falls smoothly until 400,000 seconds.")
def opening(c):
    page(c, FULL, 2.35)
    a = Axes(c, (1.2, 1.2, 6.2, 4.7), (0, 12), (-10, 6), marks((0, 3, 6, 9, 12)), marks((-10, -5, 0, 5)), "time in s", "B, in hundred-thousandths")
    t, y = plain(1e-3, 40)
    keep = list(range(0, len(t) - 12, 7)) + list(range(len(t) - 12, len(t)))
    a.line(t[keep], 1e5 * y[keep, 1], color=BAD, width=0.8)
    p = a(0, 0)
    c.segment(p, (6.2, p[1]), color=RAW, width=0.8, dash="dashed")
    cross(c, 5.55, 1.5, 0.15)
    c.text((3.7, 5.5), "\\strut steps of 0.001 s", color=BAD)
    b = Axes(c, (8.0, 1.2, 12.6, 4.7), (1e-4, 4e5), (0, 6), powers(-4, 4, 2), marks((0, 2, 4)), "time in s", "B, in hundred-thousandths", xlog=True)
    t, y = long_run()
    b.line(t[1:], 1e5 * y[1:, 1], color=GOOD, width=2.0)
    c.text((10.3, 5.5), "\\strut steps that look at their end", color=GOOD)


@figure("f5-08-three-views-network", size=(FULL, 1.95), kind="three-views",
        alt="Three views of one reaction. What you see: a glass that stands quietly. What the molecules do: two B meet, and one of them becomes C. What we write: the line 2 B, arrow, B plus C, with the number 3e7.")
def three_views(c):
    page(c, FULL, 1.95)
    for k, words in enumerate(("what you would see", "what the molecules do", "what we write")):
        c.text((2.1 + 4.35 * k, 4.6), "\\strut " + words)
        card(c, 0.1 + 4.35 * k, 0.3, 4.15 + 4.35 * k, 4.2, fill="none")
    # A quiet glass.
    box(c, 1.3, 0.9, 2.95, 2.7, fill=tint(CHOSEN, 0.85), color=tint(CHOSEN, 0.85), width=0.2)
    c.path([(1.3, 3.5), (1.3, 0.9), (2.95, 0.9), (2.95, 3.5)], width=1.6)
    c.segment((1.3, 2.7), (2.95, 2.7), color=CHOSEN, width=1.0)
    # Two B.
    for x, y, w in ((5.2, 2.9, "B"), (6.1, 2.5, "B"), (7.3, 2.0, "B"), (8.0, 1.4, "C")):
        coin(c, x, y, w, COLOR[w], 0.33)
    c.arrow((6.45, 2.25), (6.95, 2.05), width=1.4)
    c.text((6.5, 0.8), "\\strut one of them changes", size=FINE)
    row(c, 9.0, 2.75, "2 B -> B + C", pitch=0.3)
    row(c, 9.0, 2.0, "constant 3e7", pitch=0.3, color=CHOSEN)
    c.text((10.8, 0.8), "\\strut one line of a list", size=FINE)


@figure("f5-08-order-from-the-left-side", size=(FULL, 1.75), kind="drawing",
        alt="Three steps with the discs on their left sides. A has one disc, and its rate is 0.04 times a. Two B have two discs, and the rate is 3e7 times b times b. B and C have one disc each, and the rate is 1e4 times b times c.")
def order(c):
    page(c, FULL, 1.75)
    say(c, 0.3, 4.05, "the left side", color=RAW, size=FINE)
    say(c, 4.6, 4.05, "how often the step happens", color=RAW, size=FINE)
    rates = (r"$r_1 = 0.04 \cdot a$", r"$r_2 = 3 \times 10^{7} \cdot b \cdot b$", r"$r_3 = 10^{4} \cdot b \cdot c$")
    for k, (left, rate) in enumerate(zip(("A", "BB", "BC"), rates)):
        y = 3.3 - 1.15 * k
        for m, name in enumerate(left):
            coin(c, 0.8 + 0.95 * m, y, name, COLOR[name], 0.38)
        c.arrow((2.7, y), (4.2, y), width=1.2, color=RAW)
        say(c, 4.6, y, rate)
        say(c, 8.7, y, ("one particle, one factor", "two of them, two factors", "one of each, two factors")[k], size=FINE, color=CHOSEN)


@figure("f5-08-list-to-table", size=(FULL, 1.75), kind="drawing",
        alt="On the left three lines of text: A to B, 2 B to B and C, B and C to A and C. On the right a table with one row for each line. The rows are minus 1, plus 1, 0, then 0, minus 1, plus 1, then plus 1, minus 1, 0.")
def list_to_table(c):
    page(c, FULL, 1.75)
    for k, line in enumerate(LIST):
        y = 2.8 - 0.75 * k
        row(c, 0.2, y, line.split(" ;")[0], pitch=0.27)
        c.arrow((4.6, y), (6.0, y), width=1.2, color=RAW)
    cells = [["step", "A", "B", "C"]] + [[str(j + 1)] + [("+" if v > 0 else "") + num(v) if v else "." for v in r] for j, r in enumerate(THREE.nu)]
    colors = {(j + 1, i + 1): (GOOD if v > 0 else LOST) for j, r in enumerate(THREE.nu) for i, v in enumerate(r) if v}
    table(c, 6.5, 3.95, cells, (1.3, 1.5, 1.5, 1.5), h=0.76, colors=colors)
    c.text((10.05, 0.45), "\\strut minus: the step takes it; plus: the step makes it", size=FINE, color=RAW)


@figure("f5-08-one-loop", size=(FULL, 2.0), kind="drawing",
        alt="Six lines of the program. The outer loop goes through the steps with their rates, the inner loop goes through the substances, and the line in the middle adds the change times the rate to a slope. "
            "Beside it the second row of the table, 0, minus 1, plus 1, is multiplied by the rate 0.012 and gives 0, minus 0.012 and plus 0.012.")
def one_loop(c):
    page(c, FULL, 2.0)
    code = ("for j, rate := range n.Rates(c) {", "    for i, change := range n.Change[j] {", "        slopes[i] = slopes[i] + change*rate", "    }", "}", "return slopes")
    card(c, 0.1, 0.5, 8.35, 4.75, fill="#F6F4EE")
    for k, words in enumerate(code):
        row(c, 0.3, 4.3 - 0.66 * k, words, color=CHOSEN if k == 2 else "ink", pitch=0.187)
    say(c, 8.7, 4.4, "in the round j = 1:", size=FINE, color=RAW)
    say(c, 8.7, 3.8, r"row: \ \ 0, \ $-1$, \ $+1$")
    say(c, 8.7, 3.1, r"times the rate 0.012")
    c.arrow((10.4, 2.75), (10.4, 2.1), width=1.2, color=CHOSEN)
    say(c, 8.7, 1.7, r"0, \ $-0.012$, \ $+0.012$", color=CHOSEN)
    say(c, 8.7, 1.0, "added to the slopes", size=FINE, color=RAW)


@figure("f5-08-tanks-and-pipes", size=(FULL, 1.85), kind="drawing",
        alt="Three tanks A, B and C. A pipe with a pump leads from A to B, one from B to C and one from B back to A. The numbers at the pumps are 0.036, 0.012 and 0.020. Tank B is so small that it is almost a point.")
def tanks(c):
    page(c, FULL, 1.85)

    def tank(x, w, level, name):
        box(c, x, 1.0, x + w, 1.0 + level, fill=tint(COLOR[name], 0.65), color=tint(COLOR[name], 0.65), width=0.2)
        c.path([(x, 3.0), (x, 1.0), (x + w, 1.0), (x + w, 3.0)], width=1.5)
        c.text((x + w / 2, 0.55), "\\strut " + name)

    tank(0.4, 2.4, 1.8, "A")
    tank(6.1, 0.7, 0.1, "B")
    tank(10.4, 2.4, 0.25, "C")
    for x0, x1, y, words, color in ((2.8, 6.1, 2.55, "step 1: 0.036", SUB_A), (6.1, 2.8, 1.45, "step 3: 0.020", SUB_B), (6.8, 10.4, 2.0, "step 2: 0.012", SUB_B)):
        s = 1 if x1 > x0 else -1
        c.segment((x0, y), (x1 - s * 0.2, y), color=color, width=2.2)
        c.arrow((x1 - s * 0.5, y), (x1, y), color=color, width=2.2)
        c.circle(((x0 + x1) / 2, y), 0.2, color=color, width=1.3, fill="white")
        c.text(((x0 + x1) / 2, y + 0.42), "\\strut " + words, size=FINE)
    c.text((6.45, 3.5), "\\strut into B: 0.036; out of B: 0.020 + 0.012", size=FINE, color=RAW)



@figure("f5-08-write-the-steps", size=(FULL, 2.3), kind="drawing",
        alt="On the left a list with all three steps switched on and their table. On the right the curves of A and C over 40 seconds: A falls from 1 to 0.72, and C rises to 0.28. In the interactive version you switch steps on and off and see table and curves change.")
def write_steps(c):
    page(c, FULL, 2.3)
    for k, line in enumerate(LIST):
        y = 4.6 - 0.62 * k
        box(c, 0.2, y - 0.16, 0.52, y + 0.16)
        tick(c, 0.35, y, 0.12)
        row(c, 0.75, y, line.split(" ;")[0], pitch=0.25)
    cells = [["", "A", "B", "C"]] + [[str(j + 1)] + [("+" if v > 0 else "") + num(v) if v else "." for v in r] for j, r in enumerate(THREE.nu)]
    colors = {(j + 1, i + 1): (GOOD if v > 0 else LOST) for j, r in enumerate(THREE.nu) for i, v in enumerate(r) if v}
    table(c, 0.4, 2.65, cells, (0.8, 1.1, 1.1, 1.1), h=0.52, colors=colors)
    a = Axes(c, (6.6, 1.2, 12.4, 4.8), (0, 40), (0, 1), marks((0, 10, 20, 30, 40)), marks((0, 0.5, 1), 1), "time in s", "share of the start")
    t = np.concatenate([[0], np.geomspace(1e-6, 1, 60), np.linspace(1.5, 40, 78)])
    y = THREE.run((1, 0, 0), t)
    a.line(t, y[:, 0], color=SUB_A)
    a.line(t, y[:, 2], color=SUB_C)
    a.line(t, y[:, 1], color=SUB_B)
    for v, w, d in ((0.80, "A", 0.3), (0.30, "C", 0.25), (0.0, "B", 0.25)):
        p = a(35, v)
        c.text((p[0], p[1] + d), "\\strut " + w, color=COLOR[w])


@figure("f5-08-check-table", size=(FULL, 1.6), kind="drawing",
        alt="For the check. Three lines: P and Q give R, R gives P and Q, and 2 R give S. The table has the rows minus 1, minus 1, plus 1, 0, then plus 1, plus 1, minus 1, 0, then 0, 0, minus 1, plus 1.")
def check_table(c):
    page(c, FULL, 1.6)
    for k, line in enumerate(("P + Q -> R", "R -> P + Q", "2 R -> S")):
        row(c, 0.4, 2.45 - 0.72 * k, line, pitch=0.29)
    table(c, 5.4, 3.55, [["step", "P", "Q", "R", "S"], ["1", "$-1$", "$-1$", "+1", "."], ["2", "+1", "+1", "$-1$", "."], ["3", ".", ".", "$-1$", "+1"]], (1.3, 1.45, 1.45, 1.45, 1.45), h=0.73)
