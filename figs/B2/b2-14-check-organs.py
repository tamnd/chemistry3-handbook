"""B2, Chapter 14, check organs."""

from _b2_09 import table
from _b2_14 import page

from chb.figlib import FULL, figure

H = 2.0


@figure("b2-14-check-organs", size=(FULL, H), kind="drawing",
        alt="A table with five lines, red blood cell, brain, muscle, fat tissue, liver, and four columns, mitochondria, a large store of glycogen, makes ketone bodies, gives glucose to the blood. Eleven fields are filled, and nine have a question mark.")
def f(c):
    page(c, FULL, H)
    rows = [["organ", ["mito-", "chondria"], ["large store", "of glycogen"], ["makes ketone", "bodies"], ["gives glucose", "to the blood"]],
            ["red blood cell", "no", "no", "?", "no"], ["brain", "yes", "?", "no", "?"], ["muscle", "?", "yes", "no", "?"], ["fat tissue", "yes", "?", "no", "?"],
            ["liver", "?", "yes", "?", "yes"]]
    table(c, 0.4, 4.95, [3.0, 2.2, 2.5, 2.5, 2.5], rows, row=0.72)
