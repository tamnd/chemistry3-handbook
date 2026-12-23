"""S13, Chapter 3, fig:zed-same-chemistry. Two carbon atoms with the same electrons and different nuclei."""

from _s13 import electron, nucleus, page
from _s13_03 import cloud, spread

from chb.figlib import FULL, figure


@figure("s13-03-same-chemistry", size=(FULL, 2.0), kind="particles",
        alt=("Two atoms of carbon. Both have the same pale cloud with six electrons and a nucleus with six protons. The left nucleus "
             "has six neutrons, and the right one has seven. An arrow from outside points at both clouds: neighbours meet this."))
def same(c):
    page(c, FULL, 2.0)
    for x, n in ((3.4, 6), (10.0, 7)):
        cloud(c, x, 2.95, 1.9)
        nucleus(c, x, 2.95, 6, n, 0.17)
        for q in spread(6, x, 2.95, 1.05, 1.75, 0.7):
            electron(c, *q, 0.12)
        c.text((x, 0.68), rf"\textbf{{carbon-{6 + n}}}", pos="center")
        c.text((x, 0.22), f"6 electrons, 6 protons, {n} neutrons", pos="center", size="footnotesize", color="mutedtext")
    for y, words in ((3.5, "neighbours"), (3.1, "meet this")):
        c.text((6.7, y), words, pos="center", size="footnotesize")
    c.arrow((6.2, 2.7), (5.4, 2.7), color="ink", width=1.0)
    c.arrow((7.2, 2.7), (8.0, 2.7), color="ink", width=1.0)
