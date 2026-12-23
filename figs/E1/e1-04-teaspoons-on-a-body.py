"""E1, Chapter 4, fig:sun-spoons. The cream for a whole grown body, in teaspoons, by the text of the EU and by the NHS."""

from _e1_04 import lines, page, say, spoon
from _e1_12 import person

from chb.figlib import FULL, figure

SKIN_CM2 = 18000                              # 1.8 square metres
assert 2 * SKIN_CM2 / 1000 == 36 and 36 / 6 == 6


@figure("e1-04-teaspoons-on-a-body", size=(FULL, 2.6), kind="drawing",
        alt="A person beside two rows of teaspoons with cream. The European text of 2006 gives six teaspoons, about 36 grams, for the whole body of an average adult. The NHS gives six to eight teaspoons.")
def spoons(c):
    page(c, FULL, 2.6)
    person(c, (1.6, 0.3), 0.75)
    lines(c, 3.1, 5.55, ("EU, 2006: 6 teaspoons, about 36 g, for the body of an average adult",), pos="right")
    for k in range(6):
        spoon(c, (3.55 + 1.2 * k, 4.7), 0.5)
    lines(c, 3.1, 3.4, ("NHS, 2026: 6 to 8 teaspoons for the entire body",), pos="right")
    for k in range(8):
        spoon(c, (3.55 + 1.2 * k, 2.55), 0.5, "#FBE7B5" if k < 6 else "white")
    lines(c, 3.1, 1.2, ("1.8 square metres of skin, with 2 mg on each square centimetre:", "18,000 times 2 mg is 36 g."), pos="right", colour="accent")
