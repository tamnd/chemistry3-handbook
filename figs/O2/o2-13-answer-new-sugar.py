"""O2, Chapter 13, fig:sug-answer-new. Allolactose: the β bond goes from carbon 1 of galactose to carbon 6 of glucose."""

from _o2_13 import BETA, CENTRE, OUT, door, page, pair, say

from chb.figlib import FULL, figure

H = 2.3


@figure("o2-13-answer-new-sugar", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two rings. At the left galactose, with its oxygen atom at carbon 1 pointing up. From this oxygen atom a bond goes to the CH2 group of glucose at the right. Glucose has an OH at carbon 1 with an open lock.")
def answer(c):
    page(c, FULL, H)
    a, b, o = pair(c, 5.4, 3.2, "allolactose", 1.12, ink=OUT, numbers=True, right={"colours": {1: BETA}})
    door(c, a, True, dx=0.42, dy=-0.15)
    door(c, b, False, dx=0.62)
    say(c, 3.9, 0.4, "galactose, held at carbon 1", OUT)
    say(c, b.o[0] + 1.6, 0.4, "glucose, held at carbon 6", CENTRE)
