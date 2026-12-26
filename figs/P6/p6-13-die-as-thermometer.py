"""P6, Chapter 13, fig:nei-die-thermometer. One throw of a die for each cost of four, and the temperature of a die."""

from _p6_13 import (
    ENERGY,
    FULL,
    GREY,
    MANY,
    MARK,
    SMALL,
    STORE,
    TOP,
    face,
    log,
    page,
    words,
)
from chb.figlib import figure


@figure("p6-13-die-as-thermometer", size=(FULL, 3.0), kind="drawing",
        alt="Left: a cost of 0 or less, turn without a die. A cost of 4, turn if one throw shows a six. A cost of 8, turn if two "
            "throws show two sixes. Right: a scale of the temperature. 20 sides 1.335, 12 sides 1.610, 8 sides 1.924, 6 sides "
            "2.232, 4 sides 2.885, a coin 5.771. The sheet without end changes at 2.269.")
def f(c):
    page(c, FULL, 3.0)
    for y, a, n, b in ((6.0, "cost 0 or less", 0, "turn it"), (3.9, r"cost $4\,\varepsilon_\mathrm{n}$", 1, "one six: chance 1/6"),
                       (1.8, r"cost $8\,\varepsilon_\mathrm{n}$", 2, "two sixes: chance 1/36")):
        words(c, 0.3, y, a, pos="right", color=ENERGY if n else STORE)
        for i in range(n):
            face(c, 3.55 + 0.85 * i, y, 6)
        if not n:
            words(c, 3.2, y, "no throw", pos="right")
        words(c, 0.3, y - 0.65, b, pos="right", size=SMALL)
    c.segment((6.3, 0.4), (6.3, 7.1), color=GREY, width=0.5)
    x, y0, k = 9.3, -0.75, 1.27
    c.segment((x, y0 + k * 1), (x, 7.2), color=STORE, width=1.2, arrow="->")
    words(c, x + 0.3, 7.15, r"$kT/\varepsilon_\mathrm{n}$", pos="right", color=STORE)
    for n in range(1, 7):
        c.segment((x - 0.09, y0 + k * n), (x + 0.09, y0 + k * n), color=STORE, width=0.9)
        words(c, x - 0.2, y0 + k * n, str(n), pos="left", size=SMALL, color=STORE)
    c.segment((x - 0.75, y0 + k * TOP), (x + 0.12, y0 + k * TOP), color=ENERGY, width=1.6)
    words(c, x - 0.85, y0 + k * TOP, "change 2.269", pos="left", color=ENERGY, size=SMALL)
    for sides, name in ((2, "coin"), (4, "4 sides"), (6, "6 sides"), (8, "8 sides"), (12, "12 sides"), (20, "20 sides")):
        t = 4 / log(sides)
        c.circle((x, y0 + k * t), 0.09, color=MANY, fill=MANY, width=0.4, layer=MARK)
        words(c, x + 0.3, y0 + k * t, f"{name}: {t:.3f}", pos="right", **({"size": SMALL} if sides != 6 else {}))
