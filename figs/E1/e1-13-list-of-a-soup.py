"""E1, Chapter 13, fig:cla-list-of-a-soup. The list of an invented soup, with numbers and bold words."""

from _e1 import page
from _e1_13 import BACK_SIDE, WARN, front, note
from _e1_label import pack

from chb.figlib import FULL, figure

LIST = ("water, carrots (12 %), potatoes (9 %),", "peas (6 %), onions, cream (from MILK),", "WHEAT flour, salt, CELERY, yeast extract,", "sunflower oil, pepper")


def typed(line):
    for word in ("MILK", "WHEAT", "CELERY"):
        line = line.replace(word, rf"\textbf{{{word.lower()}}}")
    return line.replace(" %", r"\,\%")


@figure("e1-13-list-of-a-soup", size=(FULL, 2.2), kind="drawing",
        alt="Left the front of a vegetable soup with the words carrots, potatoes, peas. Right its list: water, carrots 12 percent, potatoes 9 "
            "percent, peas 6 percent, onions, cream from milk, wheat flour, salt, celery, yeast extract, sunflower oil, pepper. The words milk, wheat "
            "and celery are bold.")
def soup(c):
    page(c, FULL, 2.2)
    front(c, 0.3, 0.9, 3.3, 3.9, "Garden soup", ("carrots", "potatoes, peas"), BACK_SIDE, kind="box")
    ends = pack(c, 5.6, 1.3, 7.5, 3.6, "Garden soup, 400 mL", tuple(typed(t) for t in LIST), BACK_SIDE, marks=(0,))
    c.arrow((3.75, ends[0][0][1]), (5.45, ends[0][0][1]), color=BACK_SIDE, width=1.1)
    note(c, 9.35, 0.85, "bold: often causes an allergy", "center", WARN)
    note(c, 9.35, 0.4, "a number: on the front, so the amount must be given", "center", BACK_SIDE)
