"""M3, Chapter 14, fig:las-check-cup. The bill of an invented cup of stainless steel; one line is missing."""

from _m3_14 import FULL, METAL, WRONG, figure, page, says, slip, tint, words

STEEL = 0.200 * 56.7
assert round(STEEL, 1) == 11.3


@figure("m3-14-check-bill-of-a-cup", size=(FULL, 2.2), kind="drawing",
        alt="A cup of stainless steel of 200 grams beside its bill: the metal 11.3 megajoules, pressing and polishing 2, the way to the shop 0.5, and an empty line with a question mark.")
def cup(c):
    page(c, FULL, 2.2)
    c.polygon([(1.2, 1.4), (3.2, 1.4), (3.5, 4.3), (0.9, 4.3)], color=METAL, width=1.3, fill=tint(METAL, 0.7))
    c.path([(3.42, 3.8), (4.1, 3.7), (4.15, 2.6), (3.32, 2.3)], color=METAL, width=2.4)
    c.segment((0.9, 4.3), (3.5, 4.3), color=METAL, width=2.2)
    words(c, 2.2, 0.95, "200 g, for ten years")
    slip(c, 5.3, 0.95, 12.9, 5.3, r"\textbf{a cup of stainless steel}", [("the metal", f"{STEEL:.1f} MJ"), ("pressing and polishing", "2 MJ"), ("the way to the shop", "0.5 MJ"),
                                                             (r"\_\,\_\,\_\,\_\,\_\,\_\,\_\,\_\,\_", "? MJ", WRONG)], step=0.72, first=1.35)
    says(c, 12.9, 0.4, "invented, except the metal")
