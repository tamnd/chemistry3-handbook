"""T3, Chapter 1, fig:www-check-the-missing-column. Three invented products with the tests that were made, and an empty column."""

from _t3 import GREY, MASS, WRONG, hook, page, says, words
from chb.figlib import FULL, figure


@figure("t3-01-check-the-missing-column", size=(FULL, 2.75), kind="drawing",
        alt="Three cards. A scented candle: tested that it burns evenly, does not drip and smells for 40 hours. A fishing net: "
            "tested that it holds 80 kilograms, does not rot and weighs little. A drug for cows: tested that the cow gets well, "
            "eats again and that the milk is clean on day 5. Below each card stands an empty line with a question mark.")
def views(c):
    page(c, FULL, 2.75)
    cards = [("a scented candle", ("burns evenly", "does not drip", "smells for 40 hours")), ("a fishing net", ("holds 80 kg", "does not rot", "weighs little")),
             ("a drug for cows", ("the cow gets well", "it eats again", "clean milk on day 5"))]
    for i, (name, tests) in enumerate(cards):
        x = 0.2 + 4.45 * i
        c.rounded_rect(x, 0.65, x + 4.2, 6.7, 0.18, color=MASS, width=1.0, fill="#FFFFFF")
        words(c, x + 2.1, 6.25, name)
        c.segment((x + 0.3, 5.9), (x + 3.9, 5.9), color=GREY, width=0.8)
        for k, t in enumerate(tests):
            hook(c, x + 0.5, 5.25 - 0.8 * k, 0.16)
            words(c, x + 0.85, 5.25 - 0.8 * k, t, pos="right")
        c.rounded_rect(x + 0.3, 1.0, x + 3.9, 2.6, 0.15, color=WRONG, width=1.0, dash="dashed", fill="#FFFFFF")
        words(c, x + 2.1, 1.8, "?", colour=WRONG)
    says(c, 13.2, 0.25, "invented")
