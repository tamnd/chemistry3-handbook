"""P5, Chapter 4, fig:shk-wrong-rest. The wrong picture of a still molecule, and the right one of a small motion that gets larger."""

from _p5 import cross, hook, photon
from _p5_04 import (
    BACK,
    FULL,
    GREY,
    RIGHT,
    SHAKE,
    WRONG,
    atom,
    figure,
    page,
    say,
    says,
)

H = 2.9


def pair(c, x, y, swing):
    """Hydrogen chloride with ghosts of the hydrogen at both ends of its swing."""
    h = x + 1.35
    c.segment((x, y), (h, y), color=GREY, width=2.0, layer=BACK)
    atom(c, x, y, "Cl", 0.36)
    if swing:
        for s in (-1, 1):
            c.circle((h + s * swing, y), 0.2, color=GREY, width=0.7, dash="dotted")
        c.arrow((h - swing, y - 0.45), (h + swing, y - 0.45), color=SHAKE, width=1.2, both=True)
    atom(c, h, y, "H", 0.2)


@figure("p5-04-wrong-spring-at-rest", size=(FULL, H), kind="drawing",
        alt="Left, crossed out: a still molecule, then a wave of light, then a shaking molecule. Right, with a hook: a molecule that already moves a little, then the same wave, then the same molecule with a larger motion.")
def draw(c):
    page(c, FULL, H)
    for x0, mark, head, colour, small, large in ((0.5, cross, "still before the light", WRONG, 0, 0.55), (7.2, hook, "moving before the light", RIGHT, 0.24, 0.42)):
        mark(c, x0 + 0.25, 6.75)
        say(c, x0 + 0.7, 6.75, head, size="normalsize", color=colour)
        say(c, x0 + 0.1, 5.3, "before")
        pair(c, x0 + 2.4, 5.3, small)
        photon(c, (x0 + 0.6, 3.75), (x0 + 3.0, 3.75), colour=SHAKE)
        say(c, x0 + 3.25, 3.75, "one photon")
        say(c, x0 + 0.1, 2.0, "after")
        pair(c, x0 + 2.4, 2.0, large)
    c.segment((6.75, 0.8), (6.75, 7.0), color="light", width=1.0)
    says(c, 13.3, 0.25, "drawn, the swing larger than in truth")
