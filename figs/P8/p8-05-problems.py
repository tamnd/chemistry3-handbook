"""P8, Chapter 5: the graphs of the problems. All points in them are invented."""

from _p8_seats import (
    FULL,
    GREY,
    INK,
    PRICE,
    PULL,
    Plot,
    ball,
    figure,
    lines,
    np,
    page,
    solid,
    way,
    words,
)


@figure("p8-05-problem-read-a-line", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="A plot of p over n against p with seven points on a straight line. The line begins at 0.1 on the upright axis and reaches 0.9 at a pressure of 4 bar.")
def read_a_line(c):
    """P8, Chapter 5, fig:sts-problem-line."""
    page(c, FULL, 2.5)
    f = Plot(c, (1.4, 1.1, 9.6, 5.5), (0, 4.4), (0, 1.0))
    f.axes(xticks=(0, 1, 2, 3, 4), yticks=(0, 0.2, 0.4, 0.6, 0.8, 1), xlabel="pressure $p$, bar", ylabel="$p/n$, bar g/mmol")
    for v in (0.2, 0.4, 0.6, 0.8, 1.0):
        f.level(v, color="#E5E7EB", width=0.7, dash="solid")
    f.curve(lambda u: 0.1 + 0.2 * u, color=PRICE, width=1.6)
    u = np.array([0.25, 0.75, 1.25, 2.0, 2.75, 3.4, 4.0])
    f.dots(u, 0.1 + 0.2 * u + np.array([0.004, -0.006, 0.005, 0.002, -0.006, 0.005, -0.001]), r=2.2, color=INK)
    lines(c, 10.1, 4.6, ["one solid, one gas,", "one temperature", "(invented points)"], color=GREY)


@figure("p8-05-problem-two-kinds", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Uptake against pressure with nine invented points. The uptake jumps to nearly 3 millimoles per gram below 0.3 bar. Then it climbs slowly to 7 at 8 bar.")
def two_kinds(c):
    """P8, Chapter 5, fig:sts-problem-two."""
    page(c, FULL, 2.5)
    f = Plot(c, (1.0, 1.1, 9.6, 5.5), (0, 8.4), (0, 8))
    f.axes(xticks=(0, 1, 2, 3, 4, 5, 6, 7, 8), yticks=(0, 2, 4, 6, 8), xlabel="pressure $p$, bar", ylabel="uptake $n$, mmol/g")
    p = np.array([0.01, 0.05, 0.1, 0.2, 0.5, 1, 2, 4, 8])
    n = 3 * 40 * p / (1 + 40 * p) + 6 * 0.25 * p / (1 + 0.25 * p)
    f.level(3, color=PULL, width=1.0)
    f.dots(p, n, r=2.3, color=INK)
    words(c, 9.9, f.at(0, 3)[1], "a first guess: 3 mmol/g", pos="right", color=PULL)
    lines(c, 9.9, 5.0, ["one solid,", "invented points"], color=GREY)


@figure("p8-05-problem-split", size=(FULL, 2.0), aspect="auto", kind="mechanism",
        alt="A molecule of two atoms comes down to a row of seats. Beside it, the same molecule has split, and its two atoms sit on two seats next to each other.")
def split(c):
    """P8, Chapter 5, fig:sts-problem-split."""
    page(c, FULL, 2.0)
    for k, x in enumerate((0.6, 7.6)):
        s = solid(c, x, x + 5.0, 1.7, 7, 0.28, depth=0.7)
        if k == 0:
            mid = (s[3][0] + s[4][0]) / 2
            c.segment((mid - 0.26, 4.1), (mid + 0.26, 4.1), color=INK, width=2.2)
            ball(c, mid - 0.3, 4.1, 0.26, sits=False)
            ball(c, mid + 0.3, 4.1, 0.26, sits=False)
            way(c, (mid, 3.65), (mid, 2.4), color=INK, width=1.5)
            ball(c, *s[0], 0.28)
        else:
            for i in (0, 3, 4):
                ball(c, *s[i], 0.28)
        words(c, x + 2.5, 0.5, ("two empty seats, side by side", "one atom on each of them")[k])
    way(c, (6.0, 2.2), (7.2, 2.2), color=INK, width=1.8)


@figure("p8-05-problem-three-rests", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Three small plots of what is left over after a fit, each against the pressure. In A the points jump above and below zero with no order. In B they form a smile. In C they "
            "lie near zero up to 6 bar and then fall away with each point.")
def three_rests(c):
    """P8, Chapter 5, fig:sts-problem-rests."""
    page(c, FULL, 2.4)
    u = np.arange(0.5, 10.1, 0.75)
    jump = np.array([0.12, -0.2, 0.05, 0.22, -0.12, -0.06, 0.18, -0.24, 0.1, 0.02, -0.15, 0.2, -0.08])
    sets = (jump, 0.055 * (u - 5) ** 2 - 0.42 + 0.25 * jump, 0.35 * jump - 0.22 * np.clip(u - 6.2, 0, None))
    for k, d in enumerate(sets):
        x = 0.9 + 4.45 * k
        f = Plot(c, (x, 1.1, x + 3.5, 5.1), (0, 10.5), (-1.0, 1.0))
        f.axes(xticks=(0, 5, 10), yticks=(-1, 0, 1), xlabel="pressure, bar", ylabel="", zero=True)
        f.dots(u, d, r=1.9, color=INK)
        words(c, x + 1.8, 5.75, "\\textbf{" + "ABC"[k] + "}")
