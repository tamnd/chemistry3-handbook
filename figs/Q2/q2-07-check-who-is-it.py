"""Q2, Chapter 7, fig:cnf-check-who. Three rotational constants of alanine: one measured set and two computed ones (blanco2004, barone2023)."""
from _q2_07 import FULL, GREY, HYBRID, INK, MEASURED, figure, page, rect, words

ROWS = (("measured", (4973.05, 3228.34, 2307.81), MEASURED), ("candidate A", (5061.61, 3070.85, 2273.39), HYBRID), ("candidate B", (4972.03, 3192.26, 2326.00), HYBRID))


@figure("q2-07-check-who-is-it", size=(FULL, 1.45), aspect="auto", kind="drawing",
        alt="A table with three constants in MHz in each row. Measured: 4973.05, 3228.34, 2307.81. Candidate A, computed: 5061.61, 3070.85, 2273.39. Candidate B, computed: 4972.03, 3192.26, 2326.00.")
def who(c):
    page(c, FULL, 1.45)
    for i, w in enumerate(("first", "second", "third")):
        words(c, 5.6 + 3.0 * i, 3.25, w, color=GREY)
    for k, (name, v, col) in enumerate(ROWS):
        y = 2.45 - 0.85 * k
        rect(c, 0.3, y - 0.36, 13.1, y + 0.36, color=col, fill=col, k=0.93)
        words(c, 0.6, y, name, pos="right", gap=0, color=INK)
        for i, x in enumerate(v):
            words(c, 5.6 + 3.0 * i, y, f"{x:.2f}")
    words(c, 0.6, 3.25, "constants in MHz", pos="right", gap=0, color=GREY)
