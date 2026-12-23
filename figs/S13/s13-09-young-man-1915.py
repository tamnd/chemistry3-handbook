"""S13, Chapter 9, fig:mos-young-man-1915. The life of Henry Moseley as a line of years."""

from _s13 import page
from _s13_09 import GREY, RED, TEAL

from chb.figlib import FULL, figure, tint


@figure("s13-09-young-man-1915", size=(FULL, 2.2), kind="graph",
        alt="A line of years from 1887 to 1915. Born in November 1887. Student in Oxford from 1906 to 1910. A dark part from September 1910 to October 1914 is his time in research, in Manchester and Oxford. The staircase is of December 1913. He was killed on 10 August 1915.")
def life(c):
    page(c, FULL, 2.2)
    x0, x1, y = 0.9, 2.54 * FULL - 0.9, 2.75
    at = lambda t: x0 + (x1 - x0) * (t - 1887.9) / (1915.6 - 1887.9)
    parts = ((1887.9, 1906.8, tint(GREY, 0.75), "child and pupil"), (1906.8, 1910.7, tint(GREY, 0.45), "student"), (1910.7, 1914.8, TEAL, "research"), (1914.8, 1915.6, RED, ""))
    for a, b, fill, words in parts:
        c.polygon([(at(a), y - 0.32), (at(b), y - 0.32), (at(b), y + 0.32), (at(a), y + 0.32)], fill=fill, color="white", width=0.6)
        if words:
            c.text(((at(a) + at(b)) / 2, y), words, pos="center", color="white" if fill == TEAL else "ink", gap=0)
    marks = ((1887.9, 1, "right", ("1887", "born")), (1906.8, 1, "center", ("1906", "Oxford")), (1910.7, 1, "center", ("1910", "Manchester")),
             (1913.95, -1, "left", ("December 1913", "the staircase")), (1914.3, 1, "right", ("1914", "the holes")), (1915.6, -1, "left", ("August 1915", "killed, aged 27")))
    for t, up, side, (a, b) in marks:
        far = 1.55 if (t, up) == (1915.6, -1) else 0.42
        c.segment((at(t), y + up * 0.32), (at(t), y + up * (0.32 + far)), color="ink", width=0.7)
        top = y + up * (0.32 + far + 0.22)
        for k, words in enumerate((b, a) if up > 0 else (a, b)):
            c.text((at(t) + (0.05 if side == "right" else -0.05 if side == "left" else 0) - (0.1 if side == "right" else 0), top + up * 0.42 * k), words, pos={"center": "center", "right": "right", "left": "left"}[side], gap=0,
                   color=RED if t > 1915 else "ink")
