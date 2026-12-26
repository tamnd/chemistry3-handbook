"""M1, Chapter 4, fig:stg-each-link-one-molecule-less. Twenty units with 0, 5, 10 and 15 links."""

from _m1_04 import crowd, page, pack, words

from chb.figlib import FULL, figure

SEED = 3


@figure("m1-04-each-link-one-molecule-less", size=(FULL, 1.45), kind="particles",
        alt="Four groups of twenty squares. Without a link there are twenty single squares. With five links there are fifteen pieces, with ten links ten pieces, and with fifteen links five "
            "chains. Under each group stand the number of links and the number of molecules.")
def less(c):
    page(c, FULL, 1.45)
    for k, links in enumerate((0, 5, 10, 15)):
        chains = crowd(20, links, SEED)
        assert len(chains) == 20 - links and sum(chains) == 20
        x = 0.35 + 3.3 * k
        pack(c, x, 3.45, chains, 9, step=0.32, high=0.42)
        words(c, x + 1.4, 1.05, f"{links} links")
        words(c, x + 1.4, 0.5, f"{20 - links} molecules")
        if k:
            c.segment((x - 0.28, 0.3), (x - 0.28, 3.45), color="light", width=0.8)
