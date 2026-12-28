"""M2, Chapter 7, fig:rtb-check-longer. Three columns: eight atoms, sixteen atoms, and eight atoms with links twice as strong."""

from _m2_bands import FULL, chain, figure, ladder, page, say


@figure("m2-07-check-longer-chain", size=(FULL, 2.6), kind="energy-profile",
        alt="Three columns of levels a to c around one dashed line. Column a has eight levels. Column b has sixteen levels and reaches about as far up and down as a. "
            "Column c has eight levels and reaches twice as far up and down as a.")
def check(c):
    page(c, FULL, 2.6)
    y0, s = 3.65, 0.72
    c.segment((1.2, y0), (12.6, y0), color="muted", width=0.7, dash="dashed")
    c.label((1.2, y0), r"\alpha", pos="left", gap=3)
    for name, v, x in (("a", chain(8), 3.2), ("b", chain(16), 7.0), ("c", [2 * u for u in chain(8)], 10.8)):
        ladder(c, x, y0, s, v, w=1.5, width=1.8, thin=True)
        say(c, x, 0.35, name)
