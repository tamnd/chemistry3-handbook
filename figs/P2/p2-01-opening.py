"""P2, Chapter 1, fig:eqp-opening. Four moments of one glass on a kitchen scale: the reading falls and then stands."""

from _p2_01 import ACID, SODA, heap, reading, scale, tumbler

from chb.figlib import FULL, figure

COLOURS = "real"   # dark mode of the site keeps them

ALT = ("Four times the same kitchen scale with a glass of water and two papers. At 0 seconds two heaps of powder lie on "
       "the papers and the scale shows 300.0 g. At 10 seconds the glass foams and the scale shows 298.3 g. At 60 "
       "seconds there are few bubbles and it shows 295.4 g. At 120 seconds the glass is calm and it shows 295.0 g.")


@figure("p2-01-opening", size=(FULL, 2.05), alt=ALT, kind="story")
def opening(c):
    for k, (t, foam, bubbles, level) in enumerate(((0, 0, 0, 0.42), (10, 0.42, 26, 0.45), (60, 0.0, 14, 0.46),
                                                   (120, 0, 0, 0.46))):
        x = 3.42 * k
        pan = scale(c, x, 0, f"{reading(t):.1f} g", w=3.1)
        tumbler(c, x - 0.72, pan, w=1.4, foam=foam, bubbles=bubbles, level=level, seed=k + 2)
        for at, colour, words in ((0.4, SODA, "soda"), (1.1, ACID, "acid")):
            heap(c, x + at, pan, 0.44, colour if t == 0 else None)
            if t == 0:
                c.text((x + at, pan + 0.45), words, color=colour)
        c.text((x, -0.45), f"{t} s")
