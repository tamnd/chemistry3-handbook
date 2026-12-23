"""F5, Chapter 8, Section 2: the calm reaction whose computation breaks."""

from _f5_08 import (
    BAD,
    CHOSEN,
    FINE,
    GOOD,
    ONE,
    RAW,
    RIGHT,
    SUB_A,
    SUB_B,
    SUB_C,
    THREE,
    Axes,
    cross,
    long_run,
    marks,
    np,
    num,
    page,
    plain,
    powers,
    say,
    speeds,
)
from chb.figlib import FULL, figure

FAST, SLOW = speeds(RIGHT[40.0])


@figure("f5-08-three-sizes", size=(FULL, 2.2), kind="graph",
        alt="The amounts of A, B and C against time, with powers of ten on both axes. A stays near 1 and falls slowly at the end. B climbs quickly to about 0.00004 and then falls. C climbs from tiny amounts to nearly 1.")
def three_sizes(c):
    page(c, FULL, 2.2)
    a = Axes(c, (1.4, 1.2, 11.9, 4.9), (1e-4, 4e5), (1e-9, 10), powers(-4, 5), powers(-9, 0, 3), "time in s", "amount, share of the start", True, True)
    t, y = long_run()
    for i, (name, color, at) in enumerate((("A", SUB_A, 3e-3), ("B", SUB_B, 0.2), ("C", SUB_C, 0.2))):
        a.line(t[1:], y[1:, i], color=color, width=2.0)
        p = a(at, float(np.interp(at, t, y[:, i])))
        c.text((p[0], p[1] + (0.3 if name != "C" else 0.35)), "\\strut " + name, color=color)


@figure("f5-08-fast-and-slow-numbers", size=(FULL, 2.2), kind="graph",
        alt="Two speeds against time, with powers of ten on both axes. The fast one is above 2,000 per second from the first hundredth of a second and climbs to 10,000. The slow one stays below 1 per second and falls. At 40 seconds they are 3393 and 0.021.")
def two_speeds(c):
    page(c, FULL, 2.2)
    a = Axes(c, (1.4, 1.2, 11.9, 4.9), (1e-3, 4e5), (1e-7, 1e5), powers(-3, 5), powers(-6, 4, 2), "time in s", "speed in 1/s", True, True)
    t, y = long_run()
    keep = [k for k in range(1, len(t)) if t[k] > 9e-4]
    v = np.array([speeds(y[k]) for k in keep])
    a.line(t[keep], v[:, 0], color=BAD, width=2.0)
    a.line(t[keep], v[:, 1], color=CHOSEN, width=2.0)
    p, q = a(40, FAST), a(40, SLOW)
    c.segment(p, q, color=RAW, width=0.9, dash="dashed")
    a.dot(40, FAST, BAD)
    a.dot(40, SLOW, CHOSEN)
    c.text((p[0], p[1] + 0.33), "\\strut 3393", color=BAD)
    c.text((q[0] + 0.15, q[1] + 0.28), "\\strut 0.021", color=CHOSEN, pos="right", gap=0)
    say(c, p[0] + 0.2, (p[1] + q[1]) / 2, "five powers of ten", color=RAW, size=FINE)
    say(c, 2.0, 4.8, "the fast part", color=BAD, size=FINE)
    say(c, 2.0, 2.65, "the slow part", color=CHOSEN, size=FINE)


@figure("f5-08-jump-over", size=(FULL, 2.2), kind="graph",
        alt="Two plots of steps toward a calm line at zero. On the left the step is 1.6 divided by the speed. The points jump over the line and back, and each jump is smaller. On the right the step is 2.4 divided by the speed. The points jump over the line and back, and each jump is larger.")
def jump_over(c):
    page(c, FULL, 2.2)
    for k, (z, n, words, color) in enumerate(((1.6, 6, "each jump is smaller", GOOD), (2.4, 4, "each jump is larger", BAD))):
        x0 = 1.0 + 6.4 * k
        a = Axes(c, (x0, 0.95, x0 + 5.2, 4.5), (0, 6.3), (-4.6, 5.0), marks(range(1, 7)), marks((-4, -2, 0, 2, 4)), "", "")
        p = a(0, 0)
        c.segment(p, (x0 + 5.2, p[1]), color=RAW, width=0.9, dash="dashed")
        y = [(1 - z) ** m for m in range(n + 1)]
        c.path([a(m, v) for m, v in enumerate(y)], color=color, width=1.6)
        for m, v in enumerate(y):
            a.dot(m, v, color)
        c.text((x0 + 2.6, 0.2), "\\strut number of the step", size=FINE)
        c.text((x0 + 2.75, 5.2), "\\strut " + words, color=color)
        c.text((x0 + 2.75, 4.72), rf"\strut $1 - \lambda h = {'-0.6' if k == 0 else '-1.4'}$", size=FINE)


@figure("f5-08-lengthen-the-step", size=(FULL, 2.2), kind="graph",
        alt="A plot of a small push on B against the number of steps, for steps of 0.0005 seconds. The push jumps between plus and minus and dies out, because each step multiplies it by minus 0.70. In the interactive version you change the length of the step and see calm, ringing and storm.")
