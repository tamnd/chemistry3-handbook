"""T4, Chapter 1, Section 5. A patent as a bargain between an inventor and the public."""

from _t4_01 import FULL, GREY, MASS, RIGHT, ROUND, arrow, figure, page, panel, paper, person, words

H = 2.95


@figure("t4-01-patent-as-a-trade", size=(FULL, H), kind="drawing",
        alt="On the left an inventor, on the right the public, drawn as four people. An arrow from the inventor to the public carries a written page: how it works, for everybody to read. An arrow back says: nobody else may do it, in one country. Below runs a line of time of at least twenty years. On its right end, after the last day, an arrow goes down to the words: the text is still there, and anybody may do it.")
def way(c):
    page(c, FULL, H)
    panel(c, 0.1, 3.0, 2.8, 7.3, "the inventor")
    person(c, 1.45, 3.4, 2.6, MASS)
    panel(c, 9.6, 3.0, 13.35, 7.3, "the public")
    for k, x in enumerate((10.2, 11.05, 11.9, 12.75)):
        person(c, x, 3.4 + 0.25 * (k % 2), 2.2, (RIGHT, GREY, ROUND, MASS)[k])
    arrow(c, [(3.0, 5.7), (9.4, 5.7)], colour=RIGHT, width=2.0)
    paper(c, 4.2, 6.45, 1.2)
    words(c, 5.0, 6.4, ["how it works,", "written for everybody to read"], pos="right", colour=RIGHT)
    arrow(c, [(9.4, 4.5), (3.0, 4.5)], colour=ROUND, width=2.0)
    words(c, 6.2, 3.75, ["nobody else may do it,", "in one country and for some years"], colour=ROUND)
    c.path([(0.6, 1.7), (13.1, 1.7)], arrow="->", width=1.1)
    for x in (1.45, 9.0):
        c.segment((x, 1.55), (x, 1.85), width=1.2)
    c.segment((1.45, 1.7), (9.0, 1.7), color=ROUND, width=4.0)
    words(c, 5.2, 2.1, "at least 20 years", colour=ROUND)
    words(c, 1.45, 1.2, ["the day on which", "it is asked for"], pos="center")
    words(c, 8.4, 1.2, ["the last", "day"])
    arrow(c, [(9.7, 1.6), (9.7, 0.55)], colour=RIGHT, width=2.4)
    words(c, 9.95, 0.95, ["the text is still there,", "and anybody may do it"], pos="right", colour=RIGHT)
