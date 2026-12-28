"""M1, Chapter 14: the empty table and the empty axes of the data lab."""

from _m1_14 import graph, lines, page, words

from chb.figlib import FULL, figure

H = 2.4


@figure("m1-14-datalab-table", size=(FULL, H), aspect="auto", kind="drawing",
        alt="On the left an empty table with the columns round, q from the number average, ratio of the viscosity numbers, and q from the "
             "viscosity, for the rounds 0 to 4. On the right empty axes: cuts for each chain from 0 to 2 against rounds from 0 to 4.")
def datalab(c):
    page(c, FULL, H)
    x, y, high, wide = 0.2, 5.6, 0.72, (1.2, 1.6, 1.9, 1.8)
    total = sum(wide)
    heads = (("round",), ("$q$ from", "$M_\\mathrm{n}$"), ("$[\\eta]_0/[\\eta]$",), ("$q$ from", "$[\\eta]$"))
    a = x
    for w, t in zip(wide, heads, strict=True):
        lines(c, a + w / 2, y - 0.55, t, "mutedtext")
        a += w
    for k in range(6):
        b = y - 1.1 - high * k
        c.segment((x, b), (x + total, b), color="ink" if k in (0, 5) else "light", width=0.9 if k in (0, 5) else 0.6)
        if k < 5:
            words(c, x + 0.6, b - high / 2, str(k))
    c.segment((x, y), (x + total, y), color="ink", width=0.9)
    a = x
    for w in wide[:-1]:
        a += w
        c.segment((a, y), (a, y - 1.1 - 5 * high), color="light", width=0.6)
    graph(c, (0, 4.3), (0, 2), (8.1, 1.45, 13.0, 5.2), (0, 1, 2, 3, 4), (0, 0.5, 1, 1.5, 2), "rounds", "cuts for each chain, $q$", yl=("0", "0.5", "1", "1.5", "2"))
