"""P7, Chapter 14, fig:abs-one-sentence-four-questions. What to ask of an absolute number."""

from _p7 import page
from _p7_14 import words

from chb.figlib import FULL, figure


@figure("p7-14-one-sentence-four-questions", size=(FULL, 1.8), kind="map",
        alt="A table with four questions and the part of the chapter that helps. Where does the electron wait: the other end. Is the skin of the water inside: skin in or skin out. "
            "Which value stands behind hydrogen, and how sure is it: three steps and a sum. Dry or in water, and with which ions: a solid beside a couple.")
def ask(c):
    page(c, FULL, 1.8)
    words(c, (0.3, 1.0, 9.0), ("", "Ask", "Look at"),
          (("1", "Where does the electron wait?", "The other end"), ("2", "Is the skin of the water inside?", "Skin in or skin out?"),
           ("3", "Which value for hydrogen, and how sure?", "Three steps and a sum"), ("4", "Dry or in water, and with which ions?", "A solid beside a couple")), 4.1, 0.9, 13.2)
