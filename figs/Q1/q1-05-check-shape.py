"""Q1, Chapter 5, fig:hat-check-shape. Four shapes with their signs for the first question: p_z, d with x squared minus y squared, d with z squared, and s."""

from _q1_05 import FULL, INK, axes3, page, shape, text

from chb.figlib import figure

H = 1.95


@figure("q1-05-check-shape", size=(FULL, H), kind="orbital",
        alt="Four shapes, A to D. A: two balls that touch, plus above and minus below. B: four leaves that lie flat, along x with a plus and along y with a minus. C: two long leaves up and down with a plus and a ring with a minus. "
            "D: one ball with a plus.")
def four(c):
    page(c, FULL, H)
    for x, form, k, name in ((1.6, "pz", 1.3, "A"), (5.1, "dx2y2", 1.45, "B"), (8.6, "dz2", 0.68, "C"), (11.9, "s", 1.0, "D")):
        axes3(c, (x, 2.75), k, 1.55 / k, hidden=shape(c, (x, 2.75), k, form), longer=1.7)
        text(c, x, 0.35, name, INK, size="normalsize")
