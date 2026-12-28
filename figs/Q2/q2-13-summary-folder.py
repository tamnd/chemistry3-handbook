"""Q2, Chapter 13, fig:aga-summary. The sheets of a folder and the question of the stranger that each one answers."""
from _q2_13 import FORCE, FULL, GOOD, HYBRID, INK, figure, file, folder, lines, page, tint, tt

SHEETS = (("first page", "What was the question, and what is the answer?", INK), ("input", "What was the program told, with which seed?", HYBRID), ("versions", "Which program was it, and which library?", HYBRID),
          ("raw output", "What did it say, word for word?", FORCE), ("one command", "How does the table come out of it?", GOOD), ("sums", "Is it still the same as on the first day?", GOOD))


@figure("q2-13-summary-folder", size=(FULL, 2.6), kind="drawing",
        alt="A folder with six sheets, and beside each the question of a stranger that it answers. First page: what was the question, and what is the answer? Input: what was the program told, with which seed? Versions: which program was it, and which library? Raw output: what did it say, word for word? One command: how does the table come out of it? Sums: is it still the same as on the first day?")
def chart(c):
    page(c, FULL, 2.6)
    folder(c, 0.2, 0.15, 4.6, 6.0, color="muted", k=0.9)
    for k, (name, question, col) in enumerate(SHEETS):
        y = 5.35 - 0.93 * k
        file(c, 0.55, y - 0.36, 4.25, y + 0.36, color=col, fill=tint(col, 0.93), ear=0.2)
        lines(c, 2.35, y, name, color=col)
        c.segment((4.35, y), (5.2, y), color=col, width=0.9)
        lines(c, 5.4, y, question, pos="right")
