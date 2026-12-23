"""F5, Chapter 4: the plot with seven faults, wrong ideas, the newspaper of the problems, and the summary."""

import numpy as np
from _f5_04 import (
    BAD, CHOSEN, FINE, GOOD, LOST, PAPER, RAW, STRUT, YELLOW, Axes, box, card, fade, marks, oxygen, page, tick,
)

from chb.figlib import FULL, figure


@figure("f5-04-bad-plot-from-the-drawer", size=(FULL, 2.7), kind="graph",
        alt="A bad plot, made for this book. A thick yellow line rises from the lower left to the upper right. The axis on the left has the numbers minus 400 at the bottom, minus 600 and minus 800 at the top, and only the word O2. "
            "The axis below has the ticks 2005, 2012.3 and 2019.6. Little lines without a word stand on the curve, and there are no points.")
def bad(c):
    page(c, FULL, 2.7)
    data = [(y, v) for y, _, v in oxygen() if y >= 2005]
    a = Axes(c, (2.4, 1.0, 11.4, 5.9), (2005, 2026), (-300, -900), [(2005, "2005"), (2012.3, "2012.3"), (2019.6, "2019.6")], marks((-400, -600, -800)), "", r"O\textsubscript{2}")
    a.line(data, color=YELLOW, width=4.5)
    for k, (y, v) in enumerate(data):
        if k % 4 == 2:
            a.whisker(y, v - 28, v + 28, color=RAW)


@figure("f5-04-repaired-plot", size=(FULL, 2.9), kind="graph",
        alt="The repaired plot. 35 filled points, the yearly means from 1991 to 2025, fall from minus 109 to minus 846 per meg, a little faster in the later years. The axis on the left says change of O2/N2 in per meg and goes from minus 900 to 0, the axis below has the years 1990, 1995 and so on.")
def repaired(c):
    page(c, FULL, 2.9)
    a = Axes(c, (2.4, 1.2, 11.8, 6.4), (1990, 2026), (-900, 0), [(v, str(v)) for v in range(1990, 2026, 5)], marks(range(-800, 1, 200)), "year", r"change of O\textsubscript{2}/N\textsubscript{2}, in per meg")
    for y, months, v in oxygen():
        a.dot(y, v, r=0.075)


FAULTS = (
    ("No quantity and no unit", "is it percent, or what?", "name both at the axis"),
    ("The axis runs upside down", "a fall looks like a rise", "larger numbers up"),
    ("Ticks at 2012.3 and 2019.6", "no year can be read", "ticks each 5 years"),
    ("A line and no points", "what was measured?", "one point for each year"),
    ("Yellow on white paper", "lightness 97 on 100", "a dark colour"),
    ("Little lines with no words", "three meanings are possible", "say it, or leave them out"),
    ("Fourteen years are missing", "1991 to 2004, without a word", "show all, or say why not"),
)


@figure("f5-04-lab-seven-faults", size=(FULL, 2.6), kind="drawing",
        alt="A table with the seven faults of the bad plot. No quantity and no unit. The axis runs upside down. Ticks at 2012.3 and 2019.6. A line and no points. Yellow on white paper. Little lines with no words. Fourteen years are missing. Beside each fault stands what it does and its repair.")
def faults(c):
    page(c, FULL, 2.6)
    x = (0.75, 5.0, 9.35)
    for px, words in zip(x, ("fault", "what it does", "repair")):
        c.text((px, 6.15), STRUT + r"\textbf{" + words + "}", pos="right", gap=0, size=FINE)
    c.segment((0.1, 5.82), (13.1, 5.82), width=0.9)
    for k, parts in enumerate(FAULTS):
        y = 5.4 - 0.8 * k
        if k % 2 == 0:
            box(c, 0.1, y - 0.4, 13.1, y + 0.4, fill="#F1F2F4", color=None)
        c.text((0.4, y), STRUT + str(k + 1), size=FINE, color=RAW)
        for px, words, colour in zip(x, parts, ("ink", BAD, GOOD)):
            c.text((px, y), STRUT + words, pos="right", gap=0, size=FINE, color=colour)


@figure("f5-04-error-plot-is-neutral", size=(FULL, 2.3), kind="graph",
        alt="The same five invented yields, 71, 72, 71, 73 and 74 percent, twice. In a window from 0 to 100 they lie on a flat line under the words: nothing changed. In a window from 70 to 75 they climb steeply under the words: a great step forward.")
def neutral(c):
    page(c, FULL, 2.3)
    values = (71, 72, 71, 73, 74)
    for x0, lo, hi, yt, head in ((1.0, 0, 100, (0, 50, 100), "nothing changed"), (7.8, 70, 75, (70, 72, 74), "a great step forward")):
        a = Axes(c, (x0, 1.15, x0 + 4.7, 4.5), (0, 6), (lo, hi), marks(range(1, 6)), marks(yt), "week", "yield in percent")
        for k, v in enumerate(values):
            a.dot(k + 1, v, open_=True, r=0.09)
        c.text((x0 + 2.35, 5.45), STRUT + head, color=LOST)


