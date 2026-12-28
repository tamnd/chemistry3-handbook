"""P10, Chapter 7, section 2. Three half-lives of carbon-14, and the use of each."""

from _p10_07 import CARBON, GREY, card, page, plot, words

from chb.figlib import FULL, figure

H = 2.35
ROWS = ((5568, 30, "1950", ["the rule for every", "radiocarbon age"], CARBON), (5730, 40, "1960s", ["older books,", "not used here"], GREY), (5700, 30, "today", ["how fast the", "atoms decay"], "#1D4ED8"))


@figure("p10-07-three-half-lives", size=(FULL, H), kind="drawing",
        alt="Three cards. 5,568 years, from 1950, is the rule for every radiocarbon age. 5,730 years, from the 1960s, stands in older books. 5,700 plus or minus 30 years, from today, says how fast the atoms decay. Below, the three values stand with their doubts on one line.")
def draw(c):
    page(c, FULL, H)
    for k, (v, _, when, what, colour) in enumerate(ROWS):
        x = 0.1 + 4.48 * k
        card(c, x, 2.35, x + 4.3, 5.85, None, colour)
        words(c, x + 2.15, 5.4, when, colour="mutedtext")
        words(c, x + 2.15, 4.65, rf"\textbf{{{v:,} years}}", colour=colour)
        words(c, x + 2.15, 3.35, what)
    at = plot(c, (0.9, 0.75, 12.6, 1.0), (5520, 5780), (0, 1), (5550, 5600, 5650, 5700, 5750), (), "", "", tick=lambda v: f"{v:,}", head=False)
    for k, (v, u, _, _, colour) in enumerate(ROWS):
        y = 1.3 + 0.28 * (k == 1)
        c.segment(at(v - u, 0)[:1] + (y,), at(v + u, 0)[:1] + (y,), color=colour, width=1.6)
        c.circle((at(v, 0)[0], y), 0.1, fill=colour, color=colour, width=0.6, layer=4)
