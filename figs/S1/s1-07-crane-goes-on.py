"""S1, Chapter 7, fig:stk-crane-goes-on. The magnet off and on. The moving figure shows one of the two at a time."""

from _s1 import Art, box, page
from _s1_07 import STAYS, big_magnet, piece

from chb.figlib import FULL, figure

COLOURS = "real"
LIFTS = (("steel", 1.55, 0.62), ("bucket", 3.0, 0.6), ("pan", 4.6, 0.62))


@figure("s1-07-crane-goes-on", size=(FULL, 3.2), kind="drawing",
        alt="Two pictures of the round magnet over the old things. Off: a can with a square sign, a metal bucket and a pan lie on the ground with a tyre, a wooden chair, a can with a round sign and a "
            "ball. On: the first can, the bucket and the pan hang from the magnet, and the other four things are still on the ground.")
def crane_goes_on(c):
    page(c, FULL, 3.2)
    a = Art(c)
    for k, word in enumerate(("off", "on")):
        x = 0.05 + 6.83 * k
        a.shape(box(x, 0.05, x + 6.53, 8.08, 0.3), "#E4F2FA", None)
        a.shape(box(x, 0.05, x + 6.53, 2.1, 0.3), "#D9CDB8", None)
        a.c.path(box(x, 0.05, x + 6.53, 8.08, 0.3), closed=True, color="#C9B99C", width=1.0)
        big_magnet(c, (x + 3.1, 7.95), 6.2, 2.35)
        a.word((x + 0.8, 7.45), word)
        for name, p, s, turn in STAYS:
            piece(c, name, (x + 0.92 * p[0] - 0.05, p[1] + 0.95), 0.86 * s, turn)
        for name, u, s in LIFTS:
            if k:
                high = {"steel": 2.5 * 0.85, "bucket": 2.28, "pan": 1.15}[name]
                piece(c, name, (x + u, 6.2 - high * s), s)
            else:
                piece(c, name, (x + u - 0.15, 0.3), s)
