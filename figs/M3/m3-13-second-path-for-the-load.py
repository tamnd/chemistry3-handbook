"""M3, Chapter 13. One thick bar or three thin bars with the same area, with one bar broken in each."""

from _m3 import CRACK, LINE, MARK, METAL, PULL, RIGHT, arrow, page, rect, says, tint, words

from chb.figlib import FULL, figure


@figure("m3-13-second-path-for-the-load", size=(FULL, 3.3), kind="drawing",
        alt="On the left a load hangs on one thick bar. The bar has broken, and the load is falling. On the right the same load "
            "hangs on three thin bars that have together the same width. The middle one has broken, and the load still hangs on the "
            "other two. Their stress went from 80 to 120 megapascals.")
def views(c):
    page(c, FULL, 3.3)
    assert 80 * 3 / 2 == 120
    def broken(x, w, top, bottom, y, drop):
        """A bar from top to bottom whose lower half has gone down by drop. The two edges of the break fit."""
        n, h = (6, 0.12) if w > 1 else (4, 0.07)
        z = [(x - w / 2 + w * i / n, h * (-1) ** i * (1 if i % 3 else 0.4)) for i in range(n + 1)]
        c.path([(x - w / 2, top), *[(u, y + v) for u, v in z], (x + w / 2, top)], closed=True, color=LINE, width=1.0, fill=tint(METAL, 0.45))
        c.path([(x - w / 2, bottom), *[(u, y + v - drop) for u, v in z], (x + w / 2, bottom)], closed=True, color=LINE, width=1.0, fill=tint(METAL, 0.45))
        c.path([(u, y + v) for u, v in z], color=CRACK, width=1.6, layer=MARK)
        c.path([(u, y + v - drop) for u, v in z], color=CRACK, width=1.6, layer=MARK)
    for X, drop, bars in ((3.3, 0.75, ((0, 1.5),)), (8.75, 0, ((-1.1, 0.5), (0, 0.5), (1.1, 0.5)))):
        rect(c, X - 1.9, 6.7, X + 1.9, 7.1, colour=LINE, fill="#9CA3AF")
        low = 3.3 - drop
        for dx, w in bars:
            if dx == 0:
                broken(X, w, 6.7, low, 5.1, drop or 0.18)
            else:
                rect(c, X + dx - w / 2, low, X + dx + w / 2, 6.7, colour=LINE, fill=tint(METAL, 0.45))
        rect(c, X - 1.7, low - 0.3, X + 1.7, low, colour=LINE, fill="#9CA3AF")
        rect(c, X - 1.0, low - 1.15, X + 1.0, low - 0.3, colour=LINE, fill="#475569")
        words(c, X, low - 0.72, "load", colour="#ffffff")
    arrow(c, 5.4, 3.3, 5.4, 2.1, colour=CRACK)
    words(c, 3.3, 0.75, "one path: the load falls", colour=CRACK)
    words(c, 8.75, 0.75, "three paths: the load stays", colour=RIGHT)
    words(c, 10.85, 5.1, ["80 MPa before,", "120 MPa now"], pos="right", colour=PULL)
    says(c, 13.2, 0.2, "drawn")
