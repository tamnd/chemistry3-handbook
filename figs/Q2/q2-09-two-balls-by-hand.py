"""Q2, Chapter 9, fig:spr-by-hand. Two steps for two balls of argon, with all numbers."""

from _q2_09 import FIELD, FULL, GREY, MASS, arrow, ball, grid_table, page, push_of, words

from chb.figlib import figure


@figure("q2-09-two-balls-by-hand", size=(FULL, 2.75), kind="drawing",
        alt="Top: two balls with 0.45 nanometre between them and an arrow on each toward the other. Below a table with three rows. "
            "At 0, 0.1 and 0.2 picosecond the distance is 0.4500, 0.4484 and 0.4435 nanometre, the pull is 6.42, 6.47 and 6.61 "
            "kilojoules per mole and nanometre, and the distance shrinks with 0, 0.0323 and 0.0650 nanometre per picosecond.")
def fig(c):
    page(c, FULL, 2.75)
    r, v, rows_, h = 0.45, 0.0, [], 0.1
    for i in range(3):
        rows_.append((i * h, r, push_of(r), v))
        new = r + h * v + h * h * push_of(r) / MASS
        v += h * (push_of(r) + push_of(new)) / MASS
        r = new
    seen = [[f"{t:.1f}", f"{r:.4f}", f"{f:.2f}".replace("-", "−"), f"{v:.4f}".replace("-", "−")] for t, r, f, v in rows_]
    assert seen == [["0.0", "0.4500", "−6.42", "0.0000"], ["0.1", "0.4484", "−6.47", "−0.0323"], ["0.2", "0.4435", "−6.61", "−0.0650"]], seen
    grid_table(c, seen, ["time / ps", "distance / nm", "push / (kJ/(mol nm))", "speed of the distance / (nm/ps)"], [1.9, 2.6, 3.8, 4.9], (0.15, 3.4), height=0.72)
    for x, s in ((4.2, 1), (9.2, -1)):
        ball(c, x, 5.35, r=0.55)
        arrow(c, (x + 0.62 * s, 5.35), (x + 1.5 * s, 5.35), color=FIELD, width=1.6)
    c.segment((4.2, 4.65), (4.2, 4.25), color=GREY, width=0.7)
    c.segment((9.2, 4.65), (9.2, 4.25), color=GREY, width=0.7)
    c.double_arrow((4.2, 4.4), (9.2, 4.4), color=GREY, width=0.9) if hasattr(c, "double_arrow") else (arrow(c, (6.0, 4.4), (4.2, 4.4), color=GREY), arrow(c, (7.4, 4.4), (9.2, 4.4), color=GREY))
    words(c, 6.7, 4.4, "0.45 nm")
    words(c, 6.7, 6.4, "two balls of argon, at rest at the start")
