"""P10, Chapter 3: mothers, daughters and the staircase of uranium. All curves come from the equations of the chapter, for invented numbers where the caption
says so."""

from _p10_clk import ALPHA, BACK, BETA, DAUGHTER, FILL, FULL, GREY, INK, MARK, MOTHER, PALE, STABLE, WATER, Plot, comma, daughter, figure, left, lines, math, np, page, rect, tint, way, words
from _staircase import small_map, stairs


@figure("p10-03-two-steps-in-numbers", size=(FULL, 3.5), aspect="auto", kind="graph",
        alt="Eleven strips, one for each round from 0 to 10. Each has three parts for mothers, daughters and stable atoms, together 60. The part of the daughters is 10.0 in round 1, 13.3 in round 2, longest with 13.6 in round 3, and 4.8 in round 10.")
def rounds(c):
    """P10, Chapter 3, fig:clk-two-steps-numbers."""
    page(c, FULL, 3.5)
    x0, unit = 1.7, 11.5 / 60
    m, d, s = 60.0, 0.0, 0.0
    for x, name, color in ((3.5, "mothers", MOTHER), (7.0, "daughters", DAUGHTER), (10.7, "stable atoms", STABLE)):
        rect(c, x - 0.45, 8.35, x - 0.15, 8.65, color=color, fill=tint(color, 0.45))
        words(c, x, 8.5, name, pos="right")
    words(c, 0.1, 8.5, "round", pos="right")
    for k in range(11):
        y = 7.5 - 0.7 * k
        words(c, 0.75, y, str(k), pos="center")
        x = x0
        for v, color in ((m, MOTHER), (d, DAUGHTER), (s, STABLE)):
            if v > 0:
                rect(c, x, y - 0.26, x + v * unit, y + 0.26, color=color, fill=tint(color, 0.7 if color != DAUGHTER else 0.45), width=0.9)
                words(c, x + v * unit / 2, y, f"{v:.1f}", size="footnotesize")
            x += v * unit
        m, d, s = m * 5 / 6, d / 2 + m / 6, s + d / 2


def tub(c, x0, x1, y0, y1, level, color):
    rect(c, x0 + 0.05, y0, x1 - 0.05, level, color=None, fill=tint(color, 0.6), layer=BACK)
    c.path([(x0 - 0.15, y1), (x0, y1), (x0, y0), (x1, y0), (x1, y1), (x1 + 0.15, y1)], color="#4B5563", width=2.4)


@figure("p10-03-bath-with-two-drains", size=(FULL, 3.1), aspect="auto", kind="mechanism",
        alt="Two tubs one above the other. The upper one is marked N 1 and has no tap. A stream lambda 1 N 1 falls from it into the lower one, marked N 2. From that one a stream lambda 2 N 2 leaves through a drain in the floor.")
def bath(c):
    """P10, Chapter 3, fig:clk-bath."""
    page(c, FULL, 3.1)
    tub(c, 1.6, 5.6, 5.1, 7.3, 6.7, MOTHER)
    tub(c, 4.4, 8.4, 1.9, 4.1, 2.95, DAUGHTER)
    rect(c, 4.95, 2.97, 5.2, 5.1, color=None, fill=tint(MOTHER, 0.35), layer=FILL)
    rect(c, 7.5, 0.3, 7.75, 1.9, color=None, fill=tint(DAUGHTER, 0.35), layer=FILL)
    c.label((3.5, 5.85), r"N_1", pos="center", size="large")
    c.label((6.6, 2.42), r"N_2", pos="center", size="large")
    way(c, (5.45, 4.95), (5.45, 4.3), color=MOTHER, width=1.8)
    way(c, (8.0, 1.6), (8.0, 0.7), color=DAUGHTER, width=1.8)
    c.label((5.95, 4.6), r"\lambda_1 N_1", pos="right", color=MOTHER)
    c.label((8.25, 1.15), r"\lambda_2 N_2", pos="right", color=DAUGHTER)
    lines(c, 6.3, 6.6, ("mothers: the tap is closed,", "the level can fall and not rise"))
    lines(c, 8.95, 3.3, ("daughters: the level", "rises while more", "comes than goes"))


def pair(c, frame, h1, h2, end, start, step, ylabel, xlabel="time, hours", stable=True, yticks=(0, 250, 500, 750, 1000)):
    f = Plot(c, frame, (0, end), (0, start))
    f.axes(xticks=range(0, end + 1, step), yticks=yticks, xlabel=xlabel, ylabel=ylabel, fy=comma)
    f.curve(lambda t: start * left(t, h1), color=MOTHER, width=2.2)
    f.curve(lambda t: start * daughter(t, h1, h2), color=DAUGHTER, width=2.2)
    if stable:
        f.curve(lambda t: start * (1 - left(t, h1) - daughter(t, h1, h2)), color=STABLE, width=1.8, dash="dashed")
    return f


