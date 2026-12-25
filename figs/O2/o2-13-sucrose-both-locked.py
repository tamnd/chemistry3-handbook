"""O2, Chapter 13, fig:sug-sucrose. Sucrose as two flat rings: the oxygen atom in the middle holds carbon 1 of glucose and carbon 2 of fructose."""

from _o2_13 import OUT, door, page, pair, say

from chb.figlib import FULL, figure

H = 2.1


@figure("o2-13-sucrose-both-locked", size=(FULL, H), aspect="auto", kind="structure",
        alt="Sucrose. At the left a ring of six, glucose, at the right a ring of five, fructose. A brown oxygen atom below joins carbon 1 of glucose with carbon 2 of fructose. A closed lock stands beside each of these two carbon atoms.")
def sucrose(c):
    page(c, FULL, H)
    a, b, o = pair(c, 4.83, 3.15, "sucrose", 1.15, 1.6, OUT, numbers=True)
    door(c, a, True, dx=0.4, dy=0.12)
    door(c, b, True, dx=0.4, dy=0.12)
    say(c, 4.6, 0.4, "glucose, held at carbon 1")
    say(c, b.o[0] + 0.3, 0.4, "fructose, held at carbon 2")
