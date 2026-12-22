"""F4, Chapter 1, fig:nam-one-to-one. A name and a substance: two ways to fail, and the way that works."""

from _f4_names import MARK, MINUS, STRUT, card, page, tint
from _f4_tags import cross, hook

from chb.figlib import FULL, figure
from chb.figlib import chem as ch


@figure("f4-01-summary-one-to-one", size=(FULL, 2.5), aspect="auto", kind="map",
        alt="Three boxes. One: two names, baking soda and E 500(ii), lead to one substance, NaHCO3; this costs time. Two: one name, soda, leads to two "
            "substances, NaHCO3 and Na2CO3; this can hurt. Three: one name, sodium carbonate, and one substance, Na2CO3, with "
            "arrows both ways; this is the goal.")
def summary_one_to_one(c):
    page(c, FULL, 2.5)
    baking, washing = ch.tex("NaHCO3", ""), ch.tex("Na2CO3", "")
    for k, (head, foot, colour) in enumerate((("two names", "costs time", "muted"), ("two substances", "can hurt", MINUS), ("one and one", "the goal", MARK))):
        x = 0.08 + 4.48 * k
        c.rounded_rect(x, 0.1, x + 4.34, 6.2, 0.1, color=colour, width=0.9, fill="white" if k == 0 else tint(colour, 0.95))
        c.text((x + 2.17, 5.75), STRUT + head, color="mutedtext" if k == 0 else colour)
        c.text((x + 2.4, 0.55), STRUT + foot, color="mutedtext" if k == 0 else colour)
    for x, name, w in ((1.2, "baking soda", 2.1), (3.37, "E 500(ii)", 1.8)):
        card(c, x, 4.6, name, w)
        c.arrow((x, 4.25), (2.25 + 0.35 * (x - 2.25), 2.45), color="muted")
    card(c, 2.25, 2.05, baking, 1.75, math=True)
    card(c, 6.73, 4.6, "``soda''", 1.8)
    for x, words in ((5.75, baking), (7.71, washing)):
        c.arrow((6.73 + 0.35 * (x - 6.73), 4.25), (x, 2.45), color=MINUS)
        card(c, x, 2.05, words, 1.75, math=True, colour=MINUS)
    card(c, 11.21, 4.6, "sodium carbonate", 3.2, colour=MARK)
    c.arrow((10.95, 4.25), (10.95, 2.45), color=MARK)
    c.arrow((11.47, 2.45), (11.47, 4.25), color=MARK)
    card(c, 11.21, 2.05, washing, 1.8, math=True, colour=MARK)
    cross(c, 5.65, 0.55)
    hook(c, 10.1, 0.55)
