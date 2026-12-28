"""E4, Chapter 13: the figures of the problems (a store that runs dry, limestone and silicate on their way to the sea, an invented core, a planet without plates, a late brake) and the picture of the summary."""

# names
from _e4_lng import (AIR, AIR_AND_SEA, BACK, BIO, BLUE, CALC, CARBON, CLAY, COAL, FILL, FULL, GIVE, GREY, LINE, MAIN, MARK, MELT, PLAG, W, WRONG, atom, card, curve, dot, figure, mark, page,
                     panel, plot, rect, ring, says, shell, tint, words)
# end

import math
import random

TIME = AIR_AND_SEA / GIVE                              # years in which the flow of the model empties air and sea
assert round(TIME, -3) == 530000


def to(c, a, b, colour, width=1.2):
    c.path([a, b], arrow="->", color=colour, width=width, layer=MARK)


@figure("e4-13-problem-the-sea-runs-dry", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The carbon in air and sea against the time after the inflow stops, for three constant outflows. With 0.0106 billion tonnes a year the line hardly falls in 600 thousand years. With 0.0738 it reaches zero after 530 thousand years, and with 0.1 after 391 thousand.")
def dry(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.9, 1.6, 9.6, 5.9), (0, 600), (0, 40), (0, 200, 400, 600), (0, 10, 20, 30, 40), "thousand years without volcanoes", "carbon in air and sea, thousand billion tonnes", grid=True)
    for f, colour, y in ((0.0106, BIO, 32.8), (GIVE, CALC, 8.5), (0.1, WRONG, None)):
        end = min(600, AIR_AND_SEA / f / 1000)
        c.segment(at(0, AIR_AND_SEA / 1000), at(end, AIR_AND_SEA / 1000 - f * end), color=colour, width=2.0)
        if end < 600:
            mark(c, *at(end, 0), colour=colour)
    words(c, 9.75, at(0, 32.8)[1], "0.0106 a year", pos="right", colour=BIO, gap=0)
    words(c, at(395, 0)[0], at(0, 13.5)[1], "0.0738 a year", pos="right", colour=CALC, gap=0)
    words(c, *[p + d for p, d in zip(at(180, 21), (-0.15, -0.35))], "0.1 a year", pos="left", colour=WRONG, gap=0)
    words(c, 9.75, 6.1, ["billion tonnes", "of carbon"], pos="right", colour="mutedtext", gap=0)
    says(c, W - 0.2, 0.33, "computed: constant flow out, nothing in")


@figure("e4-13-problem-limestone-on-land", size=(FULL, 3.0), aspect="auto", kind="particles",
        alt="Two rows with three stations each, the hill, the river and the sea. Upper row, limestone: one atom of carbon from the stone and one from the air meet on the hill, both go down the river, and in the sea one of them goes into a shell and one goes back to the air. Lower row, silicate: two atoms from the air go in on the hill, and river and sea have question marks.")
def land(c):
    page(c, FULL, 3.0)
    w, gap, x0 = 3.2, 0.55, 2.0
    X = [x0 + k * (w + gap) for k in range(3)]
    for x, n in zip(X, ("the hill", "the river", "the sea")):
        words(c, x + w / 2, 7.15, n)
    air = lambda x, y: atom(c, x, y, 0.16)  # noqa: E731
    stone = lambda x, y: c.circle((x, y), 0.16, fill="#ffffff", color=CALC, width=2.2, layer=MARK)  # noqa: E731
    for y, name, colour in ((4.3, "limestone", CALC), (1.35, "silicate", CLAY)):
        words(c, 0.95, y + 1.2, name)
        for k, x in enumerate(X):
            panel(c, x, y, x + w, y + 2.45)
            if k:
                to(c, (x - gap + 0.06, y + 1.2), (x - 0.06, y + 1.2), colour=GREY, width=1.8)
        c.path([(X[0] + 0.1, y + 0.1), (X[0] + 1.1, y + 1.25), (X[0] + 2.1, y + 1.25), (X[0] + w - 0.1, y + 0.1)], closed=True, color=colour, width=1.0, fill=tint(colour, 0.7), layer=MAIN)
    y = 4.3
    stone(X[0] + 1.6, y + 0.7)
    air(X[0] + 1.6, y + 2.05)
    to(c, (X[0] + 1.6, y + 1.85), (X[0] + 1.6, y + 1.32), colour=COAL, width=1.2)
    c.path([(X[1] + 0.15 + 2.9 * u / 24, y + 0.85 + 0.1 * math.sin(u)) for u in range(25)], color=BLUE, width=1.6)
    c.path([(X[1] + 0.15 + 2.9 * u / 24, y + 1.65 + 0.1 * math.sin(u)) for u in range(25)], color=BLUE, width=1.6)
    stone(X[1] + 1.2, y + 1.25)
    air(X[1] + 2.0, y + 1.25)
    rect(c, X[2] + 0.1, y + 0.1, X[2] + w - 0.1, y + 1.35, colour=None, width=0, fill=tint(BLUE, 0.85), layer=BACK)
    shell(c, X[2] + 0.95, y + 0.6, 0.42)
    stone(X[2] + 0.95, y + 0.68)
    air(X[2] + 2.2, y + 2.05)
    to(c, (X[2] + 2.2, y + 0.7), (X[2] + 2.2, y + 1.82), colour=COAL, width=1.2)
    y = 1.35
    for d in (-0.35, 0.35):
        air(X[0] + 1.6 + d, y + 2.05)
        to(c, (X[0] + 1.6 + d, y + 1.85), (X[0] + 1.6 + d, y + 1.32), colour=COAL, width=1.2)
    for x in X[1:]:
        words(c, x + w / 2, y + 1.2, "?")
    atom(c, 0.5, 0.75, 0.16)
    words(c, 0.75, 0.75, "carbon from the air", pos="right", gap=0)
    stone(4.9, 0.75)
    words(c, 5.15, 0.75, "carbon from the stone", pos="right", gap=0)
    says(c, W - 0.2, 0.3, "drawn: one formula unit each")


