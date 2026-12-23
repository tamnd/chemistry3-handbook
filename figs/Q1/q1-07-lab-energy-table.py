"""Q1, Chapter 7, fig:gue-lab-table. The table of the paper lab: heights, steps and their squares."""

from _q1_07 import BACK, FULL, INK, KINETIC, SQUARE, page, pieces, text, tint

from chb.figlib import figure

H = 2.1
Y = (0, 1, 3, 5, 7, 8, 7, 6, 4, 2, 0)
D = [b - a for a, b in zip(Y, Y[1:])]
assert sum(D) == 0 and sum(d * d for d in D) == 28 and sum(y * y for y in Y) == 253 and round(pieces(Y), 3) == 1.142


@figure("q1-07-lab-energy-table", size=(FULL, H), kind="drawing",
        alt="A table with the lines 0 to 10. The heights are 0, 1, 3, 5, 7, 8, 7, 6, 4, 2, 0 and their squares add up to 253. Between the lines stand the ten steps 1, 2, 2, 2, 1, minus 1, minus 1, minus 2, minus 2, minus 2, and "
            "their squares add up to 28.")
def table(c):
    page(c, FULL, H)
    x0, w, h = 2.0, 0.86, 0.72
    rows = (("line", range(11), None), ("height $y$", Y, None), ("$y^2$", [y * y for y in Y], SQUARE), ("step $d$", D, None), ("$d^2$", [d * d for d in D], KINETIC))
    y = 4.45
    for name, vals, col in rows:
        shift = 0.5 if len(list(vals)) == 10 else 0.0
        n = len(list(vals))
        a = x0 + shift * w
        text(c, 0.25, y, name, INK, "right", gap=0)
        if col:
            c.path([(a, y - h / 2 + 0.06), (a + n * w, y - h / 2 + 0.06), (a + n * w, y + h / 2 - 0.06), (a, y + h / 2 - 0.06)], closed=True, color=None, fill=tint(col, 0.88), layer=BACK)
        for i, v in enumerate(vals):
            text(c, a + (i + 0.5) * w, y, f"{v}".replace("-", "−"), INK)
        if col:
            text(c, 12.65, y, f"sum {sum(vals)}", col)
        y -= h + 0.18
    for k in (0, 2):
        yy = 4.45 - (k + 0.5) * (h + 0.18) - (0.0)
        c.segment((0.2, yy), (13.3, yy), color="light", width=0.6)
