"""F2, Chapter 13, fig:was-line-first. The sheet of Chapter 1 before a preparation, with only its waste line filled in."""

from _f2_01 import CALM, sheet, sheet_high

from chb.figlib import FULL, figure

HEAD = [(0.15, "task", "blue crystals, 5 g"), (4.7, "date", "12 March"), (7.2, "who", "Linh"), (9.0, "near", "two at the bench")]
ROWS = [("W", ["blue liquid: bottle for metals", "acetone from the rinse: bottle for solvents", "cooling water: sink", "paper and gloves: bag for solids"]),
        ("R", [""]), ("A", [""]), ("M", [""]), ("P", [""]), ("S", [""])]
HIGH = sheet_high(HEAD, ROWS)


@figure("f2-13-line-before-the-start", size=(FULL, (HIGH + 0.1) * FULL / 13.4), kind="drawing",
        alt="The sheet with four questions, before a preparation of blue crystals. The line on waste has moved to the top and is the only one that is filled in: blue liquid, bottle "
            "for metals; acetone from the rinse, bottle for solvents; cooling water, sink; paper and gloves, bag for solids. All other fields are empty.")
def line_first(c):
    c.view(0, 13.4, 0, HIGH + 0.1)
    show = {("W", i): CALM for i in range(4)}
    sheet(c, 0.1, 13.3, HIGH + 0.05, HEAD, ROWS, show=show)