@figure("e4-13-problem-a-core", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="An invented drill core that lies on its side, 100 metres long. The left end is the top and 100 million years old, the right end is 110 million years old. Most of it is white chalk. A black band one metre thick lies at 40 metres, and a thin grey layer of volcanic ash at 75 metres.")
def core(c):
    page(c, FULL, 2.9)
    x0, x1, y0, y1 = 0.9, 12.4, 3.3, 4.9
    at = lambda m: x0 + (x1 - x0) * m / 100  # noqa: E731
    rect(c, x0, y0, x1, y1, colour=LINE, width=1.2, fill="#FAFAF5", layer=MAIN)
    chance = random.Random(13)
    for _ in range(110):
        m, v = chance.uniform(1, 99), chance.random()
        c.circle((at(m), y0 + 0.15 + 1.3 * v), 0.03, fill="#C9C9BE", color="#C9C9BE", width=0.3, layer=MAIN)
    rect(c, at(39.5), y0, at(40.5), y1, colour=COAL, width=0.6, fill=COAL, layer=MARK)
    rect(c, at(74.8), y0, at(75.2), y1, colour="#8A8F98", width=0.6, fill="#8A8F98", layer=MARK)
    for m, lines in ((18, ["white chalk"]), (40, ["black band,", "one metre"]), (75, ["grey layer,", "volcanic ash"])):
        words(c, at(m), 5.95, lines, line=0.45)
        to(c, (at(m), 5.4 if len(lines) == 2 else 5.65), (at(m), y1 + 0.06), colour=GREY, width=1.0)
    for m in range(0, 101, 20):
        c.segment((at(m), y0 - 0.14), (at(m), y0), width=0.8)
        words(c, at(m), y0 - 0.4, str(m))
    words(c, at(50), 2.4, "metres below the top of the core", colour="mutedtext")
    words(c, x0 - 0.3, 1.55, ["100 million", "years old"], pos="right", gap=0, line=0.45)
    words(c, x1 + 0.3, 1.55, ["110 million", "years old"], pos="left", gap=0, line=0.45)
    says(c, W - 0.2, 0.33, "invented core")


def left(n, t):
    """What is left of the store, over its old size, t years after the inflow stops, with a brake of strength n."""
    if n == 0:
        return max(0.0, 1 - t / TIME)
    return math.exp(-t / TIME) if n == 1 else (1 + (n - 1) * t / TIME) ** (-1 / (n - 1))


assert round(left(5, 3.75 * TIME), 6) == 0.5 and round(left(5, 3e6), 3) == 0.454


