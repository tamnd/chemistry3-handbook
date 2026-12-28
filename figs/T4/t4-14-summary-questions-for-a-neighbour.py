"""T4, Chapter 14, fig:rtk-summary-questions-for-a-neighbour. Seven questions of a neighbour and who must answer them."""

from _t4_14 import FULL, figure, page, table

ROWS = (("", "A neighbour asks", "Who must answer"), ("1", "What is stored here, and what does it do to people?", "the plant"), ("2", "Could there be less of it?", "the plant"), ("3", "How will I hear that something is wrong?", "the town and the plant"),
        ("4", "What do I do then, and who tells the school?", "the town"), ("5", "What did the plant release last year?", "the public record"), ("6", "Who looked at the plant last, and when?", "the authority"), ("7", "What will be built next to it?", "the town"))


@figure("t4-14-summary-questions-for-a-neighbour", size=(FULL, 2.7), kind="drawing",
        alt="A table with seven questions and who must answer. What is stored here and what does it do to people: the plant. Could there be less of it: the plant. How will I hear that something is wrong: the town and the plant. What do I do then, and who tells the school: the town. What did the plant release last year: the public record. Who looked at the plant last, and when: the authority. What will be built next to it: the town.")
def views(c):
    page(c, FULL, 2.7)
    table(c, 0.15, 6.6, (0.7, 8.5, 4.1), ROWS, h=0.78)
