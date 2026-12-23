"""E1, Chapter 14, the figure of exr:day-bad-page. A page with a fault in six of its eight fields."""

from _e1 import page
from _e1_14b import filled

from chb.figlib import WIDE, figure

ROWS = (("Thing", ["one orange of a bag of six, bought on Monday"]), ("Question", ["Is my orange healthy?"]), ("Danger", [""]), ("Method", ["some juice, iodine until it is blue"]),
        ("Table", ["33, 34, one count left out"]), ("Picture", ["cup, syringe and drop, with their names"]), ("Sentence", ["Oranges have 46.27 mg."]), ("Sources", ["the internet"]))


@figure("e1-14-problem-bad-page", size=(WIDE, 2.7), kind="drawing",
        alt="A page. Thing: one orange of a bag of six, bought on Monday. Question: is my orange healthy? Danger: empty. Method: some juice, iodine until it is blue. Table: 33, 34, one count "
            "left out. Picture: cup, syringe and drop, with their names. Sentence: oranges have 46.27 mg. Sources: the internet.")
def bad(c):
    page(c, WIDE, 2.7)
    filled(c, ROWS, top=6.7)