@figure("e4-13-problem-planet-without-plates", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The carbon in air and sea of a planet without volcanoes, as a part of the old store, against the time up to three million years. Without a brake it is gone after half a million years. With strength 1 it falls to a half after 0.37 million years. With strength 5 it falls to a half after 2 million years and is still at 45 percent after three.")
def planet(c):
    page(c, FULL, 2.7)
    at = plot(c, (1.6, 1.6, 9.8, 5.9), (0, 3), (0, 100), (0, 1, 2, 3), (0, 50, 100), "million years after the last volcano", "part of the old store, percent", grid=True)
    for n, colour, k in ((1, PLAG, 80), (5, WRONG, 80)):
        curve(c, at, lambda t, n=n: 100 * left(n, 1e6 * t), 0, 3, colour=colour, width=2.2, n=k)
    c.path([at(0, 100), at(TIME / 1e6, 0)], color=GREY, width=2.0)
    words(c, 9.95, at(0, 45)[1], "strength 5", pos="right", colour=WRONG, gap=0)
    words(c, *[p + d for p, d in zip(at(1.02, 100 * left(1, 1.02e6)), (0.12, 0.3))], "strength 1", pos="right", colour=PLAG, gap=0)
    words(c, *at(0.54, 8.5), "no brake", pos="right", colour=GREY, gap=0)
    says(c, W - 0.2, 0.33, "computed: nothing comes back from the rock")


def late(k, steps=12):
    """The surplus after each step, if the brake takes half of the surplus that was there k steps before."""
    x = [100.0]
    for i in range(steps):
        x.append(x[-1] - (0.5 * x[i - k] if i >= k else 0))
    return x


assert late(1)[:7] == [100, 100, 50, 0, -25, -25, -12.5] and late(3)[8] == -125


@figure("e4-13-problem-a-late-brake", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="The surplus after each of 12 steps, from minus 150 to 150. A brake that acts at once halves the surplus at each step. A brake that is one step late falls below zero after three steps, to minus 25, and comes back.")
def delay(c):
    page(c, FULL, 2.8)
    at = plot(c, (1.7, 1.6, 9.9, 6.2), (0, 12), (-150, 150), (0, 2, 4, 6, 8, 10, 12), (-150, -100, -50, 0, 50, 100, 150), "steps", "surplus", grid=True, ytick=lambda v: f"${v:g}$")
    c.segment(at(0, 0), at(12, 0), color=LINE, width=1.4)
    for k, colour in ((0, CALC), (1, WRONG)):
        P = [at(i, v) for i, v in enumerate(late(k))]
        c.path(P, color=colour, width=1.2)
        for q in P:
            mark(c, *q, colour=colour)
    words(c, *[p + d for p, d in zip(at(2, 50), (0.2, 0.25))], "one step late", pos="right", colour=WRONG, gap=0)
    words(c, *at(0.4, -24), "at once", pos="right", colour=CALC, gap=0)
    words(c, 10.1, 4.6, ["Draw the brake", "that is two", "steps late, and", "the one that is", "three late."], pos="right", gap=0, line=0.45, colour="mutedtext")
    says(c, W - 0.2, 0.33, "computed from an invented rule")


@figure("e4-13-summary-slow-wheel", size=(FULL, 3.2), aspect="auto", kind="drawing",
        alt="The slow wheel in one picture. Air and sea hold 39,120 billion tonnes of carbon. Rain, rivers and shells bring carbon into stone, which holds 75 million. Down with the plates go 0.04 to 0.11 a year. Heat and water free the gas, and volcanoes and cracks bring up 0.02 to 0.11. In the middle stands the brake, with its time of 100,000 years. Beside it people bring in 10.3 a year.")
def summary(c):
    page(c, FULL, 3.2)
    card(c, 4.5, 6.1, 8.8, 7.5, ["air and sea", r"\textbf{39,120}"], colour=BLUE, line=0.5)
    card(c, 9.1, 3.3, 12.9, 4.7, ["stone", r"\textbf{75,000,000}"], colour=CALC, line=0.5)
    card(c, 4.5, 0.85, 8.8, 2.05, ["hot depth", "water frees the gas"], colour=WRONG, line=0.5)
    card(c, 0.4, 3.3, 4.2, 4.7, ["volcanoes, cracks,", "springs"], colour=MELT, line=0.5)
    card(c, 9.9, 6.3, 12.9, 7.3, [r"people: \textbf{10.3}"], colour=COAL)
    to(c, (9.82, 6.8), (8.9, 6.8), colour=COAL, width=5.0)
    for a, b in (((8.1, 6.0), (10.2, 4.8)), ((10.6, 3.2), (8.9, 1.6)), ((4.4, 1.6), (2.7, 3.2)), ((2.9, 4.8), (5.1, 6.0))):
        to(c, a, b, colour=GREY, width=1.8)
    words(c, 9.6, 5.55, "rain, rivers, shells", pos="right", gap=0)
    words(c, 10.1, 2.25, ["with the plates:", "0.04 to 0.11"], pos="right", gap=0, line=0.45)
    words(c, 3.2, 2.25, ["0.02 to 0.11"], pos="left", gap=0)
    card(c, 4.75, 3.2, 8.55, 4.8, ["the brake: warmer,", "so more weathering;", "100,000 years"], colour=BIO, line=0.45, share=0.92)
    words(c, 0.4, 7.1, ["billion tonnes of", "carbon; flows for", "one year"], pos="right", gap=0, line=0.45, colour="mutedtext")
    says(c, W - 0.2, 0.33, "drawn from the numbers in the text")
