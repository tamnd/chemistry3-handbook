"""Q2, Chapter 13, fig:aga-lab-sheet. The sheet on which the stranger writes his questions."""
from _q2_13 import FULL, HYBRID, INK, figure, file, lines, page

COLS = (("what I had to guess", 0.5), ("what I took", 5.7), ("where it should stand", 9.6))
EXAMPLES = (("When do I round?", "at the end", "versions"), ("Which way round is the error?", "computed − measured", "input"))


@figure("q2-13-lab-swap-the-folders", size=(FULL, 2.5), kind="drawing",
        alt="A sheet with three columns: what I had to guess, what I took, where it should stand. Two lines are filled in as examples. When do I round, at the end, versions. Which way round is the error, computed minus measured, input. Below them are empty lines, and at the bottom places for: my number, the number in the table, number of questions.")
def chart(c):
    page(c, FULL, 2.5)
    file(c, 0.15, 0.15, 13.3, 6.2, color=INK)
    for w, x in COLS:
        lines(c, x, 5.75, w, pos="right", color="muted")
    c.segment((0.4, 5.4), (12.9, 5.4), color=INK, width=0.9)
    for x in (5.5, 9.4):
        c.segment((x, 6.0), (x, 1.35), color="light", width=0.8)
    for k in range(5):
        y = 4.95 - 0.78 * k
        c.segment((0.4, y - 0.4), (12.9, y - 0.4), color="light", width=0.8)
        if k < 2:
            for (_, x), w in zip(COLS, EXAMPLES[k], strict=True):
                lines(c, x, y, w, pos="right", color=HYBRID, size="small")
    for x, w, z in ((0.5, "my number", 2.4), (4.6, "in the table", 6.7), (8.9, "questions", 10.7)):
        lines(c, x, 0.75, w, pos="right")
        c.segment((z, 0.5), (z + 1.6, 0.5), color="muted", width=0.8)
