"""S1, Chapter 7, fig:stk-some-coins-some-spoons. Two spoons and two coins that look the same: one of each sticks."""

from _s1 import INK, Art, oval, page, shadow, spoon, strip
from _s1_07 import held

from chb.figlib import FULL, figure

COLOURS = "real"


def coin(a):
    a.shape(oval((0, 0), 0.55, 0.55, n=50), "#D79A5B", "#6E4316", 1.3)
    a.shape(oval((0, 0), 0.42, 0.42, n=50), "#E2AC70", "#6E4316", 0.8)
    a.shape([(0.0, 0.26), (0.08, 0.08), (0.26, 0.06), (0.12, -0.06), (0.17, -0.25), (0, -0.14), (-0.17, -0.25), (-0.12, -0.06), (-0.26, 0.06), (-0.08, 0.08)], "#A8692E", None)


@figure("s1-07-some-coins-some-spoons", size=(FULL, 2.6), kind="drawing",
        alt="Two pictures, and in each the grandfather holds the magnet in his hand. Left, with the word pull: a metal spoon and a brown coin hang from the magnet. Right, with the words no pull: a spoon and "
            "a coin that look the same lie on the table, and nothing hangs from the magnet.")
def some_coins_some_spoons(c):
    page(c, FULL, 2.6)
    for k, (x, _, _, _) in enumerate(strip(c, 2, FULL, 2.6, top=1.75)):
        a = Art(c, (x + 3.4, 5.2), 1.15)
        if k == 0:
            spoon(Art(c, (x + 2.75, 2.0), 0.72), "metal")
            coin(Art(c, (x + 4.05, 4.22)))
        else:
            shadow(Art(c, (x + 2.7, 0.98)), 1.4)
            spoon(Art(c, (x + 1.1, 1.0), 0.72, turn=-88), "metal")
            coin(Art(c, (x + 5.0, 1.1)))
        held(a, arm=(2.0, 0.6))
        Art(c).word((x + 1.7 - 0.25 * k, 3.4 + 0.35), ("pull", "no pull")[k], color=INK)
