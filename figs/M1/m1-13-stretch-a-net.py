"""M1, Chapter 13, fig:hrd-stretch-a-net. A net of soft chains before and during the pull."""

from _m1_13 import HOT, Net, page, strand, words

from chb.figlib import FULL, figure


@figure("m1-13-stretch-a-net", size=(FULL, 2.3), kind="particles",
        alt="Left: a net of four by four ties with strongly bent strands between them. Right: the same net at 2.2 times the length. It is thinner, each strand along the pull is nearly straight, and each tie has the same "
            "neighbours. Arrows pull at both ends.")
def net(c):
    page(c, FULL, 2.3)
    n = Net(4, 4, 1.05, seed=3, slack=2.6, reach=2.2)
    n.draw(c, (0.75, 1.55), 1.0)
    n.draw(c, (5.6, 2.05), 2.2)
    c.arrow((5.3, 3.15), (4.5, 3.15), color=HOT, width=1.8)
    c.arrow((12.75, 3.15), (13.5, 3.15), color=HOT, width=1.8)
    words(c, 2.3, 0.45, "without a pull")
    words(c, 9.0, 0.45, "2.2 times as long, with the same ties")
