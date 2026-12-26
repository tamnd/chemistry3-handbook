"""F5, If you are afraid of it, fig:f5-week-plan. Eight weeks as a table: the question, what to read, what to do."""

from _f5_00 import CHOSEN, STRUT, W, page, tint

from chb.figlib import FULL, figure

ROWS = [("What does a first program do?", "Your first hour, 1.1", "type nine lines, break one"),
        ("How does it read a formula?", "1.2", "read one with your finger"),
        ("What does it do at a bracket?", "1.3, 1.6", "be the machine, with saucers"),
        ("When may I believe it?", "2.1, 2.2", "write a test, make it red"),
        ("What is in this file?", "3.1, 3.2", "open one, count its lines"),
        ("What does a plot do?", "4.1, 4.3", "place ten dots with a ruler"),
        ("Which curve belongs to it?", "5.1, 5.2", "two steps with a pencil"),
        ("Can somebody else do it?", "13.1, 13.6", "a friend, a folder, a clock")]
HEAD = ("the question", "read", "do")
COLS = (1.2, 5.95, 9.05)
H = 0.6


@figure("f5-00-week-plan", size=(FULL, 2.2), aspect="auto", kind="map",
        alt="A table with eight rows, one for each week. 1: What does a first program do? Your first hour and Section 1.1; type nine lines, break one. 2: How does it read a formula? 1.2; read one with your finger. "
            "3: What does it do at a bracket? 1.3 and 1.6; be the machine, with saucers. 4: When may I believe it? 2.1, 2.2; write a test and make it red. 5: What is in this file? 3.1, 3.2; open one and count its lines. "
            "6: What does a plot do? 4.1, 4.3; place ten dots with a ruler. 7: Which curve belongs to it? 5.1, 5.2; two steps with a pencil. 8: Can somebody else do it? 13.1, 13.6; a friend, a folder, a clock.")
def week(c):
    page(c, FULL, 2.2)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, 5.25), STRUT + t, pos="right", size="small", color="muted", gap=0)
    for k, row in enumerate(ROWS):
        y = 4.68 - H * k
        if k % 2 == 0:
            c.polygon([(0.1, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.1, y + H / 2)], fill=tint(CHOSEN, 0.93), color=None)
        c.circle((0.65, y), 0.22, fill=CHOSEN, color=None)
        c.text((0.65, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        for x, t in zip(COLS, row, strict=True):
            c.text((x, y), STRUT + t, pos="right", size="small", gap=0)
