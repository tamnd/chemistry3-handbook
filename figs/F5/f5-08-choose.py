"""F5, Chapter 8, Section 4: a step that chooses its length."""

from _f5_08 import (
    BAD,
    CHOSEN,
    FINE,
    GOOD,
    LOST,
    RAW,
    RIGHT,
    Axes,
    card,
    chosen,
    cross,
    long_run,
    marks,
    np,
    page,
    powers,
    say,
    speeds,
    tick,
)
from chb.figlib import FULL, figure

STOPS = (0.4, 4, 40, 400, 4e3, 4e4, 4e5)                   # a step that is cut short at one of these times gets no dot


@figure("f5-08-one-and-two-halves", size=(FULL, 2.3), kind="drawing",
        alt="A decay from 1 over a time with kh equal to 1.2. One long step lands at 0.455, two half steps land at 0.391. An open ring at 0.327, as far again below, is close to the right value 0.301.")
def halves(c):
    page(c, FULL, 2.3)
    a = Axes(c, (1.3, 0.9, 7.9, 5.1), (0, 1.32), (0.2, 1.05), [(0.6, "$h/2$"), (1.2, "$h$")], marks((0.2, 0.4, 0.6, 0.8, 1.0), 1), "", "amount")
    t = np.linspace(0, 1.32, 60)
    a.line(t, np.exp(-t), color=RAW, width=1.5)
    c.path([a(0, 1), a(1.2, 1 / 2.2)], color=LOST, width=1.8)
    c.path([a(0, 1), a(0.6, 1 / 1.6), a(1.2, 1 / 1.6**2)], color=CHOSEN, width=1.8, dash="dashed")
    one, two = 1 / 2.2, 1 / 1.6**2
    for x, y, color in ((0, 1, CHOSEN), (0.6, 1 / 1.6, CHOSEN), (1.2, two, CHOSEN), (1.2, one, LOST)):
        a.dot(x, y, color)
    a.dot(1.2, 2 * two - one, GOOD, r=0.1, open_=True)
    for v, words, color, y in ((one, "one step: 0.455", LOST, 0.50), (two, "two half steps: 0.391", CHOSEN, 0.41), (2 * two - one, "as far again: 0.327", GOOD, 0.32), (0, "right: 0.301", RAW, 0.23)):
        say(c, 8.2, a(0, y)[1], words, color=color, size=FINE)
    say(c, 8.2, 4.6, "the difference 0.064", size=FINE)
    say(c, 8.2, 4.1, "shows the size of the error", size=FINE)


@figure("f5-08-steps-get-longer", size=(FULL, 2.4), kind="graph",
        alt="The length of a step against time, with powers of ten on both axes. The dots of the steps that the program chose begin at a few millionths of a second, dip a little, and then climb to about 5,000 seconds. The line of the longest safe step of the other method falls to 0.0002 seconds and stays there.")
def longer(c):
    page(c, FULL, 2.4)
    a = Axes(c, (1.4, 1.2, 9.6, 5.3), (1e-9, 4e5), (1e-10, 1e5), powers(-9, 3, 3), powers(-9, 3, 3), "time in s", "length of the step in s", True, True)
    steps, refused = chosen(1e-4)
    assert (len(steps), refused) == (867, 4)
    for k, (t, g, _) in enumerate(steps):
        if k % 6 == 0 and t > 2e-9 and min(abs(t / s - 1) for s in STOPS) > 1e-9:
            a.dot(t, g, GOOD, r=0.045)
    t, y = long_run()
    keep = [k for k in range(1, len(t)) if t[k] > 2e-5]
    a.line(t[keep], [2 / speeds(y[k])[0] for k in keep], color=BAD, width=2.0)
    say(c, 9.9, a(1, 6e3)[1], "the program chose", color=GOOD, size=FINE)
    say(c, 9.9, a(1, 2.5e2)[1], "867 steps", color=GOOD, size=FINE)
    say(c, 9.9, a(1, 1e-3)[1], "longest safe step", color=BAD, size=FINE)
    say(c, 9.9, a(1, 4e-5)[1], "from the beginning", color=BAD, size=FINE)