def smooth(x, y, at):
    """The smooth line of many drawing programs: pieces of third degree without a bend at the joints and at the ends."""
    x, y = np.array(x, float), np.array(y, float)
    n, h = len(x), np.diff(x)
    m, r = np.eye(n), np.zeros(n)
    for i in range(1, n - 1):
        m[i, i - 1:i + 2] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        r[i] = 6 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1])
    s = np.linalg.solve(m, r)
    i = np.clip(np.searchsorted(x, at) - 1, 0, n - 2)
    a, b = (x[i + 1] - at) / h[i], (at - x[i]) / h[i]
    return a * y[i] + b * y[i + 1] + ((a**3 - a) * s[i] + (b**3 - b) * s[i + 1]) * h[i] ** 2 / 6


@figure("f5-04-error-r-looks-good", size=(FULL, 2.3), kind="graph",
        alt="Six invented readings of a dye that fades, twice. On the left a smooth line goes through every point, and it has two hills and two valleys that nobody measured. On the right the computed curve of a steady fading passes near the points and has no hill.")
def looks_good(c):
    page(c, FULL, 2.3)
    x, y = (5, 14, 20, 33, 45, 58), (0.208, 0.160, 0.170, 0.118, 0.121, 0.079)
    at = np.linspace(5, 58, 160)
    curve = smooth(x, y, at)
    turns = int(np.sum(np.diff(np.sign(np.diff(curve))) != 0))
    assert turns == 4, turns
    assert all(abs(fade(p) - q) < 0.02 for p, q in zip(x, y))
    for x0, points, head, colour in ((1.0, list(zip(at, curve)), "a smooth line through all", LOST), (7.8, [(t, fade(t)) for t in range(5, 59)], "a curve with a reason", CHOSEN)):
        a = Axes(c, (x0, 1.15, x0 + 4.7, 4.5), (0, 60), (0, 0.24), marks((0, 20, 40, 60)), marks((0, 0.1, 0.2), 1), "time in s", "absorbance")
        a.line(points, color=colour)
        for p, q in zip(x, y):
            a.dot(p, q, open_=True, r=0.09)
        c.text((x0 + 2.35, 5.45), STRUT + head, color=colour)


RIVER = ((1995, 24.1), (2005, 24.2), (2015, 24.5), (2020, 24.6), (2022, 24.8), (2023, 24.9))


@figure("f5-04-problem-newspaper", size=(FULL, 2.4), kind="graph",
        alt="An invented picture from a newspaper with the headline: Our river, nitrate climbs and climbs. Six bars of equal distance for the years 1995, 2005, 2015, 2020, 2022 and 2023 grow from a short stump to nine times its height. The axis begins at 24 and has no unit.")
def newspaper(c):
    page(c, FULL, 2.4)
    card(c, 1.5, 0.15, 11.7, 5.95, fill=PAPER)
    c.text((6.6, 5.4), STRUT + r"\textbf{Our river: nitrate climbs and climbs!}")
    a = Axes(c, (2.9, 0.95, 11.0, 4.6), (0, 6), (24, 25), (), marks((24, 24.5, 25), 1))
    for k, (year, v) in enumerate(RIVER):
        a.bar(k + 0.5, v, 0.85, LOST)
        c.text((a(k + 0.5, 24)[0], 0.6), STRUT + str(year), size=FINE)


@figure("f5-04-answer-newspaper", size=(FULL, 2.4), kind="graph",
        alt="The six invented values of the river as open rings, each at its true year on an axis from 1990 to 2025. The axis on the left says nitrate in milligram per litre and goes from 0 to 30. The rings rise from 24.1 to 24.9.")
def answer(c):
    page(c, FULL, 2.4)
    a = Axes(c, (2.9, 1.15, 11.0, 5.0), (1990, 2025), (0, 30), [(v, str(v)) for v in range(1990, 2026, 5)], marks((0, 10, 20, 30)), "year", "nitrate in mg/L")
    for year, v in RIVER:
        a.dot(year, v, open_=True, r=0.09)
    c.text((3.4, 1.6), STRUT + "invented", size=FINE, color=RAW, pos="right", gap=0)


@figure("f5-04-summary-plots", size=(FULL, 2.55), kind="drawing",
        alt="A list to read before you send a plot, with eight boxes. Each axis names its quantity and its unit. The ticks are round numbers. Bars begin at zero. Few readings are shown as points. Each little line has words that say what it is. The lines can be told apart in grey. What was left out is said. Somebody else has read it.")
def summary(c):
    page(c, FULL, 2.55)
    left = ("Each axis names quantity and unit.", "The ticks are round numbers.", "Bars begin at zero.", "Few readings are shown as points.")
    right = ("Each little line has its meaning.", "The curves differ in grey.", "What was left out is said.", "A second person has read it.")
    card(c, 0.15, 0.2, 13.05, 6.25, fill=PAPER)
    c.text((6.6, 5.65), STRUT + r"\textbf{Before you send a plot}")
    for x, rows in ((0.75, left), (7.0, right)):
        for k, words in enumerate(rows):
            y = 4.6 - 1.1 * k
            box(c, x, y - 0.2, x + 0.4, y + 0.2, color="ink")
            tick(c, x + 0.19, y, 0.14)
            c.text((x + 0.7, y), STRUT + words, pos="right", gap=0, size=FINE)
