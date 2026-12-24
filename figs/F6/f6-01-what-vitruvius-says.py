"""F6, Chapter 1, fig:fcm-vitruvius. The list of Vitruvius beside the content of the crystal."""

from _f6_01 import FULL, GREY, SLIP, SOURCE, card, figure, page, say

LEFT = (("sand", 4.75), ("natron, a salt", 3.75), ("filings of copper", 2.75))
RIGHT = (("silicon and oxygen", 4.75), ("copper", 2.75), ("calcium", 1.4))


@figure("f6-01-what-vitruvius-says", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="Left the list of Vitruvius: sand, natron, filings of copper. Right the crystal: silicon and oxygen, copper, calcium. Sand is joined with silicon and oxygen, copper with copper. "
            "Natron helps the sand to melt and is not in the crystal. Calcium has no partner on the left.")
def vitruvius(c):
    page(c, FULL, 2.45)
    say(c, 2.75, 5.75, "Vitruvius names", color=SOURCE)
    say(c, 10.7, 5.75, "the crystal has", color="ink")
    for words, y in LEFT:
        card(c, 0.6, y - 0.33, 4.9, y + 0.33, SOURCE, 0.92)
        say(c, 2.75, y, words)
    for words, y in RIGHT:
        odd = words == "calcium"
        card(c, 8.55, y - 0.33, 12.85, y + 0.33, SLIP if odd else GREY, 0.88 if odd else 0.94, width=1.6 if odd else 0.8)
        say(c, 10.7, y, words, color=SLIP if odd else "ink")
    for y in (4.75, 2.75):
        c.path([(5.05, y), (8.4, y)], color="ink", width=1.4, arrow="->")
    c.path([(5.05, 3.75), (6.6, 3.75), (6.6, 4.62)], color=GREY, width=1.2, arrow="->", dash="dashed")
    say(c, 6.75, 3.85, ["helps the sand", "to melt"], pos="right", color=GREY)
    c.path([(6.9, 1.4), (8.4, 1.4)], color=SLIP, width=1.4, arrow="->", dash="dashed")
    say(c, 6.6, 1.4, "?", size="Large", color=SLIP)
    card(c, 0.6, 1.07, 4.9, 1.73, SLIP, 0.99, width=1.0, dash="dashed")
    say(c, 2.75, 1.4, "nothing", color=SLIP)
    say(c, 6.75, 0.35, "from the sand itself, when it is from a beach with shells?", color=GREY)