@figure("f5-08-turn-the-tolerance", size=(FULL, 2.4), kind="graph",
        alt="Steps that the program chose with the tolerance 0.001, on axes with powers of ten: one dot for a step, from tiny steps to steps of 16,000 seconds. Beside it stand 285 steps, 3 refused, A at 40 seconds 0.715926. In the interactive version you change the tolerance and see the error and the work.")
def turn(c):
    page(c, FULL, 2.4)
    a = Axes(c, (1.4, 1.2, 8.4, 5.3), (1e-9, 4e5), (1e-10, 1e5), powers(-9, 3, 3), powers(-9, 3, 3), "time in s", "length of the step in s", True, True)
    steps, refused = chosen(1e-3)
    assert (len(steps), refused) == (285, 3)
    for t, g, _ in (s for s in steps if s[0] > 2e-9 and min(abs(s[0] / x - 1) for x in STOPS) > 1e-9):
        a.dot(t, g, CHOSEN, r=0.045)
    at = next(v[0] for t, g, v in steps if abs(t - 40) < 1e-6)
    say(c, 8.9, 4.9, r"tolerance $10^{-3}$", color=CHOSEN)
    say(c, 8.9, 4.2, "285 steps, 3 refused")
    say(c, 8.9, 3.2, "A at 40 s", size=FINE, color=RAW)
    say(c, 8.9, 2.65, f"{at:.6f}")
    say(c, 8.9, 1.85, "right", size=FINE, color=RAW)
    say(c, 8.9, 1.3, f"{RIGHT[40.0][0]:.6f}")


@figure("f5-08-refused-step", size=(FULL, 1.95), kind="drawing",
        alt="Four cards from left to right. The program is at 7.8 millionths of a second and tries a step of 23 millionths. The error is 3.3 times the tolerance. The step is refused, and the program goes back. It tries again with 12 millionths, and this step is accepted.")
def refused(c):
    page(c, FULL, 1.95)
    cards = (("try", (r"$h = 23$ µs", "from 7.8 µs"), CHOSEN), ("look", ("3.3 times the", "tolerance"), BAD), ("go back", ("time is again", "7.8 µs"), LOST), ("try again", (r"$h = 12$ µs", "good: go on"), GOOD))
    for k, (head, texts, color) in enumerate(cards):
        x = 0.1 + 3.3 * k
        card(c, x, 0.9, x + 2.75, 4.2, color=color, width=1.3)
        c.text((x + 1.37, 3.75), "\\strut " + head, color=color)
        for m, words in enumerate(texts):
            c.text((x + 1.37, 2.95 - 0.6 * m), "\\strut " + words, size=FINE)
        if k < 3:
            c.arrow((x + 2.8, 2.6), (x + 3.25, 2.6), width=1.5)
    cross(c, 4.75, 1.4, 0.16)
    tick(c, 11.35, 1.4, 0.16)
    c.text((6.45, 0.4), r"\strut the next length is $0.9\,h/\sqrt{3.3}$, about half", size=FINE, color=RAW)


@figure("f5-08-check-tolerance", size=(FULL, 2.2), kind="graph",
        alt="For the check. Three runs P, Q and R, with powers of ten on both axes. P has 102 steps and an error of 0.8 percent, Q has 285 steps and 0.1 percent, R has 867 steps and 0.011 percent.")
def check_tolerance(c):
    page(c, FULL, 2.2)
    a = Axes(c, (3.2, 1.2, 10.2, 4.9), (60, 2000), (4e-3, 3), [(100, "100"), (300, "300"), (1000, "1000")], [(0.01, "0.01"), (0.1, "0.1"), (1, "1")], "number of steps", "error of A at the end, in percent", True, True)
    for name, share, color in (("P", 1e-2, LOST), ("Q", 1e-3, CHOSEN), ("R", 1e-4, GOOD)):
        steps, _ = chosen(share)
        miss = 100 * abs(steps[-1][2][0] / RIGHT[4e5][0] - 1)
        a.dot(len(steps), miss, color, r=0.1)
        p = a(len(steps), miss)
        say(c, p[0] + 0.25, p[1] + 0.2, name, color=color)
