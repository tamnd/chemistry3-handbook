"""B3, If you had it once, fig:b3-week-plan. Eight weeks as a table: the question, the sections, what to do with a pencil."""

from _b3 import STRUT, page, tint
from _b3_00 import BLUE, W
from chb.figlib import FULL, figure

ROWS = [("What is a gene?", "1.2, 1.5, 2.1", "mark the five pieces of the gene"),
        ("How is DNA copied?", "4.1, 4.2, 4.3", "a fork with every 5$'$ and 3$'$"),
        ("Why so few errors?", "2.4, 4.4, 4.5", "the product of three tests"),
        ("What is a mutation?", "5.1, 5.4, 5.5", "a wrong letter, two copyings later"),
        ("Who reads a gene?", "6.1, 6.2, 7.1, 7.2", "write a message, count the bonds"),
        ("Who knows the code?", "8.2, 8.4, 9.1, 9.3", "translate ten words of insulin"),
        ("Who decides what is read?", "10.1, 10.3, 10.4", "four cases of sugar and repressor"),
        ("How do we copy and cut?", "12.1, 12.5, 14.2, 14.4", "three cycles on paper")]
HEAD = ("the question", "sections", "with a pencil")
COLS = (1.25, 4.95, 8.45)
H = 0.6


@figure("b3-00-week-plan", size=(FULL, 2.2), aspect="auto", kind="map",
        alt="A table with eight rows, one for each week: the question, the sections to read and a task. " + " ".join(f"Week {k}: {q} Sections {s}. Task: {t}.".replace("$'$", " prime") for k, (q, s, t) in enumerate(ROWS, 1)))
def week(c):
    page(c, FULL, 2.2)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, 5.25), STRUT + t, pos="right", size="small", color="mutedtext", gap=0)
    for k, row in enumerate(ROWS):
        y = 4.65 - H * k
        if k % 2 == 0:
            c.polygon([(0.05, y - H / 2), (W, y - H / 2), (W, y + H / 2), (0.05, y + H / 2)], fill=tint(BLUE, 0.93), color=None)
        c.circle((0.6, y), 0.22, fill=BLUE, color=None)
        c.text((0.6, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        for x, t in zip(COLS, row, strict=True):
            c.text((x, y), STRUT + t, pos="right", gap=0)
