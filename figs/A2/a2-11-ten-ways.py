"""A2, Chapter 11, fig:noe-ten-ways. The ten suspects on cards."""

from _a2_11 import FULL, figure, page, wall, words


@figure("a2-11-ten-ways", size=(FULL, 3.6), aspect="auto", kind="structure",
        alt="Ten cards with ten drawings of a ring, each with OH on top, CH3 and a propan-2-yl group, numbered 1 to 10. Three cards have "
            "the pattern 1, 2, 3, one card has 1, 3, 5, and six cards have 1, 2, 4. Number 5 has the name thymol and number 6 carvacrol.")
def ten(c):
    page(c, FULL, 3.6)
    wall(c, feet={5: "thymol", 6: "carvacrol"})
    words(c, 5.0, 8.88, "side by side: 1, 2, 3")
    words(c, 11.86, 8.88, "1, 3, 5")
    words(c, 11.75, 3.2, "two side by side")
    words(c, 11.75, 2.75, "and one apart:")
    words(c, 11.75, 2.3, "1, 2, 4")
