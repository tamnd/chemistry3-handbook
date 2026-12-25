"""B3, Chapter 1, fig:tfp-still-possible. Which suspects are left after each test: o is open, d is out with a doubt, x is out, n is needed. The moving figure is interactive/what-was-still-possible."""

from _b3 import DNA, EDGE, GREY, page, tint
from _b3_01 import words
from chb.figlib import FULL, figure

NAMES = ("protein", "RNA", "sugars", "fat", "DNA", "a trace")
STEPS = (("at the start", "oooooo"), ("enzymes for protein", "dooooo"), ("enzyme for RNA", "dxoooo"), ("search for sugars and fat", "dxddoo"),
         ("extract that cuts DNA", "dxddno"), ("pure enzyme, 1948", "xxxxno"))


@figure("b3-01-what-was-still-possible", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A table with six suspects and six steps. After each test one or two boxes become pale or get a broken edge. In the last row DNA stands in a strong box, a trace of something else is still open, and all others are pale.")
def what_was_still_possible(c):
    page(c, FULL, 2.6)
    for j, (test, state) in enumerate(STEPS):
        y = 5.95 - 1.03 * j
        words(c, 0.2, y, test, "right")
        if j:
            c.arrow((4.5, y + 0.8), (4.5, y + 0.25), color=GREY, width=0.8)
        for k, (name, s) in enumerate(zip(NAMES, state, strict=True)):
            x = 5.0 + 1.42 * k
            fill = {"o": "#E8EEF6", "d": "white", "x": "white", "n": tint(DNA, 0.7)}[s]
            edge = {"o": EDGE, "d": GREY, "x": "#D5D9DE", "n": DNA}[s]
            c.path([(x, y - 0.36), (x + 1.32, y - 0.36), (x + 1.32, y + 0.36), (x, y + 0.36)], closed=True, fill=fill, color=edge, width=2.0 if s == "n" else 0.9, dash="dashed" if s == "d" else "solid")
            words(c, x + 0.66, y, name, colour="#B6BCC4" if s == "x" else "mutedtext" if s == "d" else "ink")
