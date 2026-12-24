"""F5, Chapter 8: the lab, the two wrong ideas, the problems and the summary."""

from pathlib import Path

from _f5_08 import (
    BAD,
    CHOSEN,
    FINE,
    GOOD,
    LOST,
    RAW,
    ROOT,
    SUB_A,
    SUB_B,
    SUB_C,
    SUB_D,
    Axes,
    Net,
    card,
    cross,
    functools,
    long_run,
    marks,
    np,
    page,
    plain,
    powers,
    row,
    say,
    stretched,
    table,
    tick,
    tint,
)
from chb.figlib import FULL, figure


def listed(name):
    return Net([s.strip() for s in Path(ROOT, "examples/F5/data", name).read_text().splitlines() if s and s[0] != "#"])


@figure("f5-08-sum-is-one-in-the-storm", size=(FULL, 2.4), kind="graph",
        alt="Two plots over the same ten seconds, for steps of 0.001 seconds. Above, B swings in a growing band and shoots out of the picture at about 9.4 seconds. Below, the sum of A, B and C is a level line at 1 until the same moment.")
def sum_is_one(c):
    page(c, FULL, 2.4)
    t, y = plain(1e-3, 40)
    a = Axes(c, (1.4, 3.3, 10.2, 5.35), (0, 10), (-10, 6), (), marks((-10, 0)), "", "B, in hundred-thousandths")
    keep = list(range(0, len(t) - 12, 7)) + list(range(len(t) - 12, len(t)))
    a.line(t[keep], 1e5 * y[keep, 1], color=BAD, width=0.8)
    b = Axes(c, (1.4, 1.1, 10.2, 2.35), (0, 10), (0, 1.5), marks((0, 2, 4, 6, 8, 10)), marks((0, 1)), "time in s", "A + B + C")
    s = y.sum(axis=1)
    ok = [k for k in range(0, len(t), 50) if abs(s[k] - 1) < 1e-9]
    assert ok[-1] >= 9300
    b.line(t[ok], s[ok], color=GOOD, width=2.2)
    say(c, 10.5, 4.3, "the storm", color=BAD, size=FINE)
    say(c, 10.5, 1.95, "the sum", color=GOOD, size=FINE)
    say(c, 10.5, 1.5, "sees nothing", color=GOOD, size=FINE)


@figure("f5-08-lab-robertson-table", size=(FULL, 2.0), kind="drawing",
        alt="An empty table for the lab. The rows are the methods beginning, middle and end. The columns are the steps 0.01, 0.001, 0.0005 and 0.00025 seconds. One place is filled: middle with 0.001 broke at 10 seconds.")
def lab_table(c):
    page(c, FULL, 2.0)
    rows = [["method", "0.01 s", "0.001 s", "0.0005 s", "0.00025 s"], ["beginning", "", "", "", ""], ["middle", "", "broke at 10 s", "", ""], ["end", "", "", "", ""]]
    table(c, 0.5, 4.75, rows, (2.0, 2.45, 2.45, 2.45, 2.45), h=0.85, size=FINE, colors={(2, 2): BAD})
    for k in range(1, 5):
        x = 0.5 + 2.0 + 2.45 * (k - 1)
        c.segment((x, 4.75), (x, 4.75 - 4 * 0.85), color="muted", width=0.5)
    c.text((6.4, 0.65), "\\strut in each place: A at 40 s, or the time at which the run broke", size=FINE, color=RAW)


@figure("f5-08-lab-dominoes-fast-slow", size=(FULL, 1.95), kind="drawing",
        alt="A row of dominoes. One large slow domino stands first. After it come many small ones that fall in a moment. Then the row waits for the next large one.")
def dominoes(c):
    page(c, FULL, 1.95)
    c.segment((0.3, 1.0), (12.9, 1.0), width=1.2)
    for g in range(2):
        x = 0.7 + 6.3 * g
        fallen = g == 0
        lean = 0.9 if fallen else 0.0
        c.path([(x, 1.0), (x + 0.45, 1.0), (x + 0.45 + lean, 1.0 + 2.6 - 0.35 * fallen), (x + lean, 1.0 + 2.6 - 0.1 * fallen)], closed=True, color=SUB_A, fill=tint(SUB_A, 0.7), width=1.3)
        for k in range(14):
            px = x + 1.65 + 0.27 * k
            d = 0.35 if fallen else 0.0
            c.path([(px, 1.0), (px + 0.09, 1.0), (px + 0.09 + d, 1.55 - 0.1 * fallen), (px + d, 1.55)], closed=True, color=SUB_B, fill=tint(SUB_B, 0.6), width=0.9)
    c.text((1.6, 4.4), "\\strut the slow one", color=SUB_A, size=FINE)
    c.text((4.1, 2.2), "\\strut the fast ones: all in a moment", color=SUB_B, size=FINE)
    c.text((7.9, 4.4), "\\strut the next slow one: we wait", color=SUB_A, size=FINE)
    c.text((6.5, 0.45), "\\strut the pace of the row is the pace of the slow ones", size=FINE)


