"""T4, Chapter 10, fig:ole-three-polyethylenes. Three chains: with long and short branches, without branches, and with many short ones."""

from _t4_10 import FULL, GOOD, GREY, METAL, NEW, chain, figure, page, says, words

H = 3.3
SHORT = [(0.03 + 0.0655 * k, 0.32 * (1 if k % 2 else -1), 0.12) for k in range(15)]


@figure("t4-10-three-polyethylenes", size=(FULL, H), kind="drawing",
        alt="Three long lines. The upper one, LDPE, has three long branches and four short ones in no order, and one long branch carries a branch itself. The middle one, "
            "HDPE, has none. The lower one, LLDPE, has fifteen short branches along a straight chain.")
def views(c):
    page(c, FULL, H)
    x, w = 3.6, 9.3
    chain(c, x, 6.15, w, NEW, [(0.13, 1.35, 1.0), (0.3, -0.3, 0.1), (0.38, 0.3, -0.12), (0.47, -1.2, 0.9), (0.68, 1.3, -1.2), (0.8, -0.3, 0.12), (0.9, 0.32, 0.1)], wave=0.13)
    c.path([(x + 0.13 * w + 0.6, 6.95), (x + 0.13 * w + 1.2, 6.8), (x + 0.13 * w + 1.7, 6.95)], color=NEW, width=1.8)
    chain(c, x, 3.6, w, GOOD, wave=0.07)
    chain(c, x, 1.65, w, METAL, SHORT, wave=0.07)
    for y, name, what, ink in ((6.15, "LDPE", "the bush", NEW), (3.6, "HDPE", "the thread", GOOD), (1.65, "LLDPE", ["the thread", "with a fringe"], METAL)):
        words(c, 0.4, y + (0.25 if isinstance(what, str) else 0.45), name, pos="right", colour=ink)
        words(c, 0.4, y - (0.2 if isinstance(what, str) else 0.2), what, pos="right", colour=GREY)
    says(c, 13.2, 0.35, "drawn, not to scale")
