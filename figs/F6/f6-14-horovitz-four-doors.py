"""F6, Chapter 14, fig:wim-horovitz. Two names on the papers, and what became of them in the places that we opened."""

from _f6_14 import FULL, SOFT, bold, figure, mark, page, say

PLACES = (("1914 to 1916", "the head of their three papers", 1), ("1919", "lecture of Richards for the prize of 1914", 0), ("1922", "lecture of Soddy for the prize of 1921", 1), ("1970s", "entry in the great dictionary", 0),
          ("2000", "paper by M. and G. Rayner-Canham", 1))


@figure("f6-14-horovitz-four-doors", size=(FULL, 1.65), aspect="auto", kind="graph",
        alt="Five places and two names. In the papers of 1914 to 1916 both names stand. In the lecture of Richards only Hönigschmid. In the lecture of Soddy both. In the great dictionary only Hönigschmid. In the paper of 2000 both.")
def horovitz(c):
    page(c, FULL, 1.65)
    say(c, 9.4, 3.82, bold("Hönigschmid"))
    say(c, 11.9, 3.82, bold("Horovitz"))
    for k, (year, words, both) in enumerate(PLACES):
        y = 3.2 - 0.6 * k
        c.segment((0.3, y + 0.3), (13.1, y + 0.3), color=SOFT, width=0.6)
        say(c, 0.4, y, year, pos="right")
        say(c, 2.7, y, words, pos="right")
        mark(c, 9.4, y, "full")
        mark(c, 11.9, y, "full" if both else "gone")
