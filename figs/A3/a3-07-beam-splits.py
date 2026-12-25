"""A3, Chapter 7, fig:ift-beam-splits. One beam becomes two, and what meets goes to two places."""

from _a3_07 import BEAM, ONE, TWO, detector, lamp, mirror, page, panel, say, splitter
from chb.figlib import FULL, figure


@figure("a3-07-beam-splits", size=(FULL, 3.1), aspect="auto", kind="drawing",
        alt="Two pictures of the same plate with two mirrors. Left, the light on its way out: half goes on to the right mirror, half turns up to the other. "
            "Right, the light on its way back: one part goes down to the detector and one part back to the lamp.")
def beam_splits(c):
    page(c, FULL, 3.1)
    for x0, title in ((0.1, "on the way out"), (6.85, "on the way back")):
        panel(c, x0, 0.1, x0 + 6.5, 7.75)
        say(c, x0 + 3.25, 7.35, title, hue="muted")
    x, y = 2.95, 3.9
    lamp(c, 0.75, y)
    c.arrow((1.35, y), (x - 0.25, y), color=BEAM, width=2.6)
    c.arrow((x, y), (x + 2.35, y), color=BEAM, width=1.4)
    c.arrow((x, y), (x, y + 2.0), color=BEAM, width=1.4)
    splitter(c, x, y, 0.7)
    mirror(c, x + 2.4, y, 1.4)
    mirror(c, x, y + 2.05, 1.4, way="up")
    detector(c, x, y - 2.0, 1.1)
    say(c, x + 1.35, y + 0.4, "half")
    say(c, x + 0.25, y + 1.2, "half", pos="right")
    say(c, x + 0.75, 1.65, "detector", pos="right")
    say(c, x - 0.3, 0.6, "nothing has met yet")
    x = 9.7
    lamp(c, 7.5, y)
    c.arrow((x + 2.4, y + 0.1), (x + 0.3, y + 0.1), color=ONE, width=1.4)
    c.arrow((x - 0.08, y + 2.05), (x - 0.08, y + 0.35), color=TWO, width=1.4)
    for s, hue in ((-0.08, TWO), (0.08, ONE)):
        c.arrow((x + s, y - 0.15), (x + s, y - 1.95), color=hue, width=1.2)
        c.arrow((x - 0.15, y + s), (x - 1.55, y + s), color=hue, width=1.2, dash="dashed")
    splitter(c, x, y, 0.7)
    mirror(c, x + 2.4, y, 1.4)
    mirror(c, x, y + 2.05, 1.4, way="up")
    detector(c, x, y - 2.0, 1.1)
    say(c, x + 0.35, y - 0.95, "they meet", pos="right")
    say(c, x - 0.95, y + 0.5, "lost", hue="muted")
    say(c, x + 0.4, 0.6, "what is missing below goes back to the lamp", small=True)
