"""T3, Chapter 12, fig:gwr-look-here-first. From a rule to a buyer in four boxes, with what can go wrong at each arrow."""

from _t3 import GREY, MASS, ROUND, WRONG, box, cross, link, page, words
from _t3_12 import SULFUR

from chb.figlib import FULL, figure


@figure("t3-12-look-here-first", size=(FULL, 2.1), kind="drawing",
        alt="Four boxes in a row with arrows: a rule stops a substance, a substitute takes its place, a claim tells about it, a "
            "buyer reads it. Under the three arrows stand three faults: the rule knows only its list, the substitute has the old "
            "harm or a new one, the claim has a hole.")
def views(c):
    page(c, FULL, 2.1)
    B = []
    for x, lines, ink in ((1.65, ["a rule stops", "a substance"], MASS), (5.05, ["a substitute", "takes its place"], SULFUR), (8.45, ["a claim tells", "about it"], ROUND), (11.85, ["a buyer", "reads it"], GREY)):
        B.append(box(c, x, 4.3, 2.55, 1.3, lines, ink, strong=True))
    for k, lines in enumerate((["the rule knows", "only its list"], ["the old harm,", "or a new one"], ["the claim", "has a hole"])):
        link(c, B[k], B[k + 1], gap=0.08, width=1.4)
        x = 3.35 + 3.4 * k
        c.segment((x, 3.95), (x, 2.75), color=WRONG, width=0.9, dash="dotted")
        cross(c, x, 2.45, 0.18)
        words(c, x, 1.65, lines, colour=WRONG)
    words(c, 0.4, 0.55, "At each arrow you can ask one question.", pos="right", colour="mutedtext")
