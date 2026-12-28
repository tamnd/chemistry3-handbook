"""E4, Chapter 13, Section 13.5: people and volcanoes by area, who takes a burst back, the clock of two hands, and the check on three sentences."""

# names
from _e4_lng import (AIR, BACK, BLUE, CALC, COAL, FILL, FULL, GREY, LINE, MAIN, MARK, MELT, METAL, PLAG, RIGHT, W, WRONG, arrow, card, figure, grid, mark, page, powers, rect, remains, says, tint,
                     volcano, words)
# end

import math

PEOPLE = 10.3 * 44.009 / 12.011 * 1000                 # million tonnes of carbon dioxide in 2024
assert round(PEOPLE, -2) == 37700


@figure("e4-13-we-and-the-volcanoes", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Squares to scale by area for the carbon dioxide of one year. People: 37,700 million tonnes, a large square. The old highest sum for volcanoes, 540, volcanoes with soils and lakes, 146, and the strongest 91 volcanoes, 39, are small squares beside it.")
def people(c):
    page(c, FULL, 3.0)
    a, x, y = 5.9, 0.6, 0.95
    rect(c, x, y, x + a, y + a, colour=COAL, width=1.2, fill=tint(COAL, 0.7), layer=MAIN)
    words(c, x + a / 2, y + a / 2, ["people, in 2024", "37,700 million tonnes"])
    x += a + 0.6
    for v, name in ((540, ["the highest sum", "that we found: 540"]), (146.1, ["volcanoes, soils", "and lakes: 146"]), (38.7, ["the 91 strongest", "volcanoes: 39"])):
        s = a * math.sqrt(v / PEOPLE)
        yy = {540: 5.4, 146.1: 3.7, 38.7: 2.1}[v]
        rect(c, x + 0.4 - s / 2, yy - s / 2, x + 0.4 + s / 2, yy + s / 2, colour=MELT, width=1.0, fill=tint(MELT, 0.4), layer=MAIN)
        words(c, x + 1.15, yy, name, pos="right", gap=0)
    says(c, W - 0.2, 0.33, "computed: carbon dioxide of one year, by area")


@figure("e4-13-who-takes-it-back", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="The share of a burst of a thousand billion tonnes of carbon that is still in the air, against the time from one year to one million years. 34 percent after 100 years, 16 after 1000, 11 after 10 thousand, 4 after 100 thousand. Above the curve stand the helpers: sea water and plants in the first thousand years, limestone of the sea floor up to ten thousand years, silicate rock after that.")
def back(c):
    page(c, FULL, 3.0)
    box = (1.3, 1.75, 11.9, 6.1)
    x0, y0, x1, y1 = box
    at = lambda u, v: (x0 + (x1 - x0) * math.log10(u) / 6, y0 + (y1 - y0) * v / 50)  # noqa: E731
    for a, b, colour, name in ((0, 3, BLUE, "sea water and plants"), (3, 4, PLAG, ["limestone of", "the sea floor"]), (4, 6, CALC, "silicate rock")):
        rect(c, at(10**a, 0)[0], y0, at(10**b, 0)[0], y1, colour=None, width=0, fill=tint(colour, 0.8), layer=BACK)
        words(c, at(10 ** ((a + b) / 2), 0)[0], y1 - (0.35 if isinstance(name, str) else 0.5), name)
    for p, w in enumerate(("1", "10", "100", "1000", "10,000", "100,000", "1 million")):
        q = at(10**p, 0)
        c.segment((q[0], y0 - 0.08), q, width=0.8)
        words(c, q[0], y0 - 0.32, w)
    for v in (0, 25, 50):
        q = at(1, v)
        c.segment((x0 - 0.08, q[1]), q, width=0.8)
        words(c, x0 - 0.1, q[1], str(v), pos="left", gap=1.5)
    c.path([(x0, y0), (x1 + 0.3, y0)], arrow="->", width=1.0)
    c.path([(x0, y0), (x0, y1 + 0.3)], arrow="->", width=1.0)
    words(c, x0 - 0.25, y1 + 0.58, "part that is still in the air, percent", pos="right", colour="mutedtext")
    words(c, x0 + 3.2, y0 - 0.8, "years after the burst", colour="mutedtext")
    c.path([at(10 ** (k / 40), 100 * remains(10 ** (k / 40))) for k in range(201)], color=WRONG, width=2.4)
    c.path([at(10 ** (k / 40), 100 * remains(10 ** (k / 40))) for k in range(200, 241)], color=WRONG, width=1.6, dash="dashed")
    for t, w in ((100, r"34\%"), (1000, r"16\%"), (1e4, r"11\%"), (1e5, r"4\%")):
        q = at(t, 100 * remains(t))
        assert w.startswith(str(round(100 * remains(t))))
        mark(c, *q, colour=WRONG)
        words(c, q[0] + 0.15, q[1] + 0.33, w, pos="right", gap=0)
    says(c, W - 0.2, 0.33, "model, for 1000 billion tonnes of carbon")


FAST, SLOW = 70.0, 1e5


@figure("e4-13-clock-of-two-hands", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A clock with two hands after 1000 years. The fast hand goes round once in 70 years and has made 14 rounds. The slow hand goes round once in 100,000 years and stands one hundredth of a round from the top.")
def clock(c):
    page(c, FULL, 2.8)
    x, y, r = 3.6, 3.75, 2.75
    c.circle((x, y), r, fill="#ffffff", color=LINE, width=2.0, layer=FILL)
    for k in range(60):
        a = math.radians(6 * k)
        s = 0.25 if k % 5 == 0 else 0.12
        c.segment((x + (r - s) * math.sin(a), y + (r - s) * math.cos(a)), (x + (r - 0.04) * math.sin(a), y + (r - 0.04) * math.cos(a)), color=LINE, width=1.2 if k % 5 == 0 else 0.7)
    for T, share, colour, w in ((FAST, 0.85, WRONG, 2.4), (SLOW, 0.6, CALC, 4.0)):
        a = 2 * math.pi * ((1000 / T) % 1)
        c.segment((x, y), (x + share * r * math.sin(a), y + share * r * math.cos(a)), color=colour, width=w)
    c.circle((x, y), 0.12, fill=LINE, color=LINE, width=0.5, layer=MARK)
    assert int(1000 / FAST) == 14 and 1000 / SLOW == 0.01
    words(c, 7.2, 6.2, "after 1000 years", pos="right", gap=0)
    card(c, 7.2, 3.9, W - 0.3, 5.7, ["the hand of people", "one round in 70 years", "14 rounds and a bit"], colour=WRONG, line=0.45)
    card(c, 7.2, 1.7, W - 0.3, 3.5, ["the hand of the rocks", "one round in 100,000 years", "1 hundredth of a round"], colour=CALC, line=0.45)
    says(c, W - 0.2, 0.33, "drawn from the times in the text")


@figure("e4-13-check-volcano-sentence", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Three invented newspaper cuttings. A: volcanoes give less than two percent of what people give. B: people give at least 100 times as much as volcanoes. C: one great eruption gives more than people in a year.")
def sentence(c):
    page(c, FULL, 2.5)
    w = (W - 1.6) / 3
    for k, (n, lines) in enumerate((("A", ["Volcanoes give", "less than two", "percent of what", "people give."]), ("B", ["People give at", "least 100 times", "as much as", "all volcanoes."]), ("C", ["One great eruption", "gives more than", "people in a", "whole year."]))):
        x = 0.4 + k * (w + 0.4)
        zig = [(x + w * i / 12, 1.25 + (0.12 if i % 2 else 0)) for i in range(13)]
        c.path([*zig, (x + w, 5.95), (x, 5.95)], closed=True, color=GREY, width=1.0, fill=tint("#B08968", 0.88), layer=FILL)
        words(c, x + w / 2, 5.5, r"\textbf{" + n + "}")
        c.segment((x + 0.25, 5.15), (x + w - 0.25, 5.15), color=GREY, width=0.8)
        words(c, x + w / 2, 3.4, lines, line=0.6)
    says(c, W - 0.2, 0.4, "invented cuttings")
