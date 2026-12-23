"""E1, Safety at home, fig:e1-first-steps. Four accidents and the first step of each."""

from _e1 import WATER, page
from _e1_09 import BAD, GOOD, IRON, quad
from _e1_09b import bottle, frame
from _e1_ideas import STRUT

from chb.figlib import FILL, FULL, figure, tint

SKIN = "#F1D3B8"
STEPS = (("in the eye", ("Water at once, a lot.", "Call while it runs.", "Go on until they", "tell you to stop.")), ("on the skin", ("Wet clothes off.", "Water at once, a lot.", "Call while it runs.")),
         ("swallowed", ("Call at once, bottle", "in your hand. Do not", "make the person", "throw up.")), ("bad air", ("All out at once.", "Leave the bottles.", "Call from outside.", "Nobody goes in.")))


@figure("e1-00-eye-skin-swallowed-air", size=(FULL, 2.6), kind="drawing",
        alt="Four frames. In the eye: water runs over an open eye; water at once, call while it runs, go on until they tell you to stop. On the skin: water runs over an arm; wet clothes "
            "off, water at once, call while it runs. Swallowed: a telephone and a closed bottle; call at once with the bottle in your hand, do not make the person "
            "throw up. Bad air: a person goes out of a door; out at once, leave the bottles, call from outside, nobody goes back in.")
def frames(c):
    page(c, FULL, 2.6)
    w, g = 3.2, 0.19
    for k, (title, lines) in enumerate(STEPS):
        x = 0.04 + k * (w + g)
        frame(c, x, 0.08, w, 5.9, title, k + 1)
        for j, words in enumerate(lines):
            c.text((x + 0.13, 2.25 - 0.52 * j), STRUT + words, pos="right", gap=0, size="footnotesize")
        if k < 2:
            c.path([(x + 0.3, 5.6), (x + 1.6, 5.6), (x + 1.6, 5.2)], color=IRON, width=5)
            c.segment((x + 1.6, 5.1), (x + 1.6, 2.8), color=WATER, width=6)
        if k == 0:
            c.path([(x + 0.7, 3.8), (x + 1.15, 4.18), (x + 1.6, 4.3), (x + 2.05, 4.18), (x + 2.5, 3.8), (x + 2.05, 3.42), (x + 1.6, 3.3), (x + 1.15, 3.42)], closed=True,
                   color=IRON, width=1.6, fill="white")
            c.circle((x + 1.6, 3.8), 0.4, color=IRON, width=1.0, fill="#7FA3C7")
            c.circle((x + 1.6, 3.8), 0.17, color=None, fill="ink")
            for u in (-0.75, -0.25, 0.25, 0.75):
                c.segment((x + 1.6 + u, 4.22 - 0.16 * abs(u)), (x + 1.6 + 1.25 * u, 4.55 - 0.16 * abs(u)), color=IRON, width=1.1)
        elif k == 1:
            c.path([(x + 0.05, 3.0), (x + 1.6, 3.55), (x + 2.5, 3.5), (x + 3.0, 3.3), (x + 2.95, 3.1), (x + 2.5, 3.1), (x + 1.7, 3.05), (x + 0.05, 2.62)], closed=True, color=IRON, width=1.0,
                   fill=SKIN, layer=FILL)
        elif k == 2:
            c.rounded_rect(x + 0.4, 2.85, x + 1.45, 5.3, 0.15, color=IRON, width=1.6, fill="white")
            quad(c, x + 0.5, 3.25, x + 1.35, 5.08, color=None, fill=tint(GOOD, 0.75))
            c.circle((x + 0.925, 3.05), 0.09, color=IRON, width=1.0)
            bottle(c, x + 1.85, 2.85, 1.0, 2.2, BAD, "", lock=True)
        else:
            quad(c, x + 1.85, 2.8, x + 2.95, 5.4, color=IRON, width=1.8, fill=tint(GOOD, 0.8))
            c.circle((x + 0.85, 4.8), 0.25, color=IRON, width=1.4)
            c.path([(x + 0.85, 4.54), (x + 0.8, 3.7), (x + 0.5, 2.85)], color=IRON, width=2.2)
            c.path([(x + 0.8, 3.7), (x + 1.2, 3.3), (x + 1.15, 2.85)], color=IRON, width=2.2)
            c.path([(x + 0.42, 3.95), (x + 0.83, 4.3), (x + 1.25, 4.0)], color=IRON, width=2.0)
            c.arrow((x + 1.4, 4.25), (x + 2.45, 4.25), color=GOOD, width=2.2)
