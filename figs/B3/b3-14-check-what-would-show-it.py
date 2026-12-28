"""B3, Chapter 14, chk:cpr-what-would-show-it. Four observations on cards; they are thought out for the question."""

from _b3 import GREY, page
from _b3_01 import lines, panel, words
from chb.figlib import FULL, figure

CARDS = (("A", ("The distance between two repeats", "is the same in the whole row.")), ("B", ("A protein is found that sits", "on the repeats.")),
         ("C", ("All pieces between the repeats", "are found in the cell's own genes.")), ("D", ("A piece with the text of a phage", "is taken out, and this phage", "can attack again.")))


@figure("b3-14-check-what-would-show-it", size=(FULL, 1.9), aspect="auto", kind="drawing",
        alt="Four cards. A: the distance between two repeats is the same in the whole row. B: a protein is found that sits on the repeats. C: all pieces between the repeats are found in the cell's own genes. D: a piece with the text of a phage is taken out, and this phage can attack again.")
def cards(c):
    page(c, FULL, 1.9)
    for k, (name, text) in enumerate(CARDS):
        x, y = 0.15 + 6.65 * (k % 2), 2.5 - 2.3 * (k // 2)
        panel(c, x, y, x + 6.5, y + 2.1, GREY, 0.95)
        words(c, x + 0.45, y + 1.65, name, colour="#0F6868")
        lines(c, x + 3.4, y + 1.05 + 0.21 * (len(text) - 1), text)
