"""P5, Chapter 12, fig:ftr-lab-sheet. The sheet of the lab on paper."""

from _p5_10 import FULL, W, figure, page, rect, says, table

H = 3.6
SIGNAL = (16, 4, -13, -9, 6, 9, 1, -4, -4, -4, 1, 9, 6, -9, -13, 4)
A = (1, 0.7, 0, -0.7, -1, -0.7, 0, 0.7) * 2
B = (1, 0.4, -0.7, -0.9, 0, 0.9, 0.7, -0.4, -1, -0.4, 0.7, 0.9, 0, -0.9, -0.7, 0.4)
C = (1, 0, -1, 0) * 4


def word(v):
    return f"{v:g}".replace("-", "−")


@figure("p5-12-lab-three-waves-sheet", size=(FULL, H), kind="drawing",
        alt="A table with sixteen rows for the places 0 to 15 micrometres. The columns are the signal, the trial wave A and an empty column, B and an empty column, C and an empty column. The last row is for the three sums and is empty.")
def draw(c):
    page(c, FULL, H)
    top, widths, h = H * 2.54 - 0.1, (1.5, 1.7, 1.2, 2.0, 1.2, 2.0, 1.2, 2.0), [0.56] + [0.466] * 16 + [0.56]
    y1, y0 = top - h[0], top - sum(h)
    x = 0.33
    for k, w in enumerate(widths):
        if k in (3, 5, 7):
            rect(c, x, y0, x + w, y1, None, "#E5E7EB", 0)
        x += w
    rows = [["$\\delta$, µm", "signal", "A", "× signal", "B", "× signal", "C", "× signal"]]
    rows += [[str(k), word(s), word(a), "", word(b), "", word(d), ""] for k, (s, a, b, d) in enumerate(zip(SIGNAL, A, B, C, strict=True))]
    rows.append(["sum", "", "", "", "", "", "", ""])
    table(c, 0.33, top, widths, rows, h=h, align="cccccccc")
    says(c, W - 0.33, 0.2, "calculated")
