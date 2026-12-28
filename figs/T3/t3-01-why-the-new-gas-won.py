"""T3, Chapter 1, fig:www-why-the-new-gas-won. Four older gases and the new one, with three questions."""

from _t3 import MASS, cross, hook, page, tint, words
from chb.figlib import FULL, figure


@figure("t3-01-why-the-new-gas-won", size=(FULL, 2.75), kind="drawing",
        alt="A table with five gases and three questions. Ammonia and chloromethane burn and are poison. "
            "Sulfur dioxide is poison. Butane burns. The new gas neither burns nor poisons, and only it has three hooks. The third "
            "question is whether it may stay in a kitchen.")
def views(c):
    page(c, FULL, 2.75)
    rows = [("ammonia", 0, 0), ("chloromethane", 0, 0), ("sulfur dioxide", 1, 0), ("butane", 0, 1), (r"the new gas, CF$_2$Cl$_2$", 1, 1)]
    xs = (6.4, 9.0, 11.7)
    for x, t in zip(xs, (["does not", "burn"], ["is no", "poison"], ["may leak", "in a kitchen"]), strict=True):
        words(c, x, 6.25, t)
    for i, (name, burn, poison) in enumerate(rows):
        y = 5.1 - 0.98 * i
        if i == 4:
            c.rounded_rect(0.3, y - 0.42, 13.1, y + 0.42, 0.12, color=MASS, width=1.2, fill=tint(MASS, 0.85))
        else:
            c.segment((0.3, y - 0.49), (13.1, y - 0.49), color="light", width=0.8)
        words(c, 0.6, y, name, pos="right")
        for x, good in zip(xs, (burn, poison, burn and poison), strict=True):
            if good:
                hook(c, x, y)
            else:
                cross(c, x, y)
    c.segment((0.3, 5.6), (13.1, 5.6), color="ink", width=1.0)
