"""Q2, Chapter 13, fig:aga-paragraph-folder. A paragraph with a reader's nod beside a folder with files that run."""
from _q2_13 import BAD, FULL, GOOD, INK, card, figure, file, folder, lines, page, tint, tt


@figure("q2-13-paragraph-and-folder", size=(FULL, 2.8), kind="drawing",
        alt="Left, a sheet with a paragraph: we shook a crystal of 108 argon balls with a standard program, afterwards the box had about 207 K. Under it: tells what and why. Right, a folder with five files, input, versions, raw output, table and sums. Under it: lets a stranger do it again.")
def chart(c):
    page(c, FULL, 2.8)
    lines(c, 2.9, 6.8, "the paragraph", color="muted")
    file(c, 0.3, 2.3, 5.5, 6.4)
    lines(c, 0.55, 5.75, "We gave a crystal of argon balls", "a push and let it move with a", "standard program. Then the box", "had about 207 K. We chose argon", "because its atoms are round.", pos="right", step=0.62)
    card(c, 0.6, 0.35, 5.2, 1.7, color=INK, fill=tint(INK, 0.95))
    lines(c, 2.9, 1.25, "says what was done", "and why", step=0.45)
    lines(c, 10.0, 6.8, "the folder", color="muted")
    folder(c, 6.9, 2.3, 13.1, 5.85)
    for k, (name, words) in enumerate((("input.txt", "model, push, seeds"), ("versions.txt", "program and day"), ("raw/", "three outputs"), ("table.txt", "208.2, 208.8, 202.8"), ("sums.txt", "a sum for each file"))):
        y = 5.35 - 0.62 * k
        lines(c, 7.1, y, tt(name), pos="right", size="footnotesize")
        lines(c, 9.35, y, words, pos="right", size="footnotesize")
    card(c, 7.7, 0.35, 12.3, 1.7, color=GOOD, fill=tint(GOOD, 0.92))
    lines(c, 10.0, 1.25, "lets a stranger do it", "again", step=0.45, color=GOOD)
    c.arrow((5.7, 4.2), (6.7, 4.2), color=BAD, width=1.4)
    lines(c, 6.2, 4.65, "name it", color=BAD, size="footnotesize")
