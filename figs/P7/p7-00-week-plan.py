"""P7, If you had it once, fig:p7-week-plan. Eight weeks as a table: the question, what to read, what to do with a pencil."""

from _p7_00 import STRUT, W, WATER, page, tint

from chb.figlib import FULL, figure

ROWS = [("Who carries the current?", "1.1, 1.4, 1.5", "both carriers at one line"),
        ("Where do the volts sit?", "2.1, 2.2, 2.4", "a staircase, from memory"),
        ("What does the table mean?", "2.5, 5.1", "a cell from two rungs"),
        ("Why fifty-nine millivolts?", "5.2, 5.3", "a voltage, before the meter"),
        ("What does a crossing cost?", "7.1 to 7.3", "one curve, three regions"),
        ("Who has to wait?", "9.1, 9.2, 9.4", "a row of boxes, five steps"),
        ("Where do the volts go?", "13.1, 13.2", "a bar with three losses"),
        ("Why does iron rust?", "12.1 to 12.4", "two lines that cross")]
HEAD = ("the question", "read", "with a pencil")
COLS = (1.35, 6.2, 8.9)
H = 0.6


@figure("p7-00-week-plan", size=(FULL, 2.2), aspect="auto", kind="map",
        alt="A table with eight rows, one for each week. 1: Who carries the current? Sections 1.1, 1.4 and 1.5; both carriers at one line. 2: Where do the volts sit? 2.1, 2.2, 2.4; a staircase from memory. 3: What does the table mean? 2.5, 5.1; a cell "
            "from two rungs. 4: Why fifty-nine millivolts? 5.2, 5.3; a voltage before the meter. 5: What does a crossing cost? 7.1 to 7.3; one curve, three regions. 6: Who has to wait? 9.1, 9.2, 9.4; a row of boxes, five steps. "
            "7: Where do the volts go? 13.1, 13.2; a bar with three losses. 8: Why does iron rust? 12.1 to 12.4; two lines that cross.")
def week(c):
    page(c, FULL, 2.2)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, 5.25), STRUT + t, pos="right", size="small", color="muted", gap=0)
    for k, row in enumerate(ROWS):
        y = 4.68 - H * k
        if k % 2 == 0:
            c.polygon([(0.1, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.1, y + H / 2)], fill=tint(WATER, 0.93), color=None)
        c.circle((0.65, y), 0.22, fill=WATER, color=None)
        c.text((0.65, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        for x, t in zip(COLS, row, strict=True):
            c.text((x, y), STRUT + t, pos="right", size="small", gap=0)
