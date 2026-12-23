"""E1, Chapter 9, fig:scl-if. What to do first when something has gone wrong: three frames."""

from _e1 import WATER, page
from _e1_09 import BAD, GOOD, IRON, quad
from _e1_09b import bottle, frame

from chb.figlib import FULL, figure, tint

STEPS = (("bad air", ("Go out at once.", "Leave the bottles.", "Call from outside.")), ("in the eye or on the skin", ("Rinse at once, running", "water, 20 min at least.", "Call while you rinse.")),
         ("swallowed", ("Call at once.", "Do not make the", "person throw up.")))


@figure("e1-09-if-it-happened", size=(FULL, 2.5), kind="drawing",
        alt="Three frames. Bad air: a person goes out of the door; go out at once, leave the bottles, call from outside. In the eye or on the skin: water runs from a tap; "
            "rinse at once with running water for at least 20 minutes, call while you rinse. Swallowed: a telephone beside a closed bottle; call at once, do not make the "
            "person throw up.")
def frames(c):
    page(c, FULL, 2.5)
    w, g = 4.3, 0.25
    for k, (title, lines) in enumerate(STEPS):
        x = 0.05 + k * (w + g)
        frame(c, x, 0.1, w, 5.6, title, k + 1)
        for j, words in enumerate(lines):
            c.text((x + 0.3, 1.7 - 0.52 * j), words, pos="right", gap=0)
        if k == 0:
            quad(c, x + 2.4, 2.4, x + 3.8, 5.2, color=IRON, width=1.8, fill=tint(GOOD, 0.8))
            c.circle((x + 1.3, 4.5), 0.27, color=IRON, width=1.4)
            c.path([(x + 1.3, 4.22), (x + 1.25, 3.3), (x + 0.9, 2.45)], color=IRON, width=2.2)
            c.path([(x + 1.25, 3.3), (x + 1.7, 2.9), (x + 1.65, 2.45)], color=IRON, width=2.2)
            c.path([(x + 0.85, 3.6), (x + 1.28, 3.95), (x + 1.75, 3.65)], color=IRON, width=2.0)
            c.arrow((x + 1.95, 3.9), (x + 3.1, 3.9), color=GOOD, width=2.2)
        elif k == 1:
            c.path([(x + 0.5, 5.0), (x + 2.2, 5.0), (x + 2.2, 4.6)], color=IRON, width=5)
            c.segment((x + 2.2, 4.5), (x + 2.2, 2.45), color=WATER, width=6)
            c.path([(x + 1.0, 3.1), (x + 1.7, 3.55), (x + 2.6, 3.55), (x + 3.4, 3.15)], color="#B45309", width=9)
        else:
            c.rounded_rect(x + 0.8, 2.5, x + 2.0, 5.1, 0.15, color=IRON, width=1.6, fill="white")
            quad(c, x + 0.92, 2.95, x + 1.88, 4.85, color=None, fill=tint(GOOD, 0.75))
            c.circle((x + 1.4, 2.72), 0.1, color=IRON, width=1.0)
            bottle(c, x + 2.5, 2.5, 1.2, 2.4, BAD, "", lock=True)
