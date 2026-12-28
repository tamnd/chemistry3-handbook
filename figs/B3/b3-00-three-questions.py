"""B3, How to use this book, fig:b3-three-questions. Six machines and the three questions of the volume. Every number stands in its chapter."""

from _b3 import page, table
from chb.figlib import FULL, figure

ROWS = [["", "which bond", "how fast", "how often wrong"],
        ["the copying enzyme (4)", "P--O made, P--O cut", "1000 letters a second", "one letter in 5 billion"],
        ["the reader of a gene (6)", "P--O made, P--O cut", "40 to 80 letters a second", "one letter in 22,000"],
        ["the splicing machine (7)", "two P--O change partners", "not in this book", "one seam in 100,000, at best"],
        ["the ribosome (9)", "C--N made, C--O cut", "12 to 20 words a second", "one word in 1000 to 10,000"],
        ["the enzyme of the hot spring (12)", "P--O made, P--O cut", "one doubling a cycle", "one letter in 9000"],
        ["a pore in a membrane (13)", "none", "450 letters a second", "some letters in a hundred"]]


@figure("b3-00-three-questions", size=(FULL, 1.75), aspect="auto", kind="story",
        alt="A table with six machines and three questions. " + " ".join(f"{r[0]}: which bond: {r[1]}; how fast: {r[2]}; how often wrong: {r[3]}.".replace("--", "-") for r in ROWS[1:]))
def three(c):
    page(c, FULL, 1.75)
    table(c, 0.05, 4.3, [4.35, 3.25, 2.95, 2.8], ROWS, line=0.6)
