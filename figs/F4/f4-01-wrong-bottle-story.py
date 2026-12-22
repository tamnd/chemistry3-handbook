"""F4, Chapter 1, fig:nam-story. A cook reads soda, takes washing soda, and the cake stays low. The gas of the third picture
is computed: the acid of the recipe is enough for 5.0 g of baking soda, and washing soda uses most of it before any gas comes."""

from _f4_names import BAKING, COUNT, GAS, MARK, MINUS, STRUT, WASHING, card, page, tint

from chb.figlib import FULL, figure

MASS = 5.0
ACID = MASS / BAKING                                # mol of acid in the recipe
FIRST = MASS / WASHING                              # mol of acid that only turns carbonate into hydrogencarbonate
RIGHT, WRONG = ACID * GAS, (ACID - FIRST) * GAS     # g of gas
assert (f"{RIGHT:.2f}", f"{WRONG:.2f}") == ("2.62", "0.54") and 0.2 < WRONG / RIGHT < 0.21


def cake(c, x, y, w, h, colour):
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.16, fill=tint(colour, 0.55), width=1.0)
    c.path([(x - w / 2 - 0.12, y - 0.03), (x + w / 2 + 0.12, y - 0.03)], width=1.4)


@figure("f4-01-wrong-bottle-story", size=(FULL, 2.2), aspect="auto", kind="story",
        alt="Four pictures. One: an old recipe says a spoon of soda. Two: two packets stand on the shelf, for cakes and for "
            "washing, and the hand goes to the one for washing. Three: the cake stays low, with a fifth of the gas that the right "
            "powder gives. Four: the two formulas, NaHCO3 and Na2CO3, tell the packets apart.")
def wrong_bottle_story(c):
    page(c, FULL, 2.2)
    for k, words in enumerate(("the recipe", "the shelf", "the oven", "too late")):
        x = 0.1 + 3.36 * k
        c.rounded_rect(x, 0.95, x + 3.16, 5.45, 0.12, color="muted", width=0.8, fill="white")
        c.text((x + 1.58, 0.5), STRUT + f"{k + 1}. {words}")
    c.polygon([(0.55, 1.6), (2.8, 1.6), (2.8, 4.9), (0.55, 4.9)], fill=tint(COUNT, 0.9), width=0.7)
    for k, w in enumerate(("Flour,", "sour milk,", "a spoon", "of soda")):
        c.text((1.68, 4.4 - 0.7 * k), STRUT + w)
    for x, use, colour in ((4.3, "cakes", MARK), (5.8, "washing", COUNT)):
        c.polygon([(x - 0.68, 1.6), (x + 0.68, 1.6), (x + 0.68, 3.6), (x - 0.68, 3.6)], fill=tint(colour, 0.85), width=0.8)
        c.text((x, 3.05), STRUT + "SODA")
        c.text((x, 2.2), STRUT + use, color="mutedtext")
    c.arrow((5.8, 4.95), (5.8, 3.75), color=MINUS, width=1.4)
    c.text((5.05, 4.95), STRUT + "this?", color=MINUS)
    cake(c, 7.62, 2.55, 1.1, 1.75, MARK)
    cake(c, 9.2, 2.55, 1.1, 0.62, COUNT)
    c.text((7.62, 2.05), STRUT + "right")
    c.text((9.2, 2.05), STRUT + "wrong", color=MINUS)
    c.text((8.41, 5.0), STRUT + "a fifth of the gas", color="mutedtext")
    c.arrow((9.2, 4.75), (9.2, 3.35), color="muted")
    for y, formula, colour, w in ((4.4, r"\mathrm{NaHCO_3}", MARK, "for cakes"), (2.8, r"\mathrm{Na_2CO_3}", COUNT, "for washing")):
        card(c, 11.76, y, formula, 2.1, w, colour, math=True)
    c.text((11.76, 1.5), STRUT + "the label knew it", color="mutedtext")
