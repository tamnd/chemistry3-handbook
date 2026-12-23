"""A1, Chapter 13, fig:ubg-problem-rules. Three methods with their sources as squares."""

from _a1_13 import END, GLASS, IODINE, REPEATS, STRUT, page, square
from chb.figlib import FULL, figure

H, K = 1.75, 1.45
INKS = (END, IODINE, REPEATS, GLASS)


@figure("a1-13-problem-which-rules", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three groups of squares with their sides in percent. Method P: 2.0, 0.3 and 0.3. Method Q: 1.0, 0.9, 1.1 and 1.0. Method R: 0.2, 0.2, 1.2 and 0.8.")
def rules(c):
    page(c, FULL, H)
    for x0, name, rows in ((0.4, "P", ((2.0, 0.3, 0.3),)), (6.0, "Q", ((1.0, 0.9), (1.1, 1.0))), (10.1, "R", ((1.2, 0.8), (0.2, 0.2)))):
        y, n = 0.75, 0
        for row in rows:
            x = x0
            for u in row:
                small = u < 0.5
                square(c, x, y, K * u, INKS[n], "" if small else f"{u:.1f}")
                if small:
                    c.text((x + K * u, y + K * u / 2), STRUT + f"{u:.1f}", pos="right", gap=2)
                x += K * u + (0.75 if small else 0.12)
                n += 1
            y += K * max(row) + 0.12
        c.text((x0 + 1.3, 0.35), STRUT + f"method {name}")
