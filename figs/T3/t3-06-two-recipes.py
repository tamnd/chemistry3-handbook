"""T3, Chapter 6, fig:nrj-two-recipes. The cold and the hot way as two bars to one scale."""

from _t3 import WATER, page, says, words
from _t3_06 import bar, dry, key, stir, warm
from chb.figlib import FULL, figure


@figure("t3-06-two-recipes", size=(FULL, 2.3), kind="drawing",
        alt="Two lying bars to one scale. The cold way is 136 megajoules long: 8.6 for the stirrer and 127 for the drying. The hot "
            "way is 13.1 long, a tenth: 2.7 to warm, 10.4 to dry, and 0.009 for the stirrer, too little to be seen.")
def views(c):
    page(c, FULL, 2.3)
    per = 11.2
    words(c, 0.4, 5.3, "cold and thin: 2 percent, 20 °C, 48 hours", pos="right")
    x = bar(c, 0.5, 4.5, stir(48, 0.02), per, 0.8, "current")
    bar(c, x, 4.5, dry(0.02), per, 0.8)
    words(c, 0.9, 3.75, "stir 8.6", colour=WATER)
    words(c, 6.9, 4.5, "dry 127 MJ")
    words(c, 0.4, 2.65, "hot and strong: 20 percent, 150 °C, half an hour", pos="right")
    x = bar(c, 0.5, 1.85, warm(130, 0.2), per, 0.8, k=0.15)
    x = bar(c, x, 1.85, stir(0.5, 0.2), per, 0.8, "current")
    bar(c, x, 1.85, dry(0.2), per, 0.8)
    words(c, 1.85, 1.85, "warm 2.7, stir 0.009, dry 10.4 MJ", pos="right")
    key(c, 9.9, 0.55)
    says(c, 5.7, 0.55, "computed for 1 kg of product")
