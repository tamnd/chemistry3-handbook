"""B3, Chapter 10, fig:swi-check-part. Three cells, each with one broken part, before and after a second DNA with whole parts. A: the place; B: the repressor; C: the pocket."""

from _b3 import note, page
from _b3_01 import cell, panel, words
from _b3_10 import DNA, GREY, tint
from chb.figlib import FULL, figure

CELLS = (("A", (1, 1), (1, 1)), ("B", (1, 1), (0, 1)), ("C", (0, 0), (0, 0)))


@figure("b3-10-check-which-part", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="Bars of product for three cells, without and with milk sugar, first with one DNA and then with two. Cell A: much in all four cases. Cell B: much and much with one DNA, little and much with two. Cell C: little in all four cases.")
def which_part(c):
    page(c, FULL, 2.6)
    for k, (name, one, two) in enumerate(CELLS):
        x = 0.15 + 4.45 * k
        panel(c, x, 0.95, x + 4.25, 6.45, GREY, 0.97)
        words(c, x + 2.12, 6.05, "cell " + name)
        for j, (title, pair) in enumerate((("first DNA", one), ("both DNA", two))):
            u = x + 0.3 + 2.0 * j
            c.segment((u, 2.3), (u + 1.7, 2.3), color="#4B5563", width=0.9)
            for i, much in enumerate(pair):
                h = 2.6 if much else 0.16
                v = u + 0.2 + 0.75 * i
                c.polygon([(v, 2.3), (v + 0.5, 2.3), (v + 0.5, 2.3 + h), (v, 2.3 + h)], fill=tint(DNA, 0.35 if i else 0.75), color=DNA, width=0.8)
                words(c, v + 0.25, 1.95, "+" if i else "$-$")
            words(c, u + 0.85, 5.4, title)
        words(c, x + 2.12, 1.4, "milk sugar")
    words(c, 0.15, 0.4, "height: product of the first operon", "right", "mutedtext")
    note(c, 13.4, 0.4)