def lengthen(c):
    page(c, FULL, 2.2)
    a = Axes(c, (1.2, 1.2, 8.6, 4.9), (0, 12.4), (-2.2, 2.2), marks(range(0, 13, 2)), marks((-2, -1, 0, 1, 2)), "number of the step", "push that is left")
    p = a(0, 0)
    c.segment(p, (8.6, p[1]), color=RAW, width=0.9, dash="dashed")
    f = 1 - FAST * 5e-4
    y = [f**m for m in range(13)]
    c.path([a(m, v) for m, v in enumerate(y)], color=CHOSEN, width=1.6)
    for m, v in enumerate(y):
        a.dot(m, v, CHOSEN)
    for k, (words, color) in enumerate(((r"step $h = 5 \times 10^{-4}$ s", CHOSEN), (rf"$\lambda h = {FAST * 5e-4:.2f}$", "ink"), (rf"$1 - \lambda h = -{abs(f):.2f}$", "ink"),
                                        ("it rings and dies out", GOOD))):
        say(c, 9.2, 4.4 - 0.75 * k, words, color=color)


@figure("f5-08-steps-for-nothing", size=(FULL, 2.15), kind="graph",
        alt="A falls smoothly from 1 to 0.72 in 40 seconds. Below the curve stands one line for every 1,000 steps that the method needs. There are 57 lines, and at the end they stand a little closer than at the beginning.")
def for_nothing(c):
    page(c, FULL, 2.15)
    a = Axes(c, (1.3, 2.35, 12.4, 4.75), (0, 40), (0.6, 1.0), marks((0, 10, 20, 30, 40)), marks((0.6, 0.8, 1.0), 1), "", "A")
    t = np.concatenate([[0], np.geomspace(1e-6, 1, 80), np.linspace(1.1, 40, 390)])
    y = THREE.run(ONE, t)
    a.line(t, y[:, 0], color=SUB_A, width=2.0)
    half = np.array([speeds(v)[0] / 2 if m else 0.02 for m, v in enumerate(y)])
    done = np.concatenate([[0], np.cumsum((half[1:] + half[:-1]) / 2 * np.diff(t))])
    assert 57000 < done[-1] < 57300, done[-1]
    for n in range(1, 58):
        x = a(float(np.interp(1000 * n, done, t)), 0.6)[0]
        c.segment((x, 1.0), (x, 1.5), color=BAD, width=1.1)
    c.text((6.85, 0.45), "\\strut one line for every 1,000 steps of the longest safe length; time in s above", size=FINE, color=BAD)


@figure("f5-08-when-it-breaks", size=(FULL, 1.95), kind="graph",
        alt="Four runs with steps of one length on an axis of time from 0 to 40 seconds. With 0.01 seconds the run breaks at once, at 0.04 seconds. With 0.001 it breaks at 9.4 seconds, with 0.0007 at 27 seconds, and with 0.0005 it arrives at 40 seconds.")
def when_it_breaks(c):
    page(c, FULL, 1.95)
    a = Axes(c, (3.2, 1.1, 11.6, 4.5), (0, 40), (0, 1), marks((0, 10, 20, 30, 40)), (), "time in s", "")
    say(c, 0.2, 4.6, "step in s", size=FINE, color=RAW)
    for k, h in enumerate((0.01, 0.001, 0.0007, 0.0005)):
        y = 4.05 - 0.75 * k
        t, _ = plain(h, 40)
        end = t[-1]
        good = end > 39.9
        color = GOOD if good else BAD
        say(c, 0.9, y, f"{h:g}")
        c.segment((3.2, y), (a(end, 0)[0], y), color=color, width=3.0)
        if good:
            say(c, 11.75, y, "arrives", color=GOOD, size=FINE)
        else:
            x = a(end, 0)[0]
            cross(c, x, y, 0.15)
            say(c, x + 0.3, y, ("0.04 s", "about 9.4 s", "about 27 s")[k], color=BAD, size=FINE)


@figure("f5-08-check-storm", size=(FULL, 2.0), kind="graph",
        alt="For the check. The amount above the calm line against the number of the step. The points are 1, minus 0.6, 0.36, minus 0.22, 0.13 and minus 0.08.")
def check_storm(c):
    page(c, FULL, 2.0)
    a = Axes(c, (3.0, 1.2, 10.0, 4.5), (0, 5.4), (-1, 1.1), marks(range(6)), marks((-1, -0.5, 0, 0.5, 1), 1), "number of the step", "above the calm line")
    p = a(0, 0)
    c.segment(p, (10.0, p[1]), color=RAW, width=0.9, dash="dashed")
    y = [(-0.6) ** m for m in range(6)]
    c.path([a(m, v) for m, v in enumerate(y)], color=CHOSEN, width=1.6)
    for m, v in enumerate(y):
        a.dot(m, v, CHOSEN)
        if m < 4:
            q = a(m, v)
            c.text((q[0] + 0.5, q[1] + (0.12 if v > 0 else -0.12)), "\\strut " + (num(v, 1) if m < 2 else num(v, 2)), size=FINE)
