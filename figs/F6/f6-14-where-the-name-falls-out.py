"""F6, Chapter 14, fig:wim-where-falls. Five people of the volume at the four doors. The moving figure is interactive/where-the-name-falls-out."""

from _f6_14 import DOORS, FULL, GREY, SOFT, bold, figure, mark, page, say

PEOPLE = (("The Laborant of Boyle, before 1673", "full", "gone", "gone"), ("Mrs Fulhame, 1794", "full", "full", "part"), ("Agnes Pockels, 1882", "full", "full", "part"),
          ("Stefanie Horovitz, 1914", "full", "full", "part"), ("Alice Ball, 1916", "full", "gone", "part"))


@figure("f6-14-where-the-name-falls-out", size=(FULL, 1.75), aspect="auto", kind="graph",
        alt="A table with five people and four doors. The Laborant of Boyle: work yes, print and citation missing. Fulhame, Pockels and Horovitz: work and print yes, citation sometimes or late. Ball: work yes, print missing, citation late. The schoolbook has a question mark for all five.")
def falls(c):
    page(c, FULL, 1.75)
    xs = (6.7, 8.5, 10.3, 12.2)
    for x, d in zip(xs, DOORS, strict=True):
        say(c, x, 4.1, bold(d))
    for k, (name, *states) in enumerate(PEOPLE):
        y = 3.55 - 0.55 * k
        c.segment((0.3, y - 0.275), (13.1, y - 0.275), color=SOFT, width=0.6)
        say(c, 0.4, y, name, pos="right")
        for x, s in zip(xs, [*states, "open"], strict=True):
            mark(c, x, y, s)
    for x, s, words in ((0.6, "full", "it stands in a source"), (5.0, "part", "only sometimes, or late"), (9.7, "gone", "missing")):
        mark(c, x, 0.35, s)
        say(c, x + 0.3, 0.35, words, pos="right", color=GREY)
