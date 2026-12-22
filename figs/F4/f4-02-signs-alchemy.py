"""F4, Chapter 2, fig:sym-old-signs. The signs of the seven old metals, which are the signs of seven bodies of the sky."""

from _f4_signs import STRUT, page, planet

from chb.figlib import FULL, figure

SEVEN = (("gold", "Sun"), ("silver", "Moon"), ("mercury", "Mercury"), ("copper", "Venus"), ("iron", "Mars"), ("tin", "Jupiter"), ("lead", "Saturn"))


@figure("f4-02-signs-alchemy", size=(FULL, 1.3), aspect="auto", kind="drawing",
        alt="Seven drawn signs in a row. Gold is a circle with a dot, silver a crescent, mercury a ring with a cross below and horns "
            "above, copper a ring with a cross below, iron a ring with an arrow, tin a sign like a 4, lead a sign like an h with a bar.")
def signs_alchemy(c):
    page(c, FULL, 1.3)
    for k, (metal, body) in enumerate(SEVEN):
        x = 0.96 + 1.92 * k
        planet(c, x, 2.2, metal)
        c.text((x, 1.05), STRUT + metal)
        c.text((x, 0.42), STRUT + body, color="mutedtext")
