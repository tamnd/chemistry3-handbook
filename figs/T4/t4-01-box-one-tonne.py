"""T4, Chapter 1, Section 6. The box of this book, empty and filled for aniline in 1886 (gardner1915, page 114)."""

from _t4_01 import FULL, GREY, arrow, figure, page, tonne, words

H = 1.95


@figure("t4-01-box-one-tonne", size=(FULL, H), kind="drawing",
        alt="Two boxes. The first is empty: one tonne of a product, with lines for what goes in, what comes out with it, the heat, the carbon dioxide, and the year and source. The second is for aniline in 1886: benzene 1.00 tonne goes in, other materials, waste, carbon dioxide and heat have a question mark, and the source is the table of Roscoe.")
def way(c):
    page(c, FULL, H)
    tonne(c, 3.15, 4.8, "a product", goes_in=[("the raw material", "...t".replace("...", r"\_\_ ")), ("what else?", r"\_\_ t")], out=[("waste", r"\_\_ t"), ("carbon dioxide", r"\_\_ t")],
          heat=r"\_\_ GJ", source="our box: year and source", w=6.0)
    tonne(c, 10.3, 4.8, "aniline, 1886", goes_in=[("benzene", "1.00 t"), ("other materials", "?")], out=[("waste", "?"), ("carbon dioxide", "?")], heat="?",
          source="claimed: table of Roscoe, 1886", w=6.0)
    arrow(c, [(6.35, 3.0), (7.1, 3.0)], colour=GREY, width=1.6)
