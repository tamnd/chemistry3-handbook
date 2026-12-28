"""T4, Chapter 13: the idea that an electric kiln is clean"""

from _t4_13 import arrow, bar, cross, EQUATION, figure, FIRE, FULL, hook, page, POWER, says, SPLIT, tonne, words

H = 2.8


@figure("t4-13-error-only-the-fire", size=(FULL, H), kind="graph",
        alt="Left, the idea: one orange bar of fire, and with an electric coil nothing is left. Right, the sum: a bar with 0.78 tonnes from the stone and 0.21 from the fire. With the coil the 0.78 tonnes from the stone stay.")
def f(c):
    page(c, FULL, H)
    a, b = SPLIT["lime"]
    tall = 4.6
    base = 1.1

    def tower(x, parts):
        y = base
        for value, ink in parts:
            bar(c, x - 0.6, y, x + 0.6, y + tall * value, ink)
            y += tall * value
        c.segment((x - 0.95, base), (x + 0.95, base), width=1.6)

    tower(1.6, [(a + b, FIRE)])
    tower(4.9, [])
    tower(8.3, [(a, EQUATION), (b, FIRE)])
    tower(11.6, [(a, EQUATION)])
    for x in (2.75, 9.45):
        arrow(c, [(x, 2.9), (x + 1.0, 2.9)], colour=POWER, width=1.8)
        words(c, x + 0.5, 3.25, "coil", colour=POWER)
    words(c, 1.6, base + tall * (a + b) / 2, "fire")
    words(c, 4.9, base + 0.35, "0")
    words(c, 8.3, base + tall * a / 2, ["stone", f"{a:.2f}"])
    words(c, 8.3, base + tall * (a + b / 2), f"{b:.2f}")
    words(c, 11.6, base + tall * a / 2, ["stone", f"{a:.2f}"])
    c.segment((6.55, 0.5), (6.55, 7.1), color="light", width=1.0)
    words(c, 3.2, 6.75, "the idea")
    cross(c, 4.4, 6.75, 0.2)
    words(c, 9.9, 6.75, "the sum")
    hook(c, 11.1, 6.75, 0.24)
    says(c, 13.2, 0.35, "computed, t for one tonne of quicklime")
