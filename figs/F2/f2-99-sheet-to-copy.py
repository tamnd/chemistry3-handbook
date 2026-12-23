"""F2, Empty sheets to copy, fig:f2-sheet-to-copy. The sheet with four questions, with room to write."""

from _f2_01 import sheet, sheet_high

from chb.figlib import FULL, figure

HEAD = [(0.15, "task", ""), (5.4, "date", ""), (7.7, "who", ""), (10.1, "who is near", "")]
LINES = {"R": 4, "A": 3, "M": 4, "P": 3, "W": 1, "S": 1}
ROWS = [(k, [""] * n) for k, n in LINES.items()]
HIGH = sheet_high(HEAD, ROWS)


@figure("f2-99-sheet-to-copy", size=(FULL, (HIGH + 0.1) * FULL / 13.4), kind="drawing",
        alt="An empty sheet with room to write. At its top: task, date, who, who is near. Four fields: R, recognize the hazards; A, assess the risk; M, minimize it; "
            "P, prepare for the emergency. Below, two lines: where does it go when I am finished? What would make me stop?")
def sheet_to_copy(c):
    c.view(0, 13.4, 0, HIGH + 0.1)
    sheet(c, 0.1, 13.3, HIGH + 0.05, HEAD, ROWS, hand=False)
