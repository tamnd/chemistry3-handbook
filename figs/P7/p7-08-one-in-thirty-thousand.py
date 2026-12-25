"""P7, Chapter 8, fig:wal-one-in-thirty-thousand. 36,000 potassium ions, and the one that makes 90 mV."""

import math

from _p7 import CATION, STRUT, page
from _p7_08 import MARK, N_A, PER_CM2

from chb.figlib import FULL, figure

R_CM, LITRE = 10e-4, 1e-3                                                      # 10 micrometres in cm; one cm^3 in litres
LEFT = PER_CM2[1.0] * 0.090 * 4 * math.pi * R_CM**2
ALL = 0.1 * 4 / 3 * math.pi * R_CM**3 * LITRE * N_A
assert round(LEFT / 1e6, 1) == 7.1 and round(ALL / 1e11, 1) == 2.5 and 35000 < ALL / LEFT < 36500

COLUMNS, LINES = 240, 150
assert COLUMNS * LINES == 36000


@figure("p7-08-one-in-thirty-thousand", size=(FULL, 3.55), kind="drawing",
        alt="A field of 150 lines with 240 tiny red dots in each. One place in the last line is empty. Beside the field, on the right, stands one larger "
            "dot by itself: the ion that has gone out.")
def dots(c):
    page(c, FULL, 3.55)
    step, x0, y0 = 0.0475, 0.35, 0.85
    pt = 28.45274
    pattern = f"line cap=round, line width=0.62pt, dash pattern=on 0.01pt off {step * pt - 0.01:.5f}pt"
    code = []
    for k in range(LINES):
        n = COLUMNS - 1 if k == 0 else COLUMNS                                 # one ion has left the lowest line
        y = y0 + step * k
        code.append(rf"\draw[{pattern}] ({x0:.4f},{y:.4f}) -- ({x0 + step * (n - 1) + 0.004:.4f},{y:.4f});")
    c.raw(r"{\definecolor{kdot}{HTML}{" + CATION[1:] + r"}\color{kdot}" + "\n".join(code) + "}")
    right = x0 + step * (COLUMNS - 1)
    c.circle((right + 0.75, 4.3), 0.07, color=CATION, width=0.5, fill=CATION, layer=MARK)
    c.text((right + 0.75, 4.05), STRUT + "one", pos="below", gap=1)
    c.text((right + 0.75, 3.6), STRUT + "outside", pos="below", gap=1)
    c.text((x0 + (right - x0) / 2, 0.35), STRUT + "35,999 inside")
