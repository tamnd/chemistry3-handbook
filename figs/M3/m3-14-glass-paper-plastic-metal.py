"""M3, Chapter 14, fig:las-four-bins. Energy from scrap over energy of new, and the share kept in one round (embodied-energy, EPA)."""

from _m3_14 import (
    CERAMIC,
    FULL,
    METAL,
    POLYMER,
    WOOD,
    block,
    figure,
    page,
    plot,
    says,
    tint,
    words,
)

ROWS = (("aluminium", "block", 5.49, 134.6, None, METAL), ("steel", "cans", 18.4, 42.1, 0.98, METAL), ("glass", "", 5.42, 8.23, None, CERAMIC), ("office", "paper", 23.4, 43.0, 0.597, WOOD),
        ("newspaper", "", 25.6, 47.0, 0.895, WOOD), ("PET", "", 15.8, 33.8, 0.77, POLYMER), ("HDPE", "", 9.0, 30.6, 0.76, POLYMER))


@figure("m3-14-glass-paper-plastic-metal", size=(FULL, 3.2), kind="graph",
        alt="For seven materials two bars in percent. Energy from scrap against new: aluminium block 4, steel cans 44, glass 66, office paper 54, newspaper 54, PET 47, HDPE 29. Kept in one round: steel cans 98, office paper 60, newspaper 90, PET 77, HDPE 76; no value for aluminium block and glass.")
def bins(c):
    page(c, FULL, 3.2)
    at = plot(c, (1.4, 1.75, 12.8, 6.4), (0, 7), (0, 100), (), (0, 50, 100), "", "percent", grid=True)
    for k, (a, b, scrap, new, kept, ink) in enumerate(ROWS):
        v = 100 * scrap / new
        block(c, at, k + 0.14, k + 0.48, v, ink, share=0.3)
        words(c, at(k + 0.31, 0)[0], at(0, v)[1] + 0.24, f"{v:.0f}")
        x = at(k + 0.69, 0)[0]
        if kept:
            block(c, at, k + 0.52, k + 0.86, 100 * kept, ink, share=0.85)
            words(c, x, at(0, 100 * kept)[1] + 0.24, f"{100 * kept:.0f}")
        else:
            words(c, x, at(0, 0)[1] + 0.3, "?")
        words(c, at(k + 0.5, 0)[0], 1.42, a, colour=ink)
        if b:
            words(c, at(k + 0.5, 0)[0], 1.02, b, colour=ink)
    for x, share, what in ((3.2, 0.3, "energy from scrap, new = 100"), (8.3, 0.85, "kept in one round")):
        c.polygon([(x, 7.25), (x + 0.35, 7.25), (x + 0.35, 7.6), (x, 7.6)], color=METAL, width=1.0, fill=tint(METAL, share))
        words(c, x + 0.5, 7.42, what, pos="right", gap=0)
    says(c, 13.0, 0.35, "counted, for the United States")
