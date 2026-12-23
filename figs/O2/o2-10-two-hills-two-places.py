"""O2, Chapter 10, fig:dir-two-hills. The first passes at ortho, meta and para for toluene (from the factors) and for an ester (for the eye)."""

import math

from _o2 import page
from _o2_10 import CENTRE, FACTOR, GREY, OUT, say, smooth

from chb.figlib import FULL, figure

H = 2.9
RT = 8.314462618e-3 * 343.15
LEFT = [-RT * math.log(f) for f in FACTOR["toluene"]]                  # kJ/mol, at 70 degrees C
RIGHT = [15.0, 7.0, 16.0]                                              # for the eye
PASS, SCALE = 4.7, 0.085                                               # the height of the pass of benzene, and cm for one kJ/mol


@figure("o2-10-two-hills-two-places", size=(FULL, H), aspect="auto", kind="energy-profile",
        alt="Two fields with three hills each, for ortho, meta and para, and a dashed line for the pass of benzene. Left, a guest that helps: the tops are under the line, by 15.4, 5.2 and 17.4 kJ/mol. Right, a guest that harms: all tops are over the line, meta by the least.")
def hills(c):
    page(c, FULL, H)
    for x0, heights, colour, words, numbers in ((0.3, LEFT, CENTRE, "a guest that helps: CH$_3$", True), (7.0, RIGHT, OUT, "a guest that harms: CO$_2$CH$_3$", False)):
        say(c, x0 + 3.0, 7.0, words, colour)
        for k, (name, h) in enumerate(zip(("ortho", "meta", "para"), heights, strict=True)):
            x = x0 + 0.1 + 2.0 * k
            top = PASS + SCALE * h
            c.curve(smooth([(x, 1.2), (x + 0.15, 1.2), (x + 0.95, top), (x + 1.65, top - 1.1), (x + 1.8, top - 1.1)]), color=colour, width=1.6)
            say(c, x + 0.95, 0.4, r"\textit{" + name + "}")
            if numbers:
                c.label((x + 0.95, top + 0.27), f"{h:.1f}".replace("-", "-"), pos="center", color=colour)
        c.segment((x0, PASS), (x0 + 6.1, PASS), color="ink", width=0.9, dash="dashed")
    say(c, 0.35, PASS + 0.3, "the pass of benzene", pos="right", colour=GREY)
    say(c, 0.35, 6.4, "numbers in kJ/mol", pos="right", colour=GREY)
    say(c, 7.05, 6.4, "drawn for the eye", pos="right", colour=GREY)
    c.segment((6.65, 0.3), (6.65, 7.2), color="light", width=0.8)
