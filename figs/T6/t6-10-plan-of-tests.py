"""T6, Chapter 10, section 5. The order of the tests on one card."""

# names
from _t6 import LINE, page, says, tint, words
from _t6_10 import FILM, PORE, REACT, part

from chb.figlib import FULL, figure
# end

H = 3.6


@figure("t6-10-plan-of-tests", size=(FULL, H), kind="drawing",
        alt="A card with three steps from top to bottom. Step 1: more flow at the same time. If the rate changes, the film has a part: take a faster stream and test again. Step 2: smaller grains. If the rate changes, the pores have a part: take smaller grains and test again. Step 3: other temperatures. The slope is now the barrier of the reaction.")
def way(c):
    page(c, FULL, H)
    for k, (head, sub, side) in enumerate((("1  Flow", "more flow, same time", ["It changes: the film has a part.", "Faster stream, and test again."]), ("2  Size", "smaller grains", ["It changes: the pores have a part.", "Smaller grains, and test again."]), ("3  Temperature", "three or more", ["The slope belongs", "to the reaction."]))):
        y = 6.5 - 2.35 * k
        colour = (FILM, PORE, REACT)[k]
        c.rounded_rect(0.8, y, 5.4, y + 1.6, 0.18, fill=tint(colour, 0.86), color=colour, width=1.6)
        words(c, 3.1, y + 1.08, head)
        words(c, 3.1, y + 0.5, sub, colour="mutedtext")
        c.arrow((5.5, y + 0.8), (7.1, y + 0.8), color=colour, width=1.6)
        words(c, 7.35, y + 0.8, side, pos="right")
        if k < 2:
            c.arrow((3.1, y - 0.06), (3.1, y - 0.68), color=LINE, width=1.6)
            words(c, 3.35, y - 0.37, "it stays", pos="right")
    says(c, 13.35, 0.5, "model")
