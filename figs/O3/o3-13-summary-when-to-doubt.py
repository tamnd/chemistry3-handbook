"""O3, Chapter 13: summary when to doubt."""

from _o3_13 import GREY, INK, lines, page, words
from chb.figlib import FULL, figure


@figure("o3-13-summary-when-to-doubt", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A card with three rows, each with a sign and a test. A shallow hollow or none before two products: compute how long "
            "it lives, 1 to 10 ps is the limit. Much energy set free at one place: look for two equal bonds that break unequally. "
            "A ratio that does not follow the temperature: measure isotope effects for each product.")
def summary_when_to_doubt(c):
    page(c, FULL, 1.95)
    words(c, 0.4, 4.5, "the sign", "mutedtext", pos="right")
    words(c, 7.4, 4.5, "the test", "mutedtext", pos="right")
    rows = ((["A shallow hollow, or none, between", "the pass and two products"], ["How long does it live?", "1 to 10 ps is the limit."]),
            (["Much energy is set free at one place,", "and the next choice comes at once"], ["Do two equal bonds", "break equally?"]),
            (["The ratio is the same", "in the cold and in the warmth"], ["Do both products have", "the same isotope effects?"]))
    for k, (a, b) in enumerate(rows):
        y = 3.6 - 1.3 * k
        c.rounded_rect(0.15, y - 0.55, 13.3, y + 0.55, 0.1, color=GREY, width=0.7, fill=("#EFF5F8", "#FBF5EA", "#F3EFF8")[k], layer=0)
        lines(c, 0.4, y, a, pos="right")
        c.arrow((6.35, y), (7.1, y), color=INK, width=1.0)
        lines(c, 7.4, y, b, pos="right")
