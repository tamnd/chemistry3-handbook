"""O1, Chapter 11, fig:cjg-closed. The same hills over two pairs of valleys: with a way back, and with valleys too deep for one."""

from _o1_11 import page, two_hills, words

from chb.figlib import FULL, figure

H = 2.9


@figure("o1-11-when-the-ways-back-are-closed", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Two pictures with the same middle valley and the same two hills. Left, the valleys of the products are not much below the middle, and arrows "
            "lead back over the hills. Right, the valleys are very deep, and no arrow leads back.")
def closed(c):
    page(c, FULL, H)
    for x, levels, title, back in ((3.35, (0.60, 0.88, 0.70, 0.95, 0.52), "shallow: molecules come back", True),
                                   (10.1, (0.10, 0.88, 0.70, 0.95, 0.02), "deep: none comes back", False)):
        at = two_hills(c, x, 0.95, levels, ("", "", "", "", ""), wide=0.88, high=5.3)
        words(c, x, 0.4, title)
        if back:
            for i, j, s in ((0, 1, 1), (4, 3, -1)):
                p, q = at(i), at(j)
                c.path([(p[0] - 0.12 * s, p[1] + 0.3), (p[0] + 0.35 * s, p[1] + 0.95), (q[0] - 0.42 * s, q[1] + 0.12)], color="mutedtext", width=1.0,
                       arrow="->", dash="dashed")
