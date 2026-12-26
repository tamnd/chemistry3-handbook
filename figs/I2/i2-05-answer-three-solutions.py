"""I2, Chapter 5, fig:hue-answer-solutions. The three measured spectra with their computed colours."""

import numpy as np
from _i2_05 import Strip, W, colour, page, panel, solution, square
from chb.figlib import FULL, figure

COLOURS = "real"
ROWS = (("cobalt", "1: cobalt(II)", 0.9), ("chromate", "2: chromate", 6.0), ("copper", "3: copper(II)", 1.0))


@figure("i2-05-answer-three-solutions", size=(FULL, 1.9), aspect="auto", kind="spectrum",
        alt="Three boxes with the rainbow behind each solution from 400 to 700 nm and the computed colour as a square. 1, cobalt(II): dark near 510 nm, the square is pink. 2, chromate: the blue and violet end is "
            "dark, the square is yellow. 3, copper(II): the red end is dark, the square is light blue.")
def answer_three_solutions(c):
    page(c, FULL, 1.9)
    for k, (name, title, depth) in enumerate(ROWS):
        x = 0.1 + 4.45 * k
        panel(c, x, 0.1, x + 4.3, 4.7, title)
        w, a = solution(name)
        t = np.interp(W, w, a) / a[(w >= 350) & (w <= 750)].max()
        s = Strip(c, x + 0.4, x + 3.9)
        s.rainbow(2.9, 3.7, np.power(10.0, -1.6 * depth * t))
        s.ticks(2.85, (400, 500, 600, 700), unit="")
        square(c, x + 2.15, 1.15, colour(np.power(10.0, -depth * t)), 1.3, 1.2)
