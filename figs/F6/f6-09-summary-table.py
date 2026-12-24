"""F6, Chapter 9, fig:crd-summary. The way from the balance to the find in five steps."""

from _f6_09 import CREAM, FULL, GREY, SLIP, SOURCE, box, figure, page, say

STEPS = (("weigh", ["how much oxygen", "goes with 1 g"], ["which oxide", "is pure enough"], ["impure sample"]),
         ("multiply", ["the equivalent,", "for In 37.8"], ["the valence,", "2 or 3?"], ["a whole factor,", "75.6 for 113.4"]),
         ("lay", ["weight and", "behaviour"], ["who is a friend,", "which fact yields"], ["the wrong fact", "yields, as with Te"]),
         ("leave a gap", ["a place that", "nobody fits"], ["gap, or just", "room?"], ["a gap without", "an element"]),
         ("foretell", ["four neighbours"], ["a number and", "a band"], ["a bad neighbour", "in the sum"]))


@figure("f6-09-summary-table", size=(FULL, 2.55), aspect="auto", kind="story",
        alt="Five steps in a row with arrows: weigh, multiply, lay, leave a gap, foretell. Under each step there are three lines of words: what comes in, what a person decides, and what can go wrong. For example, multiply: the equivalent, for indium 37.8; the valence, 2 or 3; a whole factor, 75.6 for 113.4.")
def steps(c):
    page(c, FULL, 2.55)
    w, d = 2.32, 2.76
    for k, (name, comes, decides, wrong) in enumerate(STEPS):
        x = 0.05 + d * k
        box(c, x, 5.55, x + w, 6.3, "ink", CREAM, 1.2)
        say(c, x + w / 2, 5.92, rf"\textbf{{{name}}}", size="small")
        if k < 4:
            c.arrow((x + w + 0.04, 5.92), (x + d - 0.04, 5.92), width=1.6)
        for y, words, colour in ((4.55, comes, "ink"), (2.8, decides, SOURCE), (1.05, wrong, SLIP)):
            say(c, x, y, words, pos="right", color=colour)
    for y, title in ((5.1, "what comes in"), (3.35, "what a person decides"), (1.6, "what can go wrong")):
        say(c, 0.05, y, title, pos="right", color=GREY)
        c.segment((4.0, y), (0.05 + 4 * d + w, y), color=GREY, width=0.6)
