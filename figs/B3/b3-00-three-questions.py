"""B3, How to use this book, fig:b3-three-questions. Six machines and the three questions of the volume. Every number stands in its chapter."""

from _b3 import page, table
from chb.figlib import FULL, figure

ROWS = [["", "which bond", "how fast", "how often wrong"],
        ["copying a genome (4)", "P--O made", "1000 letters/s", "one letter in 5 billion"],
        ["reading a gene (6)", "P--O made", "40 to 80 letters/s", "one letter in 22,000"],
        ["splicing (7)", "two P--O move", "not in this book", "one seam in 100,000"],
        ["the ribosome (9)", "C--N made", "12 to 20 words/s", "one word in 1000 to 10,000"],
        ["copying in a tube (12)", "P--O made", "one round a cycle", "one letter in 9000"],
        ["reading with a pore (13)", "none", "450 letters/s", "some letters in a hundred"]]


@figure("b3-00-three-questions", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="A table with six machines and three questions. " + " ".join(f"{r[0]}: which bond: {r[1]}; how fast: {r[2]}; how often wrong: {r[3]}.".replace("--", "-").replace("letters/s", "letters in a second").replace("words/s", "words in a second") for r in ROWS[1:]))
def three(c):
    page(c, FULL, 1.75)
    table(c, 0.05, 4.33, [3.55, 2.45, 3.05, 4.3], ROWS, line=0.6)
