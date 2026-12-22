"""F4, Chapter 1, fig:nam-parts. The name sodium hydrogencarbonate and the formula NaHCO3, part under part, beside baking soda."""

from _f4_names import COUNT, MARK, STRUT, page
from _f4_tags import MINUS, PLUS, cross, tag

from chb.figlib import WIDE, figure

ROWS = ((("sodium", 1.6, PLUS), ("hydrogen", 2.0, COUNT), ("carbonate", 2.1, MINUS)),
        ((r"\mathrm{Na}", 1.6, PLUS), (r"\mathrm{H}", 2.0, COUNT), (r"\mathrm{CO_3}", 2.1, MINUS)))


@figure("f4-01-name-tells-parts", size=(WIDE, 1.45), aspect="auto", kind="drawing",
        alt="The name sodium hydrogencarbonate cut into three parts, with the parts of the formula under them: Na under sodium, H "
            "under hydrogen, CO3 under carbonate. Beside it the name baking soda, which has no part of the formula under it.")
def name_tells_parts(c):
    page(c, WIDE, 1.45)
    for j, row in enumerate(ROWS):
        x = 0.1
        for words, w, colour in row:
            x = tag(c, x, 2.35 - 1.35 * j, words, w, colour, math=bool(j))
    x = 0.1
    for _, w, colour in ROWS[0]:
        c.arrow((x + w / 2, 2.3), (x + w / 2, 1.68), color=colour)
        x += w
    tag(c, 7.1, 2.35, "baking", 1.5)
    tag(c, 8.6, 2.35, "soda", 1.2)
    c.text((8.45, 1.31), STRUT + "no part to find", color="mutedtext")
    c.text((2.95, 0.4), STRUT + "each part of the name is a part of the formula", color=MARK)
