"""P10, Chapter 3: the two sheets of the labs, the three jars of a problem and the picture of the summary. The jars after six hours are drawn by chance with
a fixed seed."""

from _p10_clk import DAUGHTER, FULL, GREY, INK, MOTHER, PALE, Plot, card, die, field, figure, left, np, page, some_gone, way, words
from _staircase import stairs


def circles(c, x0, y1, columns, n, step=0.655, r=0.28):
    """Numbered circles, row by row."""
    for k in range(n):
        x, y = x0 + step * (k % columns), y1 - step * (k // columns)
        c.circle((x, y), r, color=INK, fill="white", width=0.9)
        words(c, x, y, str(k + 1), size="footnotesize", color="#4B5563")


def counts(c, x0, y1, names, first, cell=1.02, wide=2.1):
    """A line for the number of the round and one empty line for each name. `first` is what stands in round 0."""
    x1 = x0 + wide + 11 * cell
    for k, name in enumerate(("round", *names)):
        y = y1 - 0.62 * k
        c.segment((x0, y - 0.31), (x1, y - 0.31), color=GREY, width=0.8)
        words(c, x0 + 0.05, y, name, pos="right")
        for j in range(11):
            if k == 0:
                words(c, x0 + wide + cell * (j + 0.5), y, str(j))
            elif j == 0:
                words(c, x0 + wide + cell * 0.5, y, first[k - 1])
    c.segment((x0, y1 + 0.31), (x1, y1 + 0.31), color=GREY, width=0.8)
    low = y1 - 0.62 * len(names) - 0.31
    for j in range(12):
        x = x0 + wide + cell * j
        c.segment((x, low), (x, y1 + 0.31), color=GREY, width=0.8)


@figure("p10-03-sheet-of-atoms", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A sheet with a hundred circles in five rows of twenty, with the numbers 1 to 100. Below is a table with the rounds 0 to 10 and an empty line for the number of open circles, with 100 in round 0.")
def sheet_atoms(c):
    """P10, Chapter 3, fig:clk-sheet-of-atoms."""
    page(c, FULL, 2.6)
    circles(c, 0.5, 6.1, 20, 100)
    counts(c, 0.1, 1.55, ("still open",), ("100",))


@figure("p10-03-sheet-of-two-steps", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A sheet with sixty numbered circles in four rows of fifteen. At the right three examples: an empty circle is a mother, a circle with the letter D a daughter, a crossed circle is out. Below is a table for the rounds 0 to 10 with three lines, and 60, 0 and 0 in round 0.")
def sheet_two(c):
    """P10, Chapter 3, fig:clk-sheet-two-steps."""
    page(c, FULL, 3.0)
    circles(c, 0.5, 7.0, 15, 60)
    for k, name in enumerate(("mother", "daughter", "stable, out")):
        x, y = 10.9, 6.9 - 0.85 * k
        c.circle((x, y), 0.28, color=INK, fill="white", width=0.9)
        if k == 1:
            words(c, x, y, "\\textbf{D}", color=DAUGHTER)
        if k == 2:
            c.segment((x - 0.27, y - 0.27), (x + 0.27, y + 0.27), color=INK, width=1.8)
            c.segment((x - 0.27, y + 0.27), (x + 0.27, y - 0.27), color=INK, width=1.8)
        words(c, x + 0.5, y, name, pos="right")
    counts(c, 0.1, 3.1, ("mothers", "daughters", "crossed out"), ("60", "0", "0"))


@figure("p10-03-problem-three-jars", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Left three jars P, Q and R, each with 64 atoms at the start. After six hours P has 32, Q has 8 and R has 57. Right three falling curves from 64 over 24 hours: curve 1 falls to 40, curve 2 to 4, and curve 3 is near 0 after 14 hours.")
def three_jars(c):
    """P10, Chapter 3, fig:clk-problem-jars."""
    page(c, FULL, 3.1)
    for k, (name, now) in enumerate((("P", 32), ("Q", 8), ("R", 57))):
        x = 0.2 + 2.35 * k
        words(c, x + 1.0, 7.55, "\\textbf{" + name + "}")
        for y1, states in ((6.75, ["mother"] * 64), (3.25, some_gone(64, 64 - now, 31 + k))):
            card(c, x, y1 - 1.91, x + 2.1, y1 + 0.27, color="#7A93A8")
            field(c, x + 0.21, y1, 8, 0.24, states, 0.092)
    words(c, 3.55, 4.35, "at the start: 64 in each jar")
    words(c, 3.55, 0.85, "after six hours")
    f = Plot(c, (8.5, 1.45, 13.2, 6.75), (0, 24), (0, 64))
    for y in (16, 32, 48, 64):
        f.level(y, color="#ECEEF1", width=0.6, dash="solid")
    f.axes(xticks=range(0, 25, 6), yticks=(0, 16, 32, 48, 64), xlabel="time, hours", ylabel="atoms that are left")
    for name, h, x, y in (("1", 36, 18, 50), ("2", 6, 8.2, 29), ("3", 2, 2.4, 15)):
        f.curve(lambda t, h=h: 64 * left(t, h), color=INK, width=1.9)
        f.text(x, y, "\\textbf{" + name + "}")


@figure("p10-03-summary-one-chance", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="Four cards with arrows between them. A die with one pip stands for one chance, lambda. A falling curve stands for the number N. Clicks on a line stand for the activity, lambda times N. A small staircase of discs stands for the chain, in which the activities are equal.")
def summary(c):
    """P10, Chapter 3, fig:clk-summary."""
    page(c, FULL, 2.2)
    for k, (head, sign) in enumerate((("one chance", r"\lambda"), ("many atoms", r"N=N_0\,\mathrm{e}^{-\lambda t}"), ("an activity", r"\mathcal{A}=\lambda N"), ("a long chain", r"\lambda_1N_1=\lambda_2N_2"))):
        x = 0.1 + 3.42 * k
        card(c, x, 0.3, x + 2.98, 5.35, color=PALE)
        words(c, x + 1.49, 4.9, head)
        c.label((x + 1.49, 0.85), sign, pos="center")
        if k < 3:
            way(c, (x + 3.02, 2.8), (x + 3.38, 2.8), color=GREY)
    die(c, 1.59, 2.8, 1, 1.5, color="#BE123C", fill="#F8E7EC")
    c.segment((3.85, 1.7), (6.25, 1.7), color=INK, width=0.9)
    c.segment((3.85, 1.7), (3.85, 4.1), color=INK, width=0.9)
    u = np.linspace(0, 2.4, 80)
    c.path([(3.85 + q, 1.7 + 2.2 * 0.5 ** (q / 0.8)) for q in u], color=MOTHER, width=2.0)
    c.segment((7.2, 2.3), (9.7, 2.3), color=GREY, width=0.9)
    for t in (7.3, 7.42, 7.5, 7.68, 7.75, 7.98, 8.1, 8.35, 8.62, 9.0, 9.55):
        c.segment((t, 2.3), (t, 3.4), color=MOTHER, width=1.4)
    stairs(c, (10.45, 1.6, 13.25, 4.4), r=0.075, axes=False)