@figure("f5-08-error-wild-is-chemistry", size=(FULL, 2.2), kind="graph",
        alt="The same reaction twice from 0 to 10 seconds. On the left, with a cross, the swinging band of B from steps that are too long. On the right, with a tick, the smooth line that the three rate laws really give.")
def wild(c):
    page(c, FULL, 2.2)
    t, y = plain(1e-3, 40)
    keep = list(range(0, len(t) - 12, 7)) + list(range(len(t) - 12, len(t)))
    a = Axes(c, (1.2, 1.2, 6.0, 4.1), (0, 10), (-10, 6), marks((0, 5, 10)), marks((-10, -5, 0, 5)), "time in s", "B, in hundred-thousandths")
    a.line(t[keep], 1e5 * y[keep, 1], color=BAD, width=0.8)
    b = Axes(c, (7.7, 1.2, 12.5, 4.1), (0, 10), (-10, 6), marks((0, 5, 10)), marks((-10, -5, 0, 5)), "time in s", "B, in hundred-thousandths")
    u, z = long_run()
    ok = u <= 10
    b.line(u[ok], 1e5 * z[ok, 1], color=GOOD, width=2.0)
    cross(c, 1.5, 5.2)
    tick(c, 8.0, 5.2)
    say(c, 1.9, 5.2, "what the program printed", color=BAD, size=FINE)
    say(c, 8.4, 5.2, "what the rate laws say", color=GOOD, size=FINE)


# The error at 40 s of A -> B with 0.04 per second, for 10, 100, ... 10^8 steps. SHORT is the output of examples/F5/cmd/08-digits,
# because so many steps with 7 digits take too long here. LONG is the formula (1 - 1.6/n)^n; the program gives the same.
SHORT = (2.7e-2, 2.6e-3, 2.6e-4, 2.6e-5, 9.4e-7, 5.6e-5, 1.2e-2, 0.80)
LONG = tuple(float(np.exp(-1.6) - np.exp(10.0**e * np.log1p(-1.6 / 10.0**e))) for e in range(1, 9))


@figure("f5-08-error-smaller-is-always-better", size=(FULL, 2.3), kind="graph",
        alt="The error against the number of steps, with powers of ten on both axes. With 16 digits the error falls tenfold for each tenfold number of steps. With 7 digits it falls in the same way up to about 100,000 steps and then climbs again.")
def smaller(c):
    page(c, FULL, 2.3)
    a = Axes(c, (1.6, 1.2, 9.4, 5.1), (6, 3e8), (1e-9, 3), powers(1, 8), powers(-9, 0, 3), "number of steps", "error at 40 s", True, True)
    for ys, color, dash in ((LONG, GOOD, "solid"), (SHORT, BAD, "dashed")):
        xs = [10.0**e for e in range(1, 9)]
        a.line(xs, ys, color=color, width=1.8, dash=dash)
        for x, y in zip(xs, ys):
            a.dot(x, y, color)
    say(c, 9.7, a(1e8, 0.8)[1], "7 digits", color=BAD)
    say(c, 9.7, a(1e8, 2.6e-9)[1], "16 digits", color=GOOD)


@figure("f5-08-problem-four-steps", size=(FULL, 1.95), kind="drawing",
        alt="For the problem. Four lines of a list: A and B give C, C gives A and B, C gives D, D and B give E. Beside them stands an empty table with the columns A, B, C, D, E and four rows.")
def four(c):
    page(c, FULL, 1.95)
    for k, line in enumerate(("A + B -> C", "C -> A + B", "C -> D", "D + B -> E")):
        row(c, 0.4, 3.35 - 0.7 * k, line, pitch=0.29)
    table(c, 4.8, 4.4, [["step", "A", "B", "C", "D", "E"], *[[str(k), "", "", "", "", ""] for k in range(1, 5)]], (1.4, 1.3, 1.3, 1.3, 1.3, 1.3), h=0.7)
    for k in range(5):
        c.segment((6.2 + 1.3 * k, 4.4), (6.2 + 1.3 * k, 0.9), color="muted", width=0.5)


@functools.lru_cache(None)
def lost():
    net = listed("08-lost.txt")
    t = stretched(1e-9, 3e5, 700)
    y = net.run([1.0 if n == "N2O5" else 0.0 for n in net.names], t)
    atoms = np.array([{"N2O5": 2, "NO2": 1, "NO3": 1, "NO": 1, "O2": 0}[n] for n in net.names])
    return t / 3600, y @ atoms, y[:, net.names.index("N2O5")]


