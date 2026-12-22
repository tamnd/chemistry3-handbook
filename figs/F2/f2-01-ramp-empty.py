"""F2, Chapter 1, fig:rsk-ramp-empty. The empty sheet with its four fields and its two lines."""

from _f2_01 import sheet, sheet_high

from chb.figlib import FULL, figure

HEAD = [(0.15, "task", ""), (5.4, "date", ""), (7.7, "who", ""), (10.1, "who is near", "")]
ROWS = [("R", ["What is here that can do harm?"]), ("A", ["How likely is it, how bad, and for whom?"]), ("M", ["Which link do I change, and how?"]),
        ("P", ["It has happened. What now, and what must be ready?"]), ("W", [""]), ("S", [""])]
HIGH = sheet_high(HEAD, ROWS)


@figure("f2-01-ramp-empty", size=(FULL, (HIGH + 0.1) * FULL / 13.4), kind="drawing",
        alt="An empty sheet of paper. At its top: task, date, who, who is near. Four fields: R, recognize the hazards, what is here that can do harm? A, assess the risk, "
            "how likely, how bad, for whom? M, minimize it, which link do I change, and how? P, prepare for the emergency, it has happened: what now, and what must be "
            "ready? Below: where does it go when I am finished? What would make me stop?")
def ramp_empty(c):
    c.view(0, 13.4, 0, HIGH + 0.1)
    sheet(c, 0.1, 13.3, HIGH + 0.05, HEAD, ROWS, hand=False)
