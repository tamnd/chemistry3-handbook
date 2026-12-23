"""E1, Chapter 14, fig:day-one-thing. A fair comparison, and one in which five things change."""

from _e1 import page
from _e1_14 import GOOD, JUICE, STOP, carton, cross, cup, orange, say, tick

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("e1-14-one-thing-at-a-time", size=(FULL, 2.6), kind="drawing",
        alt="Left: two cups of juice, both from oranges of one bag. Under them a list: age changed; orange, pulp and amount kept. Right: a cup from an orange "
            "and a cup from a carton. Under them: age, fruit, factory, pulp and water changed; only the amount kept.")
def one_thing(c):
    page(c, FULL, 2.6)
    c.segment((6.73, 0.3), (6.73, 6.4), color="light", width=0.8)
    for x0, second, lines in ((0, "orange", ((1, "age"), (0, "bag, pulp, amount"))), (6.8, "carton", ((1, "age, fruit, factory, pulp, water"), (0, "amount")))):
        orange(c, (x0 + 1.05, 4.2), 0.5)
        cup(c, x0 + 2.35, 3.6, 1.2, 1.4, 0.55, JUICE)
        if second == "orange":
            orange(c, (x0 + 4.35, 4.2), 0.5)
        else:
            carton(c, x0 + 4.35, 3.6, 1.0, 1.75)
        cup(c, x0 + 5.65, 3.6, 1.2, 1.4, 0.55, JUICE)
        say(c, x0 + 1.75, 3.1, "today")
        say(c, x0 + 5.0, 3.1, "three days open")
        for k, (changed, words) in enumerate(lines):
            y = 2.05 - 0.75 * k
            say(c, x0 + 0.5, y, "changed:" if changed else "kept:", pos="right", colour=STOP if changed else GOOD)
            say(c, x0 + 2.15, y, words, pos="right")
        say(c, x0 + 0.95, 5.85, "one thing differs" if second == "orange" else "five things differ", pos="right")
        (tick if second == "orange" else cross)(c, (x0 + 0.5, 5.85))
