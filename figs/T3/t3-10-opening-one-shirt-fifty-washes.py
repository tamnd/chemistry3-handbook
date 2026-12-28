"""T3, Chapter 10, fig:lca-opening. The life of one shirt, and the question of the chapter."""

from _t3 import GREY, ROUND, arrow, page, words
from _t3_10 import boat, cotton, drum, lorry, mill, tee

from chb.figlib import figure


@figure("t3-10-opening-one-shirt-fifty-washes", size=(5.3, 3.6), kind="drawing",
        alt="A shirt in the middle with 150 grams on it. Round it five parts of its life: a cotton field, a mill, a ship and a lorry, a washing machine with fifty washes, and a dryer with fifty turns. Every part has an empty box with a question mark for its kilograms of carbon dioxide.")
def fig(c):
    page(c, 5.3, 3.6)
    tee(c, 6.73, 4.7, 1.25)
    words(c, 6.73, 4.55, "150 g")
    places = ((2.0, 7.0, "the field"), (6.73, 7.75, "the mill"), (11.4, 7.0, "the way"), (3.0, 2.4, "50 washes"), (10.4, 2.4, "50 turns in the dryer"))
    cotton(c, 2.0, 7.2, 1.0)
    mill(c, 6.73, 7.9, 1.0)
    boat(c, 11.4, 7.95, 0.9)
    lorry(c, 11.4, 7.0, 0.75)
    drum(c, 3.0, 2.5, 1.0)
    drum(c, 10.4, 2.5, 1.0, waves=True)
    for x, y, name in ((2.0, 6.0, "the field"), (6.73, 6.75, "the mill"), (11.4, 6.15, "the way"), (3.0, 1.1, "50 washes"), (10.4, 1.1, "50 turns in the dryer")):
        words(c, x, y, name)
    for x, y in ((3.6, 7.6), (8.4, 7.9), (12.85, 6.95), (4.6, 2.5), (12.0, 2.5)):
        c.rounded_rect(x - 0.35, y - 0.35, x + 0.35, y + 0.35, 0.06, color=GREY, width=0.9, dash="dashed")
        words(c, x, y, "?")
    arrow(c, [(3.3, 6.7), (5.2, 5.4)])
    arrow(c, [(10.2, 6.7), (8.3, 5.4)])
    arrow(c, [(5.3, 4.0), (4.1, 3.4)], "round")
    arrow(c, [(8.2, 4.0), (9.3, 3.4)], "round")
    words(c, 6.73, 0.45, "Which box gets the largest number?")
