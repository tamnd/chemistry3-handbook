"""F7, Chapter 6, fig:chr-signs. The characters of the six moves as bars, for each of the three rows."""

from _f7 import page
from _f7_06 import DARK, HEAD, KIND, ROWS, SIX, TEX, row, square, tint

from chb.figlib import FULL, figure


@figure("f7-06-mean-of-a-row-of-signs", size=(FULL, 2.8), kind="drawing",
        alt="Three lines of six bars, one bar for each move. In the row A1 all six bars go up by 1, and the sum is 6. In the row A2 three bars go up by 1 and three go down by 1, and the sum is 0. In the row E one bar goes up by 2, two go down by 1 and three are zero, and the sum is 0.")
def bars(c):
    page(c, FULL, 2.8)
    many = {n[0]: k for k, (_, n) in enumerate(HEAD["C3v"])}
    for j, (name, line) in enumerate(ROWS["C3v"].items()):
        y0 = 5.35 - 1.95 * j - (0.0 if j < 2 else 0.35)
        u = 0.52
        values = [line[many[n[0]]] for n in SIX]
        c.segment((1.8, y0), (10.4, y0), color=DARK, width=0.9)
        c.label((1.0, y0), row(name), pos="center")
        for k, (n, v) in enumerate(zip(SIX, values, strict=True)):
            x = 2.5 + 1.4 * k
            if v:
                square(c, (x - 0.4, min(y0, y0 + u * v)), (x + 0.4, max(y0, y0 + u * v)), color=KIND[n[0]], fill=tint(KIND[n[0]], 0.7), width=1.0)
            c.label((x, y0 + (u * v + 0.27 if v > 0 else 0.27 if v == 0 else u * v - 0.27)), str(v), pos="center", size="small")
            if j == 0:
                c.label((x, 6.75), TEX[n], pos="center", color=KIND[n[0]])
        c.text((12.0, y0), f"sum {sum(values)}")
        assert sum(values) == (6 if j == 0 else 0)
