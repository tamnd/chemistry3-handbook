"""Q2, Chapter 13, fig:aga-list. What to keep, what a stranger does with it, and the file where it stands."""
from _q2_13 import FORCE, FULL, GREY, INK, card, figure, lines, page, tint, tt

LIST = (("the question and the answer", "sees what it is about", "first-page.txt"), ("the structures as numbers", "starts from the same shapes", "shapes/"),
        ("the inputs", "sees all settings", "input/"), ("the version of each program", "takes the same one", "versions.txt"), ("the seeds", "gets the same dice", "input/"),
        ("the raw outputs", "makes the table again", "raw/"), ("the runs that failed", "does not fall into the same hole", "raw/failed/"),
        ("the program for the tables", "goes from raw output to page", "make/"), ("a sum for each file", "sees what has changed", "sums.txt"))


@figure("q2-13-list-for-a-stranger", size=(FULL, 3.1), kind="drawing",
        alt="A table with nine lines and three columns, what to keep, what a stranger does with it, and where it stands. The lines: question and answer, structures as numbers, inputs, version of each program, seeds, raw outputs, failed runs, the program for the tables, a sum for each file. Structures, seeds and failed runs are marked.")
def chart(c):
    page(c, FULL, 3.1)
    for x, w in ((0.35, "what to keep"), (5.3, "what a stranger does with it"), (10.4, "where it stands")):
        lines(c, x, 7.45, w, pos="right", color="muted")
    c.segment((0.1, 7.1), (13.36, 7.1), color=INK, width=0.9)
    for k, (a, b, d) in enumerate(LIST):
        y = 6.7 - 0.77 * k
        if a in ("the structures as numbers", "the seeds", "the runs that failed"):
            card(c, 0.1, y - 0.33, 13.36, y + 0.33, color=FORCE, fill=tint(FORCE, 0.88), r=0.08)
        elif k % 2 == 0:
            card(c, 0.1, y - 0.33, 13.36, y + 0.33, color="white", fill=tint(GREY, 0.6), r=0.08)
        lines(c, 0.35, y, a, pos="right")
        lines(c, 5.3, y, b, pos="right")
        lines(c, 10.4, y, tt(d), pos="right", size="footnotesize")
