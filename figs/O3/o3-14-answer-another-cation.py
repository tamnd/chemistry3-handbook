"""O3, Chapter 14: answer another cation."""

from _o3_14_draw import FULL, page, grid, figure


@figure("o3-14-answer-another-cation", size=(FULL, 2.5), aspect="auto", kind="spectrum",
        alt="A table with three rows. At minus 135 degrees Celsius nothing is frozen and one line is a mean of nine atoms. At "
            "minus 150 degrees Celsius the first move is frozen, with two lines for six and three atoms. Near 57 K the second "
            "move would stop too, and more lines are foretold.")
def answer_another_cation(c):
    page(c, FULL, 2.5)
    grid(c, 0.1, 6.1, (2.3, 4.9, 6.05), [["at", "what is frozen", "what a model must say"],
         ["138 K", ["nothing;", "one line, 9 C"], ["All nine change places faster", "than about 2,900 times a second."]],
         ["123 K", ["the first move;", "two lines, 6 C and 3 C"], ["Two kinds, and their mean stands", "at 118.0 ppm: the same ion."]],
         ["below 57 K", ["the second move, too;", "so a computation says"], ["The line of 6 C splits again,", "or the computation is wrong."]]], high=1.6, head=0.7)
