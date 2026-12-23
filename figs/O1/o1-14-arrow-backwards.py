"""O1, Chapter 14, fig:map-arrow-back. Four arrows and what each one says."""

from _o1_14 import backward, both, page, words

from chb.figlib import FULL, figure

H = 1.95


@figure("o1-14-arrow-backwards", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four rows. A simple arrow from A to B: A becomes B. Two half arrows: A becomes B, and B becomes A. An arrow with "
            "two heads: two drawings of one particle. An open double arrow from B to A: B could be made from A.")
def arrow_backwards(c):
    page(c, FULL, H)
    rows = [("A", "B", "A becomes B", "in the flask"), ("A", "B", "A becomes B, and B becomes A", "in the flask"),
            ("A", "B", "two drawings of one particle", "on paper"), ("B", "A", "B could be made from A", "on paper")]
    for k, (p, q, say, where) in enumerate(rows):
        y = 4.3 - 1.1 * k
        words(c, 0.9, y, p)
        words(c, 3.7, y, q)
        if k == 0:
            c.path([(1.4, y), (3.2, y)], width=0.8, arrow="->")
        elif k == 1:
            both(c, (1.4, y), 1.8)
        elif k == 2:
            c.arrow((1.4, y), (3.2, y), width=0.8, both=True)
        else:
            backward(c, (1.4, y), 1.8)
        words(c, 4.9, y, say, "accent" if k == 3 else "ink", "right")
        words(c, 11.0, y, where, "mutedtext", "right")
        if k < 3:
            c.segment((0.5, y - 0.55), (13.0, y - 0.55), color="light", width=0.5)
