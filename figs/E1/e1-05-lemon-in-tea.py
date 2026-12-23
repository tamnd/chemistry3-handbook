"""E1, Chapter 5, fig:tea-lemon. Tea in hard water without and with a slice of lemon."""

from _e1_05 import HARD, PALE, lemon, lines, mug, page, say, skin

from chb.figlib import FULL, figure


@figure("e1-05-lemon-in-tea", size=(FULL, 1.85), kind="drawing",
        alt="Two cups of tea in hard water. The left cup is dark and has a skin with cracks. In the right cup is a slice of lemon, the tea is lighter, and there is no skin.")
def with_lemon(c):
    page(c, FULL, 1.85)
    s = mug(c, 3.0, 0.9, 2.6, 2.4, 0.8, HARD)
    skin(c, 1.76, 4.24, s, 4, seed=6, width=3.2)
    s = mug(c, 9.0, 0.9, 2.6, 2.4, 0.8, PALE)
    lemon(c, (8.75, s - 0.42), 0.5)
    say(c, 3.0, 4.25, "without lemon")
    say(c, 9.0, 4.25, "with lemon")
    lines(c, 4.9, 3.0, ("a skin with cracks,", "and dark tea"), pos="right")
    lines(c, 10.9, 3.0, ("no skin, and", "lighter tea"), pos="right")
    say(c, 6.0, 0.35, "the same tea, the same hard water, the same minutes", "mutedtext")
