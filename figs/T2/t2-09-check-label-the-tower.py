"""T2, Chapter 9, fig:dst-check-label-the-tower. A column with the numbers 1 to 5 and no names."""

from _t2_09 import FULL, feeds, foot, head, page, tower, words

from chb.figlib import figure


@figure("t2-09-check-label-the-tower", size=(FULL, 3.3), kind="apparatus",
        alt="A tower with trays, a box at the top and a box at the bottom. The number 1 stands at the arrow into the middle, 2 at the arrow "
            "that leaves at the top right, 3 at the arrow from the upper box back into the tower, 4 at the arrow that leaves at the "
            "bottom right, and 5 at the waves under the lower box.")
def views(c):
    page(c, FULL, 3.3)
    x, y, w, h = 4.3, 1.95, 1.7, 4.4
    v = tower(c, x, y, w, h, 7, vapours=False, drop=False)
    t = head(c, x, y, w, h, high=0.7, out=2.4, name="")
    b = foot(c, x, y, w, out=2.4, name="")
    m = v[3] + 0.35
    feeds(c, x, m, 1.6)
    for n, (p, q) in (("1", (x - 1.9, m)), ("2", (t["product"][0] + 0.2, t["product"][1])), ("3", (t["back"][0] + 0.05, t["back"][1] - 0.38)),
                      ("4", (b["product"][0] + 0.2, b["product"][1])), ("5", (b["heat"][0] + 0.2, b["heat"][1]))):
        c.circle((p, q), 0.27, fill="#FFFFFF", color="ink", width=1.1)
        words(c, p, q, n)
