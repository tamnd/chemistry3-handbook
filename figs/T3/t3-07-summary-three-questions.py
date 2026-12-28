"""T3, Chapter 7, fig:cgr-summary-three-questions. The three questions of the chapter, each with its number and with what does not follow from it."""

from _t3 import GREY, ROUND, box, link, page, words
from _t3_07 import STALK, YOUNG

from chb.figlib import FULL, figure


@figure("t3-07-summary-three-questions", size=(FULL, 3.3), kind="drawing",
        alt="Three rows. From where? The share of young carbon; it does not tell how long the thing lasts. How much? The hectares "
            "for a tonne; they do not tell what grew there before. Where to? The years in the ground or the sea; they do not tell "
            "where the carbon came from.")
def views(c):
    page(c, FULL, 3.3)
    words(c, 2.3, 8.0, "the question", colour="mutedtext")
    words(c, 6.6, 8.0, "its number", colour="mutedtext")
    words(c, 11.0, 8.0, "what it does not tell", colour="mutedtext")
    for i, (q, sub, n, no, ink) in enumerate((("From where?", "field or oil", ["share of", "young carbon"], ["how long", "it lasts"], YOUNG), ("How much?", "sugar and land", ["hectares", "for one tonne"], ["what grew", "there before"], STALK), ("Where to?", "after its use", ["years until", "it is gone"], ["where its carbon", "came from"], ROUND))):
        y = 6.4 - 2.4 * i
        a = box(c, 2.3, y, 3.9, 1.5, [q, sub], ink, True)
        b = box(c, 6.6, y, 3.3, 1.5, n, ink)
        link(c, a, b)
        c.polygon([(9.2, y - 0.75), (12.9, y - 0.75), (12.9, y + 0.75), (9.2, y + 0.75)], fill=None, color=GREY, width=0.8, dash="dashed")
        words(c, 11.05, y, no)
