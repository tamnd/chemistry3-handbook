"""S2, Chapter 11, fig:jrn-problem-missing-word. Problem: four changes, and the word on each arrow is missing."""

from _s2 import INK, Art, four, page, pool, rim, star, the_sun, tray
from _s2_11 import can, cup, flake, ice, way

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-11-problem-missing-word", size=(FULL, 3.1), kind="drawing",
        alt="Four pictures with numbers. In each one an arrow with a question mark goes from the left thing to the right thing. One: a block of ice, then "
            "a small puddle. Two: a wet star on a tray under the Sun, then the dry tray. Three: a dry cold can, then a can with many drops. Four: a cup of "
            "water, then a block of ice with a star of snow.")
def problem_missing_word(c):
    page(c, FULL, 3.1)
    for k, b in enumerate(four(c, 3.1)):
        l, r = Art(c, (b[0] + 1.75, b[1] + 0.55)), Art(c, (b[0] + 5.05, b[1] + 0.55))
        way(c, [(b[0] + 2.95, b[1] + 1.35), (b[0] + 3.85, b[1] + 1.35)])
        c.text((b[0] + 3.35, b[1] + 2.05), r"\textbf{?}", size="huge", color=INK)
        if k == 0:
            ice(l.sub((0, 0.1), 1.2))
            pool(r.sub((0, 0.55)), rim(1.05))
        elif k == 1:
            for q in (l, r):
                tray(q.sub((0, 0.75), 0.62))
            star(l.sub((0, 0.8), 0.62))
            the_sun(Art(c, (b[0] + 3.3, b[3] - 0.6), 0.42))
        elif k == 2:
            can(l.sub((0, 0.1), 1.05), False)
            can(r.sub((0, 0.1), 1.05))
        else:
            cup(l.sub((0, 0.1), 1.1), 0.7)
            ice(r.sub((0, 0.1), 0.95), 0.65, 1.15)
            flake(r.sub((0, 1.85), 0.35))
