"""M1, Chapter 8, fig:cei-share-back. Four plastics, the hydrogen atoms on their chains, and what comes back in words."""

from _m1_08 import FULL, HOT, W, figure, page, words

ROWS = (("acrylic glass", (2, 0), "nearly only the monomer"), ("polystyrene", (2, 1), "monomer and short pieces"),
        ("polyethylene", (2, 2), "pieces, hardly any monomer"), ("polytetrafluoroethene", (0, 0), "the monomer"))


@figure("m1-08-share-of-monomer-back", size=(FULL, 1.85), kind="drawing",
        alt="A table. Acrylic glass has 2 hydrogen atoms on the two chain atoms of a unit and gives nearly only the monomer. Polystyrene has 3 and gives monomer and short pieces. Polyethylene has 4 and gives pieces and hardly any monomer. Polytetrafluoroethene has none and gives the monomer.")
def f(c):
    page(c, FULL, 1.85)
    words(c, 0.3, 4.25, "plastic", "mutedtext", "right")
    words(c, 6.0, 4.25, "H on the chain, for one unit", "mutedtext")
    words(c, 8.75, 4.25, "what comes back", "mutedtext", "right")
    c.segment((0.2, 3.85), (W - 0.2, 3.85), color="muted", width=0.9)
    for k, (name, pair, back) in enumerate(ROWS):
        y = 3.3 - 0.88 * k
        words(c, 0.3, y, name, pos="right")
        words(c, 8.75, y, back, pos="right")
        c.segment((5.6, y), (6.4, y), color="ink", width=1.4)
        for x, n in zip((5.6, 6.4), pair, strict=True):
            c.circle((x, y), 0.11, fill="#374151", color="#374151", width=0.6)
            for s in (1, -1)[:n]:
                c.segment((x, y), (x, y + 0.26 * s), color="ink", width=0.9)
                c.circle((x, y + 0.26 * s), 0.07, fill="white", color=HOT, width=1.1)
        words(c, 7.0, y, str(sum(pair)), HOT)
