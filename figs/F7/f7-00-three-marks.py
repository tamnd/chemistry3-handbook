"""F7, How to use this book, fig:f7-three-marks. Proved, checked and stated, each with a sentence of the volume."""

from _f7 import MIRROR, RIGHT, STRUT, page
from _f7_groups import HEAD, ROWS

from chb.figlib import FULL, figure, tint

GREY = "#475569"
for _g, _rows in ROWS.items():                                                  # the two sentences about rows, in each table
    _many = [n for n, _ in HEAD[_g]]
    _list = list(_rows.values())
    assert len(_list) == len(_many)
    assert abs(sum(p[0] ** 2 for p in _list) - sum(_many)) < 1e-9                # E stands first: the squares of the first column
    assert all(abs(sum(n * a for n, a in zip(_many, p, strict=True))) < 1e-9 for p in _list if any(abs(a - 1) > 1e-9 for a in p))
assert len(ROWS) == 15
CARDS = (("proved", RIGHT, ("Each row but the first", "adds up to zero."), ("for every group:", "the steps are", "in the text")),
         ("checked", MIRROR, ("Squares, first column:", "they add up to $h$."), ("for the fifteen tables", "of this volume,", "one after the other")),
         ("stated", GREY, ("There are as many", "rows as classes."), ("for every group:", "the proof is", "in another book")))


@figure("f7-00-three-marks", size=(FULL, 1.75), kind="drawing",
        alt="Three cards. Proved: each row but the first adds up to zero, for every group, and the steps are in the text. Checked: the squares of the numbers in the first column add up to the number of moves h, for the fifteen tables of this volume, one after the other. "
            "Stated: there are as many rows as classes, for every group, and the proof is in another book.")
def cards(c):
    page(c, FULL, 1.75)
    for k, (head, ink, says, how) in enumerate(CARDS):
        x = 0.2 + 4.43 * k
        c.rounded_rect(x, 0.2, x + 4.2, 4.25, 0.14, color=ink, fill="white", width=1.3)
        c.rounded_rect(x, 3.5, x + 4.2, 4.25, 0.14, color=ink, fill=tint(ink, 0.8), width=1.3)
        c.text((x + 2.1, 3.87), STRUT + rf"\textbf{{{head}}}", gap=0)
        for i, w in enumerate(says):
            c.text((x + 2.1, 3.02 - 0.5 * i), STRUT + w, gap=0)
        c.segment((x + 0.5, 2.1), (x + 3.7, 2.1), color=ink, width=0.7)
        for i, w in enumerate(how):
            c.text((x + 2.1, 1.7 - 0.45 * i), STRUT + w, size="small", color="muted", gap=0)
