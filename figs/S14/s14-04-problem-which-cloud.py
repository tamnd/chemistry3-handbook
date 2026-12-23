"""S14, Chapter 4, fig:shr-problem-which-cloud. The clouds of O2 (A) and N2 (B) at one scale, without names."""

from _s14_04 import cloud, page, words
from chb.figlib import WIDE, figure

K = 0.0106                                         # cm in the drawing for 1 pm


@figure("s14-04-problem-which-cloud", size=(WIDE, 2.0), kind="orbital",
        alt="Two clouds side by side at one scale, A and B, as lines of equal density, each with two points at the nuclei. Below stands a "
            "bar of 100 pm. In A the points are 1.21 bars apart, in B they are 1.10 bars apart.")
def which(c):
    page(c, WIDE, 2.0)
    cloud(c, "data/S14/clouds-of-three/extract/o2-cloud.csv", (-60.4, 60.4), (2.6, 2.85), K)
    cloud(c, "data/S14/clouds-of-three/extract/n2-cloud.csv", (-54.9, 54.9), (8.2, 2.85), K)
    words(c, (2.6, 0.45), "A", colour="muted")
    words(c, (8.2, 0.45), "B", colour="muted")
    c.segment((5.4 - 50 * K, 0.35), (5.4 + 50 * K, 0.35), color="ink", width=1.4)
    for s in (-1, 1):
        c.segment((5.4 + 50 * K * s, 0.25), (5.4 + 50 * K * s, 0.45), color="ink", width=1.0)
    words(c, (5.4, 0.7), "100 pm", size="footnotesize")
