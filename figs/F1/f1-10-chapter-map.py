"""F1, Chapter 10, fig:wav-chapter-map. Four steps from a hum to its lines, each with a small picture and what to ask."""

import cmath
import math

from _f1_10 import FIRST, HEAVY, SECOND, SUM, TURN

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

WORDS = (("a tone", ("amplitude, frequency,", "phase", "Which moment is zero?")),
         ("an arrow", ("both shadows", "at once", "Which way does it turn?")),
         ("the sieve", ("run along,", "add up", "How long do you listen?")),
         ("a line", ("place, width,", "area", "Is its place true?")))


@figure("f1-10-chapter-map", size=(FULL, 2.5), kind="drawing",
        alt="Four small pictures. A tone is a wave with amplitude, frequency and phase: which moment is zero? An arrow in a circle has both shadows at once: which "
            "way does it turn? In the sieve, arrows that stand still add up to a long one, and arrows that turn come back to the start: how long do "
            "you listen? A line is a peak with place, width and area: is its place true?")
def chapter_map(c):
    for i, (head, (one, two, ask)) in enumerate(WORDS):
        x0 = 5.4 * i
        c.text((x0, 7.6), head, pos="right", gap=0)
        c.text((x0, 2.1), one, pos="right", gap=0, color=(FIRST, FIRST, SECOND, SUM)[i])
        c.text((x0, 1.3), two, pos="right", gap=0, color=(FIRST, FIRST, SECOND, SUM)[i])
        c.text((x0, 0.2), ask, pos="right", gap=0, size="footnotesize")
    f = ph.Frame(c, (0, 1), (-1.1, 1.1), box=(0, 2.9, 4.5, 6.7))
    c.segment(f(0, 0), f(1, 0), color="muted", width=0.7)
    c.curve(f.fn(lambda t: math.cos(TURN * 2 * t - 0.7), n=160), color=FIRST, width=1.6)
    mid = (5.4 + 2.1, 4.8)
    c.circle(mid, 1.8, color="muted", width=0.7)
    c.segment((mid[0] - 2.1, mid[1]), (mid[0] + 2.1, mid[1]), color="muted", width=0.6)
    c.segment((mid[0], mid[1] - 2.1), (mid[0], mid[1] + 2.1), color="muted", width=0.6)
    tip = (mid[0] + 1.8 * math.cos(0.9), mid[1] + 1.8 * math.sin(0.9))
    c.segment(tip, (tip[0], mid[1]), color="muted", width=0.7, dash="dashed")
    c.segment(tip, (mid[0], tip[1]), color="muted", width=0.7, dash="dashed")
    c.arrow(mid, tip, color=FIRST, width=HEAVY)
    here = (10.8, 6.2)
    for _ in range(5):
        there = (here[0] + 0.85, here[1])
        c.arrow(here, there, color=SECOND, width=1.3)
        here = there
    here = (12.7, 3.0)
    for k in range(6):
        step = 1.15 * cmath.exp(1j * TURN * k / 6)
        there = (here[0] + step.real, here[1] + step.imag)
        c.arrow(here, there, color="muted", width=1.1)
        here = there
    assert abs(here[0] - 12.7) < 1e-9 and abs(here[1] - 3.0) < 1e-9
    g = ph.Frame(c, (-7, 7), (0, 1.1), box=(16.2, 3.0, 20.7, 6.7))
    c.segment(g(-7, 0), g(7, 0), color="muted", width=0.7)
    c.curve(g.fn(lambda x: 1 / (1 + x * x), n=240), color=SUM, width=1.6)
    c.segment(g(-1, 0.5), g(1, 0.5), width=0.8)
    c.view(-0.1, 21.4, -0.2, 8.0)