@figure("p10-03-daughter-rises-and-falls", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Three curves over 24 hours. The mothers fall from 1000 to 500 at 6 hours and 62 at 24. The daughters rise from 0 to a top of 250 at 6 hours and fall to 59. The stable atoms rise to 879.")
def rises(c):
    """P10, Chapter 3, fig:clk-daughter-curve. The moving form is interactive/daughter-rises-and-falls."""
    page(c, FULL, 3.0)
    f = pair(c, (1.4, 1.3, 13.1, 6.8), 6, 3, 24, 1000, 3, "number of atoms")
    f.upright(6, 0, 250)
    c.circle(f.at(6, 250), 0.08, color=DAUGHTER, fill=DAUGHTER, layer=MARK)
    f.text(3.1, 790, "mothers, half-life 6 h", color=MOTHER, pos="right")
    f.text(6.6, 110, "daughters, half-life 3 h", color=DAUGHTER, pos="right")
    f.text(15.5, 625, "stable atoms", color=STABLE, pos="right")


@figure("p10-03-check-top-of-the-daughter", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two curves over 24 hours. The mother falls from 1000 to 500 at 8 hours. The daughter rises from 0 to a top, marked P, at 5.3 hours with 157 atoms, and then falls slowly.")
def check_top(c):
    """P10, Chapter 3, fig:clk-check-top."""
    page(c, FULL, 2.7)
    f = pair(c, (1.4, 1.3, 13.1, 6.0), 8, 2, 24, 1000, 4, "number of atoms", stable=False)
    top = math.log(4) / (math.log(2) * (1 / 2 - 1 / 8))
    y = 1000 * float(daughter(top, 8, 2))
    c.circle(f.at(top, y), 0.08, color=DAUGHTER, fill=DAUGHTER, layer=MARK)
    f.text(top, y + 75, "\\textbf{P}")
    f.text(5.2, 720, "mother", color=MOTHER, pos="right")
    f.text(11.3, 60, "daughter", color=DAUGHTER, pos="center")


@figure("p10-03-uranium-staircase", size=(FULL, 3.6), aspect="auto", kind="map",
        alt="Fifteen discs with their mass numbers on a map with neutrons to the right and protons upward. From uranium-238 at the upper right eight yellow alpha steps and six blue beta steps lead down to lead-206 at the lower left. A small map of all nuclides has a red frame at the upper end of the band.")
def staircase(c):
    """P10, Chapter 3, fig:clk-staircase. The moving form is interactive/uranium-staircase."""
    page(c, FULL, 3.6)
    stairs(c, (1.2, 1.1, 13.4, 8.7))
    words(c, 7.3, 0.35, "number of neutrons")
    words(c, 0.1, 8.95, "protons", pos="right")
    small_map(c, (9.7, 1.75, 13.1, 4.0))
    words(c, 11.4, 4.3, "all nuclides", color=GREY)
    way(c, (2.0, 7.9), (2.9, 7.9), color=ALPHA, width=1.8)
    words(c, 3.1, 7.9, "alpha: 2 down, 2 to the left", pos="right", color=ALPHA)
    way(c, (2.0, 7.35), (2.9, 7.35), color=BETA, width=1.8)
    words(c, 3.1, 7.35, "beta: 1 up, 1 to the left", pos="right", color=BETA)


@figure("p10-03-narrow-steps-same-flow", size=(FULL, 3.0), aspect="auto", kind="mechanism",
        alt="A river falls over five basins from left to right, with the same stream at each edge. The basins get narrow: uranium-234 with 54,900 atoms, thorium-230 with 16,900, radium-226 with 358, radon-222 with 0.0023 as a slit, and lead-210 with 5.0 a little wider.")
def basins(c):
    """P10, Chapter 3, fig:clk-basins."""
    page(c, FULL, 3.0)
    boxes = ((0.7, 3.9, "U-234", "54,900"), (4.45, 6.95, "Th-230", "16,900"), (7.5, 9.0, "Ra-226", "358"), (10.0, 10.22, "Rn-222", "0.0023"), (11.4, 12.4, "Pb-210", "5.0"))
    stream = 0.17
    y = 6.0
    rect(c, 0.0, y + 0.03, 0.75 + stream, y + 0.03 + stream, color=None, fill=tint(WATER, 0.35), layer=MARK)
    for k, (a, b, name, atoms) in enumerate(boxes):
        c.polygon([(a, y - 1.0), (b, y - 1.0), (b, y), (a, y)], fill=tint(WATER, 0.6), color=None, layer=FILL)
        c.path([(a, y + 0.12), (a, y - 1.0), (b, y - 1.0), (b, y)], color="#8B7E66", width=2.6, layer=MARK)
        below = y - 0.85 if k < 4 else y - 2.3
        nxt = boxes[k + 1][0] if k < 4 else 13.46
        mid = b + 0.12 if k < 4 else 13.3
        if k < 4:
            c.polygon([(b, y), (nxt + 0.05 + stream, y), (nxt + 0.05 + stream, y - stream), (b, y - stream)], fill=tint(WATER, 0.35), color=None, layer=FILL)
            c.polygon([(nxt + 0.05, y), (nxt + 0.05 + stream, y), (nxt + 0.05 + stream, below), (nxt + 0.05, below)], fill=tint(WATER, 0.35), color=None, layer=FILL)
        else:
            c.polygon([(b, y), (mid, y), (mid, y - stream), (b, y - stream)], fill=tint(WATER, 0.35), color=None, layer=FILL)
        words(c, (a + b) / 2, y - 1.42, name, color=GREY)
        words(c, (a + b) / 2, y - 1.92, atoms)
        y -= 0.75
    words(c, 4.7, 7.0, "the same stream at each edge", pos="right", color=WATER)
    words(c, 0.7, 0.45, "atoms for each billion atoms of uranium-238, widths not to scale", pos="right", color="mutedtext")


@figure("p10-03-radon-grows-in", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two curves over 30 days. One rises from 0 to one half at 3.8 days and 0.99 at 25 days. The other falls from 1 to one half at 3.8 days and 0.01 at 25 days. They cross at one half.")
def grows(c):
    """P10, Chapter 3, fig:clk-radon-grows."""
    page(c, FULL, 2.8)
    h = 3.8222
    f = Plot(c, (1.4, 1.3, 13.1, 6.3), (0, 30), (0, 1))
    f.axes(xticks=range(0, 31, 5), yticks=(0, 0.25, 0.5, 0.75, 1), xlabel="time, days", ylabel="radon-222, as a share of the balance")
    f.level(1, color=PALE)
    f.curve(lambda t: 1 - left(t, h), color=DAUGHTER, width=2.2)
    f.curve(lambda t: left(t, h), color=MOTHER, width=2.2)
    f.upright(h, 0, 0.5)
    f.upright(25.4, 0, 0.99)
    f.text(9.5, 0.7, "shut in with its radium", color=DAUGHTER, pos="right")
    f.text(9.5, 0.27, "cut off from its radium", color=MOTHER, pos="right")
    f.text(h + 0.35, 0.06, "3.8 days", pos="right")
    f.text(25.1, 0.12, "25 days", pos="left")


@figure("p10-03-check-in-step-or-not", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Two graphs of activities. Pair A over 16 days: the mother is a level line at 1, and the daughter rises from 0 to one half at 2 days and to nearly 1 at 14 days. Pair B over 60 hours: the mother falls to one half at 24 hours, and the daughter rises, crosses her at 10 hours and falls a little above her.")
def in_step(c):
    """P10, Chapter 3, fig:clk-in-step."""
    page(c, FULL, 2.8)
    f = Plot(c, (1.0, 1.3, 6.2, 5.7), (0, 16), (0, 1.1))
    f.axes(xticks=range(0, 17, 4), yticks=(0, 0.5, 1), xlabel="time, days", ylabel="activity")
    f.level(1, color=MOTHER, width=2.0, dash="solid")
    f.curve(lambda t: 1 - left(t, 2), color=DAUGHTER, width=2.0)
    f.text(1.0, 1.07, "mother", color=MOTHER, pos="right")
    f.text(4.6, 0.6, "daughter", color=DAUGHTER, pos="right")
    g = Plot(c, (7.9, 1.3, 13.1, 5.7), (0, 60), (0, 1.1))
    g.axes(xticks=range(0, 61, 12), yticks=(0, 0.5, 1), xlabel="time, hours", ylabel="activity")
    g.curve(lambda t: left(t, 24), color=MOTHER, width=2.0)
    g.curve(lambda t: 8 * daughter(t, 24, 3), color=DAUGHTER, width=2.0)
    g.text(3.6, 1.0, "mother", color=MOTHER, pos="right")
    g.text(22, 0.7, "daughter", color=DAUGHTER, pos="right")
    words(c, 3.6, 6.7, "\\textbf{pair A}")
    words(c, 10.5, 6.7, "\\textbf{pair B}")


