"""P2, Chapter 7, fig:cat-opening. The same peroxide in four glasses, one that is left as it is and three with yeast."""

from _p2_07 import glass

from chb.figlib import FULL, figure

W, H = 1.9, 3.4


@figure("p2-07-opening", size=(FULL, 2.75), kind="apparatus",
        alt="Four glasses with the same clear liquid. The first has no yeast and stands still. The other three have a "
            "layer of yeast on the floor: at the start there are a few bubbles, a little later the glass is full of "
            "foam to the rim, and at the end foam runs over the rim and down the outer side.")
def opening(c):
    glass(c, 0, 0, W, H, 0.3)
    glass(c, 4.4, 0, W, H, 0.3, bubbles=5, seed=3, yeast=True)
    glass(c, 7.8, 0, W, H, 0.27, foam=0.72, bubbles=12, seed=4, yeast=True)
    glass(c, 11.2, 0, W, H, 0.24, foam=1.02, over=True, bubbles=12, seed=5, yeast=True)
    c.text((W / 2, -0.55), "no yeast")
    c.text((W / 2, -1.05), "after a year", color="muted")
    for x, under in ((4.4, "at once"), (7.8, "a little later"), (11.2, "after a minute")):
        c.text((x + W / 2, -0.55), "with yeast")
        c.text((x + W / 2, -1.05), under, color="muted")
    c.segment((3.15, -1.1), (3.15, 4.2), color="muted", width=0.6)
