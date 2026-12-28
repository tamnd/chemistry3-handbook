"""T6, Chapter 7, section 1, check question. Four sentences, and which clock do they speak of?"""

from _t6 import page, panel, rect, words
from _t6_07 import FULL, figure

H = 2.3
TEXT = ("The pool holds 300 m³, and 50 m³ run through it in an hour.",
        "This leaf was in the pool for two days.",
        "The water of the pool stays for six hours on average.",
        "A drop of dye came out of the pool after four minutes.")


@figure("t6-07-check-which-clock", size=(FULL, H), kind="drawing",
        alt="Four sentences with an empty box each. 1: the pool holds 300 cubic metres, and 50 run through it in an hour. 2: this leaf was in the pool for two days. 3: the water of the pool stays for six hours on average. 4: a drop of dye came out of the pool after four minutes.")
def way(c):
    page(c, FULL, H)
    for k, t in enumerate(TEXT):
        y = 4.65 - 1.25 * k
        panel(c, 0.2, y - 0.5, 13.25, y + 0.5)
        words(c, 0.65, y, str(k + 1), gap=0)
        words(c, 1.15, y, t, pos="right", gap=0)
        rect(c, 11.35, y - 0.3, 12.95, y + 0.3, width=1.0, fill="#ffffff")
        words(c, 12.15, y, "?")
