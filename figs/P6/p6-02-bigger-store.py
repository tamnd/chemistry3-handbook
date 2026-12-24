"""P6, Chapter 2, fig:bol-bigger-store. The share kept at each packet, for stores of 5 to 1000 places."""

from _p6_02 import FACTOR, FULL, GREY, MANY, MARK, WAY, page, pl, sharings, words

from chb.figlib import figure


@figure("p6-02-bigger-store", size=(FULL, 2.6), kind="graph",
        alt="Points for four stores against the packets one to four. With 5 places they fall from 0.556 to 0.333, "
            "with 20 places from 0.513 to 0.472. With 100 and 1000 places they lie on a level line at one half.")
def f(c):
    page(c, FULL, 2.6)
    f = pl.Frame(c, (0.6, 4.4), (0.3, 0.6), box=(1.3, 1.35, 9.4, 5.6))
    f.axes("", "", xticks=(1, 2, 3, 4), xticklabels=[r"1\mathrm{st}", r"2\mathrm{nd}", r"3\mathrm{rd}", r"4\mathrm{th}"],
           yticks=(0.3, 0.4, 0.5, 0.6), over=0.2)
    told = {5: (0.556, 0.500, 0.429, 0.333), 20: (0.513, 0.500, 0.487, 0.472), 100: (0.5025, 0.5000, 0.4975, 0.4949),
            1000: (0.5003, 0.5000, 0.4997, 0.4995)}
    looks = {5: (MANY, "dotted", 4.4), 20: (WAY, "dashed", 3.7), 100: (GREY, "solid", 3.0), 1000: (FACTOR, "solid", 2.3)}
    for n, row in told.items():
        kept = [sharings(n, n - j) / sharings(n, n - j + 1) for j in range(1, 5)]
        assert all(abs(a - b) < 0.0006 for a, b in zip(kept, row)), (n, kept)
        color, dash, y = looks[n]
        pts = [f(j + 1, v) for j, v in enumerate(kept)]
        c.path(pts, color=color, width=1.0, dash=dash)
        for p in pts:
            c.circle(p, 0.08, color=color, width=0.8, fill=color if n > 50 else "white", layer=MARK)
        c.segment((9.8, y), (10.5, y), color=color, width=1.2, dash=dash)
        words(c, 10.65, y, f"{n} places", pos="right", color=color)
    words(c, 5.3, 0.4, "packet that the molecule takes")
    words(c, 0.4, 6.15, "share of its ways that the store keeps", pos="right")
