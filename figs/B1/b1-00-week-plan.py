"""B1, Are you ready, fig:b1-week-plan. Six evenings before Chapter 1 as a table: the question, what to read, what to do with a pencil."""

from _b1 import STRUT, page
from _b1_00 import BLUE, W
from chb.figlib import FULL, figure, tint

ROWS = [("What is one step of pH?", "P2: 8.3, 8.5", "the pH of 0.1 mmol/L strong acid"),
        ("What does a buffer hold?", "P2: 9.1, 9.2", "the shares at p$K_\\mathrm{a}$ and two units above"),
        ("Why does anything happen?", "P2: 4.3, 4.5", "ice melts: the signs of $\\Delta H$ and $\\Delta S$"),
        ("How far does it go?", "P2: 5.2, 5.4", "$K$ for $-5.7$ and for $-11.4$ kJ/mol"),
        ("How fast does it go?", "P2: 7.1, 7.2", "a hill with a catalyst and without it"),
        ("Where does the arrow begin?", "O1: 3.3, 4.1", "the acetate ion in two drawings")]
HEAD = ("the question", "read", "with a pencil")
COLS = (1.35, 5.75, 8.0)
H = 0.62


@figure("b1-00-week-plan", size=(FULL, 1.75), aspect="auto", kind="map",
        alt="A table with six rows, one for each evening. 1: What is one step of pH? Volume P2, 8.3 and 8.5. The pH of 0.1 millimole per litre of a strong acid. 2: What does a buffer hold? P2, 9.1 and 9.2. "
            "The shares at the pKa and two units above. 3: Why does anything happen? P2, 4.3 and 4.5. Ice melts: the signs of enthalpy and entropy. 4: How far does it go? P2, 5.2 and 5.4. "
            "The constant for minus 5.7 and for minus 11.4 kilojoules per mole. 5: How fast does it go? P2, 7.1 and 7.2. A hill with a catalyst and without it. "
            "6: Where does the arrow begin? O1, 3.3 and 4.1. The acetate ion in two drawings.")
def week(c):
    page(c, FULL, 1.75)
    for x, t in zip(COLS, HEAD, strict=True):
        c.text((x, 4.12), STRUT + t, pos="right", size="small", color="muted", gap=0)
    for k, row in enumerate(ROWS):
        y = 3.5 - H * k
        if k % 2 == 0:
            c.polygon([(0.1, y - H / 2), (W - 0.05, y - H / 2), (W - 0.05, y + H / 2), (0.1, y + H / 2)], fill=tint(BLUE, 0.93), color=None)
        c.circle((0.65, y), 0.23, fill=BLUE, color=None)
        c.text((0.65, y), rf"\textbf{{{k + 1}}}", color="white", size="small", gap=0)
        for x, t in zip(COLS, row, strict=True):
            c.text((x, y), STRUT + t, pos="right", gap=0)
