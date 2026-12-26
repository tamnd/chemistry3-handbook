"""P6, Chapter 5, fig:stp-two-tendencies. One thin bar for each state of CO at 100 K."""

from _p6_05 import CO, FULL, GREY, MANY, SMALL, WAY, exp, page, rect, shares, words

from chb.figlib import figure

T = 100
PERCENT = (2.7, 7.8, 11.6, 13.8, 14.2, 13.2, 11.1, 8.7, 6.4)


@figure("p6-05-two-tendencies", size=(FULL, 3.0), kind="graph",
        alt="Eighty-one thin bars in nine groups, J from 0 to 8. The bars fall from 1 to 0.14, and the groups grow from 1 to 17 "
            "bars. The shares over the groups are 2.7, 7.8, 11.6, 13.8, 14.2, 13.2, 11.1, 8.7 and 6.4 percent.")
def f(c):
    page(c, FULL, 3.0)
    p = shares(T / CO, 9)
    assert all(abs(100 * v - w) < 0.055 for v, w in zip(p, PERCENT))
    w, gap, y0, k = 0.1285, 0.17, 1.35, 4.4
    x = 0.95
    c.segment((0.8, y0), (13.1, y0), width=0.9)
    c.segment((0.8, y0), (0.8, y0 + k), width=0.9)
    for v in (0, 0.5, 1):
        c.segment((0.7, y0 + k * v), (0.8, y0 + k * v), width=0.8)
        words(c, 0.63, y0 + k * v, str(v), pos="left", size=SMALL)
    words(c, 0.1, y0 + k + 1.05, "factor of one state", pos="right", size=SMALL)
    for j in range(9):
        h = k * exp(-j * (j + 1) * CO / T)
        n = 2 * j + 1
        for i in range(n):
            rect(c, x + w * i, y0, x + w * (i + 1), y0 + h, color=WAY, fill=WAY, k=0.62 if j % 2 else 0.78, width=0.4)
        mid = x + w * n / 2
        words(c, mid + (-0.02, 0.12)[j] if j < 2 else mid, y0 + h + (0.45 if j == 0 else 0.28), f"{PERCENT[j]}" + r" \%", size=SMALL,
              color=MANY)
        words(c, mid, y0 - 0.32, str(j), size=SMALL)
        x += w * n + gap
    words(c, 6.9, 0.42, "the level $J$")
    words(c, 13.1, 6.9, "over each group: its share of the molecules", pos="left", size=SMALL, color=MANY)
    words(c, 13.1, 6.5, r"the levels from 9 on hold the other 10.5 \%", pos="left",
          size=SMALL, color=GREY)
    assert round(100 * (1 - sum(p)), 1) == 10.5
