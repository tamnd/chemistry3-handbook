"""B2, If you had it once, fig:b2-week-plan. Eight weeks as a table: the question, the sections, what to do with a pencil."""

from _b2 import STRUT, page, tint
from _b2_00 import BLUE, W
from chb.figlib import FULL, figure

ROWS = [("Where does the food go?", "1.1, 1.2, 1.5", "the atoms of 180 g of glucose"),
        ("Why does a hard step run?", "2.1, 2.3, 2.4", "one step with two amounts"),
        ("What does ATP pay?", "3.1, 3.2, 3.3", "four reasons, and no full bond"),
        ("What does NADH carry?", "4.1, 4.2, 4.5", "a ladder in volts"),
        ("What does glycolysis win?", "5.1, 5.5, 6.1, 6.4", "four books of one glucose"),
        ("What leaves the circle?", "7.2, 7.3, 8.5", "two marked atoms, two turns"),
        ("What does oxygen do?", "10.2, 10.3, 11.1, 11.4", "the ledger of one glucose"),
        ("Who opens a gate?", "13.1, 13.4, 14.1, 14.4", "the map of one night")]
HEAD = ("the question", "sections", "with a pencil")
COLS = (1.25, 5.3, 8.75)
H = 0.6


@figure("b2-00-week-plan", size=(FULL, 2.2), aspect="auto", kind="map",
        alt="A table with eight rows, one for each week: the question, the sections to read and a task. " + " ".join(f"Week {k}: {q} Sections {s}. Task: {t}." for k, (q, s, t) in enumerate(ROWS, 1)))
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
