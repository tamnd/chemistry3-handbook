"""P1, Chapter 8, fig:pul-pull-minus-shield. The outer electron of sodium, the pull on it and the push on it."""

from _p1_08 import LEFT, PULL, PUSH, cloud, electron, nucleus, road

from chb.figlib import FULL, figure

LONG = 0.40                                             # length of the arrow for one proton
KEPT = round(road("Na"), 1)


@figure("p1-08-pull-minus-shield", size=(FULL, 2.3), kind="drawing",
        alt="A sodium atom. A nucleus with 11 plus stands in a small cloud of ten electrons. One electron sits far "
            "outside. Three arrows to scale start at it: a long one to the nucleus, the pull of 11 protons, a slightly "
            "shorter one away from the nucleus, the push of the ten electrons, and a short one to the nucleus, the "
            "rest, 1.8.")
def pull_minus_shield(c):
    assert KEPT == 1.8
    cloud(c, 0, 0, 3.0, k=0.86)
    cloud(c, 0, 0, 1.55, k=0.55)
    nucleus(c, 0, 0, 11, r=0.45)
    c.text((0, -1.0), "10 electrons", size="footnotesize")
    c.text((0, -2.2), "3s electron", size="footnotesize")
    ex, ey = 2.75, 0.0
    electron(c, ex, ey, r=0.2)
    x0 = 9.4
    c.path([(ex + 0.3, ey), (3.6, 0)], color="muted", width=0.5, dash="dashed")
    c.path([(3.6, 1.75), (3.6, -1.75)], color="muted", width=0.5)
    for y, a, b, colour, word in ((1.3, x0, x0 - 11 * LONG, PULL, "pull of 11 protons"),
                                  (0.0, x0 - 11 * LONG, x0 - KEPT * LONG, PUSH, "push of 10 electrons"),
                                  (-1.3, x0, x0 - KEPT * LONG, LEFT, "what is left")):
        c.arrow((a, y), (b, y), color=colour, width=2.2)
        c.text((9.9, y), word, pos="right", color=colour)
    c.path([(x0, 1.75), (x0, -1.75)], color="muted", width=0.5, dash="dashed")
    c.path([(x0 - 11 * LONG, 1.75), (x0 - 11 * LONG, -0.4)], color="muted", width=0.5, dash="dashed")
    c.path([(x0 - KEPT * LONG, 0.4), (x0 - KEPT * LONG, -1.75)], color="muted", width=0.5, dash="dashed")
