"""M1, Chapter 12, fig:rop-hands. The three lactides and the row of hands that each of them brings into a chain."""

from _m1_12 import FULL, GREY, MARK, ONE, TWO, W, figure, page, panel, shape, words

THREE = (("L,L-lactide", "l-lactide", "LL LL LL LL"), ("D,D-lactide", "d-lactide", "DD DD DD DD"), (r"\textit{meso}-lactide", "meso-lactide", "LD DL DL LD"))


def hand(c, x, y, k, r=0.17):
    c.circle((x, y), r, fill=ONE if k == "L" else "white", color=ONE if k == "L" else TWO, width=1.4, layer=MARK)


@figure("m1-12-hands-of-lactide", size=(FULL, 1.95), kind="mechanism",
        alt="Three rings of lactide with wedges. L,L-lactide gives a row of L units, D,D-lactide a row of D units, and meso-lactide gives pairs of one L and one D, whose order may change.")
def f(c):
    page(c, FULL, 1.95)
    wide = W / 3
    for k, (name, record, hands) in enumerate(THREE):
        x = (k + 0.5) * wide
        panel(c, x - wide / 2 + 0.07, 0.05, x + wide / 2 - 0.07, 4.85, k=0.95)
        words(c, x, 4.45, r"\textbf{" + name + "}")
        shape(c, record, x, 2.8, bond=0.6)
        x0 = x - 1.72
        c.segment((x0 - 0.2, 1.05), (x0 + 3.64, 1.05), color="ink", width=1.0)
        for n, pair in enumerate(hands.split()):
            for i, h in enumerate(pair):
                p = x0 + 0.98 * n + 0.42 * i + 0.04
                hand(c, p, 1.05, h)
                words(c, p, 0.5, h, ONE if h == "L" else TWO)
