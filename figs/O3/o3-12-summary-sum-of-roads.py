"""O3, Chapter 12: summary sum of roads."""

from _o3_12 import rows
from _o3_12_draw import FULL, page, ACID, BASE, box, CENTRE, FREE, GREY, WATER, words, figure


@figure("o3-12-summary-sum-of-roads", size=(FULL, 3.55), aspect="auto", kind="drawing",
        alt="Five arrows from the box start to the box product. By the first water does it, by the second the free proton, by "
            "the third hydroxide ions, by the fourth any acid HA, by the fifth a neighbour in the molecule. Beside each arrow "
            "stands the experiment that shows this road.")
def summary_sum_of_roads(c):
    page(c, FULL, 3.55)
    box(c, 0.95, 4.2, 1.5, 0.9, "start", GREY, strong=True)
    box(c, 7.75, 4.2, 1.6, 0.9, "product", GREY, strong=True)
    rows = (("water", "$k_0$", WATER, "the flat floor over the pH"), ("the free proton", "$k_{\\mathrm{H}^+}[\\mathrm{H}^+]$", FREE, "slope −1; a flat buffer test"),
            ("hydroxide ions", "$k_{\\mathrm{OH}^-}[\\mathrm{OH}^-]$", BASE, "slope +1"), ("any acid HA", "$k_\\mathrm{HA}[\\mathrm{HA}]$", ACID, "a rising buffer test; the slope α"),
            ("a neighbour", "$k_\\mathrm{one}$", CENTRE, "a twin without it; the hand; a label"))
    for i, (name, term, ink, test) in enumerate(rows):
        y = 7.4 - 1.6 * i
        c.path([(1.75, 4.2 + 0.12 * (2 - i)), (2.3, y), (6.1, y)], color=ink, width=1.5)
        c.arrow((6.1, y), (6.9, 4.2 + 0.14 * (2 - i)), color=ink, width=1.5)
        words(c, 4.2, y + 0.3, name, ink)
        words(c, 4.2, y - 0.32, term, ink)
        words(c, 8.9, y, test, ink, pos="right")
    words(c, 8.9, 8.55, "which experiment sees it", "mutedtext", pos="right")
    words(c, 4.2, 8.55, "who helps", "mutedtext")
