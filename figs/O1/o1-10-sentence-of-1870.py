"""O1, Chapter 10, fig:alk-sentence. A line of time from the sentence to the reason."""

from _o1_10 import GREY, HIGH, LOW, RIGHT, page, tint, words

from chb.figlib import FULL, figure

H = 2.35
EVENTS = [(1870, ["Markovnikov:", "a sentence,", "no electrons"], LOW), (1897, ["the electron", "is found"], GREY),
          (1922, ["Rafsky: one product,", "and gas tubes", "that do not fit"], HIGH), (1933, ["why the gas", "tubes do not fit"], HIGH)]


def at(year):
    return 1.5 + (year - 1870) * 7.9 / 63


@figure("o1-10-sentence-of-1870", size=(FULL, H), kind="story",
        alt="A line of time. 1870: Markovnikov, a sentence, and nobody knows electrons. 1897: the electron is found. 1922: Rafsky finds one product, and gas tubes that do not "
            "fit. 1933: the reason why the gas tubes do not fit. At the end, a box: the pair and the better cation give the reason.")
def sentence(c):
    page(c, FULL, H)
    y = 2.85
    c.path([(0.3, y), (10.6, y)], width=0.9, arrow="->")
    for k, (year, lines, colour) in enumerate(EVENTS):
        x, up = at(year), k % 2 == 0
        c.circle((x, y), 0.1, fill=colour, color=colour, width=0.6)
        for j, t in enumerate([str(year), *lines]):
            words(c, x, y + 0.45 + 0.42 * (len(lines) - j) if up else y - 0.5 - 0.42 * j, t, colour if j == 0 else "ink")
    c.rounded_rect(10.75, y - 1.15, 13.4, y + 1.15, 0.12, color=RIGHT, width=1.0, fill=tint(RIGHT, 0.9))
    for j, t in enumerate(["the reason:", "a pair goes out,", "and the better", "cation is left"]):
        words(c, 12.07, y + 0.66 - 0.44 * j, t)
