"""F7, If you had it once, fig:f7-week-plan. Eight weeks as a table: the question, what to read, what to do with your hands."""

from _f7_00 import STRUT, TURN, W, page, tint

from chb.figlib import FULL, figure

ROWS = [("After which moves can nobody tell?", "1.1, 1.2, 1.3, 1.5", "moves of a cup and a pencil"),
        ("What is the name of its box?", "2.1, 2.3, 2.6", "methane and allene of clay"),
        ("What do two moves make?", "4.1, 4.2, 4.5", "fill the table of a triangle"),
        ("How is a move a number?", "5.1, 5.4", "the sums of ammonia"),
        ("Where does the table come from?", "6.1, 6.3, 6.4", "write it from memory"),
        ("How do I take a set apart?", "7.1, 7.2", "one set of four numbers"),
        ("How many vibrations, and which?", "8.2, 8.3", "water first, then ammonia"),
        ("Which of them does light see?", "9.1, 9.2, 9.3", "the bands of carbon dioxide")]
HEAD = ("the question", "read", "do")
COLS = (1.1, 6.6, 9.1)
H = 0.6


@figure("f7-00-week-plan", size=(FULL, 2.2), aspect="auto", kind="map",
        alt="A table with eight rows, one for each week. " + " ".join(f"{k}: {q} Sections {s}; {d}." for k, (q, s, d) in enumerate(ROWS, 1)))
def week(c):
    page(c, FULL, 2.2)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, 5.25), STRUT + t, pos="right", size="small", color="muted", gap=0)
    for k, row in enumerate(ROWS):
        y = 4.68 - H * k
        if k % 2 == 0:
            c.polygon([(0.1, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.1, y + H / 2)], fill=tint(TURN, 0.93), color=None)
        c.circle((0.6, y), 0.22, fill=TURN, color=None)
        c.text((0.6, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        for x, t in zip(COLS, row, strict=True):
            c.text((x, y), STRUT + t, pos="right", size="small", gap=0)
