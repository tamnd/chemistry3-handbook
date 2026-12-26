"""M1, Chapter 4, fig:stg-who-joins-whom. The same hundred units after 50, 80, 90 and 95 links by chance."""

from _m1_04 import crowd, page, pack, rows, words

from chb.figlib import FULL, figure

SEED, WIDE, HIGH = 21, 50, 0.34


@figure("m1-04-who-joins-whom", size=(FULL, 2.35), kind="particles",
        alt="Four groups of one hundred squares. After 50 links nearly all pieces have one to three squares, and the longest has seven. After 80 links there are twenty chains, and the longest "
            "has 16 units. After 90 links there are ten chains and after 95 links five, the longest with 32 units.")
def crowds(c):
    page(c, FULL, 2.35)
    y = 5.85
    for links in (50, 80, 90, 95):
        chains = crowd(100, links, SEED)
        assert len(chains) == 100 - links
        n = len(rows(chains, WIDE))
        middle = y - n * HIGH / 2
        words(c, 0.1, middle + 0.21, f"{links} links", pos="right")
        words(c, 0.1, middle - 0.21, f"mean {100 // (100 - links)}", pos="right", colour="mutedtext")
        y = pack(c, 2.4, y, chains, WIDE, step=0.215, high=HIGH) - 0.4
    assert [crowd(100, k, SEED)[0] for k in (50, 80, 90, 95)] == [7, 16, 29, 32]
