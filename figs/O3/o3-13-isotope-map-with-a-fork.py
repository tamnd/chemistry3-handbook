"""O3, Chapter 13: isotope map with a fork."""

from _o3_13 import GREY, IN, OUT, page, words
from chb.figlib import FULL, figure


@figure("o3-13-isotope-map-with-a-fork", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A table. Rows: heavy atom at place 1, heavy atom at place 2. Columns: two passes, product P and product Q; one pass "
            "and a fork, P and Q. Place 1 is slower in all four. Place 2 with two passes: no change for P, slower for Q. With one "
            "pass and a fork: the same for P and Q.")
def isotope_map_with_a_fork(c):
    page(c, FULL, 1.95)
    cols = (5.0, 7.1, 9.6, 11.7)
    words(c, 6.05, 4.55, "two passes")
    words(c, 10.65, 4.55, "one pass and a fork")
    for x, t in zip(cols, "PQPQ", strict=True):
        words(c, x, 3.85, t, IN if t == "P" else OUT)
    for y, t in ((2.8, "heavy atom at place 1"), (1.65, "heavy atom at place 2")):
        words(c, 0.3, y, t, pos="right")
        c.segment((0.2, y + 0.55), (13.2, y + 0.55), color=GREY, width=0.6)
    for y, row in ((2.8, ("slower", "slower", "slower", "slower")), (1.65, ("no change", "slower", "the same", "the same"))):
        for x, t in zip(cols, row, strict=True):
            c.rounded_rect(x - 0.95, y - 0.35, x + 0.95, y + 0.35, 0.1, color=None, fill={"slower": "#E3D9F2", "no change": "#F3F4F6", "the same": "#DDEBE6"}[t], layer=0)
            words(c, x, y, t)
    words(c, 0.3, 0.6, "Place 1: bond made on both ways. Place 2: bond made only on the way to Q.", "mutedtext", pos="right")
    c.segment((8.3, 1.2), (8.3, 4.8), color=GREY, width=0.6)
