"""T3, Chapter 12, fig:gwr-claim-with-holes. Four invented claims in four fields each. A dashed field is a part that the claim does not say."""

from _t3 import MASS, WRONG, page, tint, words

from chb.figlib import FULL, figure

R = (
    (["Biodegradable", "packaging"], ("", "no need", "", "")),
    (["Cap: 30 percent", "less plastic"], ("the cap", "", "", "")),
    (["Bottle of 2026: 14 g", "Of 2020: 20 g"], ("the bottle", "that of 2020", "2026", "")),
    (["Bag: gone in 90 days", "at 58 $^\\circ$C. Report 8"], ("the bag", "no need", ["in 90 days,", "at 58 $^\\circ$C"], "report 8")),
)


@figure("t3-12-claim-with-holes", size=(FULL, 3.0), kind="drawing",
        alt="A table with four claims and the fields what, compared with, where and when, who says so. Biodegradable packaging has "
            "three holes. Cap with 30 percent less plastic has three holes. Bottle of 2026 with 14 g, of 2020 with 20 g has one "
            "hole. Bag gone in 90 days at 58 degrees, report 8, has none.")
def views(c):
    page(c, FULL, 3.0)
    X = (5.0, 7.35, 9.7, 12.05)
    for x, t in zip(X, ("what?", "compared with?", "where, when?", "who says so?")):
        words(c, x, 7.15, t, colour="mutedtext")
    for k, (claim, fields) in enumerate(R):
        y = 6.05 - 1.55 * k
        words(c, 0.2, y, claim, pos="right")
        for x, t in zip(X, fields):
            hole = t == ""
            c.rounded_rect(x - 1.08, y - 0.58, x + 1.08, y + 0.58, 0.12, color=WRONG if hole else MASS, width=1.2, dash="dashed" if hole else "solid", fill=None if hole else tint(MASS, 0.9))
            if not hole:
                words(c, x, y, t, colour="mutedtext" if t == "no need" else "ink")