@figure("f5-08-problem-lost-atom", size=(FULL, 2.2), kind="graph",
        alt="For the problem. Two curves against time from 0 to 60 hours. The amount of N2O5 falls from 1 toward zero. The sum of the nitrogen atoms falls slowly from 2 to 1.5 and then stays there.")
def lost_atom(c):
    page(c, FULL, 2.2)
    a = Axes(c, (1.4, 1.2, 9.2, 4.9), (0, 60), (0, 2.2), marks(range(0, 61, 10)), marks((0, 0.5, 1, 1.5, 2), 1), "time in h", "mol in 1 L")
    t, s, n = lost()
    a.line(t, s, color=BAD, width=2.0)
    a.line(t, n, color=CHOSEN, width=2.0)
    say(c, 9.5, a(60, float(np.interp(60, t, s)))[1], "sum of the N atoms", color=BAD, size=FINE)
    p = a(60, float(np.interp(60, t, n)))
    say(c, 9.5, p[1], r"N$_2$O$_5$", color=CHOSEN, size=FINE)


@figure("f5-08-answer-four-steps", size=(FULL, 2.2), kind="graph",
        alt="For the solution. The amounts of the four-step list over 10 seconds, from 1 of A and 1 of B. B falls almost to zero, A stops near 0.44, C climbs to 0.45 and vanishes again, D climbs to 0.11, and E climbs to 0.43.")
def answer_four(c):
    page(c, FULL, 2.2)
    a = Axes(c, (1.4, 1.2, 9.4, 4.9), (0, 10), (0, 1.05), marks(range(0, 11, 2)), marks((0, 0.5, 1), 1), "time in s", "amount")
    t = np.linspace(0, 10, 101)
    y = listed("08-four.txt").run((1, 1, 0, 0, 0), t)
    for i, (name, color, dash, dy) in enumerate((("A", SUB_A, "solid", 0.17), ("B", SUB_B, "solid", -0.02), ("C", SUB_C, "dashed", 0.24), ("D", SUB_D, "solid", 0.12), ("E", RAW, "solid", -0.22))):
        a.line(t, y[:, i], color=color, width=1.8, dash=dash)
        p = a(10, y[-1, i])
        if name == "C":
            p = a(1.6, float(np.interp(1.6, t, y[:, i])))
            c.text((p[0] + 0.2, p[1] + 0.3), "\\strut C", color=color)
            continue
        say(c, p[0] + 0.25, p[1] + dy, name, color=color)


@figure("f5-08-summary-many", size=(FULL, 1.95), kind="drawing",
        alt="Five cards in a row with arrows: the list, the table of plus and minus one, the slopes, the step that looks at its end, and the test with a sum that must stay.")
def summary(c):
    page(c, FULL, 1.95)
    heads = (("list", RAW), ("table", CHOSEN), ("slopes", CHOSEN), ("time step", GOOD), ("test", LOST))
    for k, (head, color) in enumerate(heads):
        x = 0.05 + 2.66 * k
        card(c, x, 0.9, x + 2.15, 4.1, color=color, width=1.3)
        c.text((x + 1.07, 4.5), "\\strut " + head, color=color)
        if k < 4:
            c.arrow((x + 2.2, 2.5), (x + 2.62, 2.5), width=1.5)
    for m, words in enumerate(("A -> B", "2 B ->", " B + C")):
        row(c, 0.3, 3.3 - 0.75 * m, words, pitch=0.24)
    for m, r in enumerate((("$-1$", "+1"), (".", "$-1$"), ("+1", "$-1$"))):
        for q, w in enumerate(r):
            c.text((3.35 + 0.95 * q, 3.3 - 0.75 * m), "\\strut " + w, size=FINE)
    c.text((6.42, 3.0), "\\strut change", size=FINE)
    c.text((6.42, 2.45), r"\strut $\times$ rate,", size=FINE)
    c.text((6.42, 1.9), "\\strut all added", size=FINE)
    t = np.linspace(0, 1, 30)
    c.path([(8.3 + 1.6 * u, 1.4 + 2.2 * float(np.exp(-2.2 * u))) for u in t], color=RAW, width=1.4)
    e = 1 / (1 + 2.2 * 0.7)
    c.segment((8.3, 3.6), (8.3 + 1.6 * 0.7, 1.4 + 2.2 * e), color=GOOD, width=2.0)
    c.circle((8.3 + 1.6 * 0.7, 1.4 + 2.2 * e), 0.08, color=GOOD, fill=GOOD, width=1)
    c.text((11.76, 3.0), "\\strut A + B + C", size=FINE)
    c.text((11.76, 2.45), "\\strut = 1 ?", size=FINE)
    tick(c, 11.7, 1.55)
    c.text((6.7, 0.35), "\\strut a run of many reactions, from left to right", size=FINE, color=RAW)
