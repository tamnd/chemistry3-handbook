"""Q1, Chapter 13, fig:scf-why-not-the-right-function. The function of hydrogen, the best single bell, and three bells."""
from _q1_13 import FULL, GREY, SQUARE, TOTAL, TWO, frame, hf, math, page

from chb.figlib import figure

BEST = 8 / (9 * math.pi)


def three(x):
    return sum(w * (2 * g / math.pi) ** 0.75 * math.exp(-g * x * x) for g, w in hf.BELLS)


@figure("q1-13-why-not-the-right-function", size=(FULL, 2.8), kind="graph",
        alt="Three curves along a line through the hydrogen atom, from minus 4 to 4 bohr. The true function has a sharp tip of height 0.56 at the nucleus. The best single bell is round and only 0.28 high, and it is too low far outside. "
            "The mixture of three bells lies on the true function from 0.3 bohr on, but its top is round, at 0.45.")
def ends(c):
    page(c, FULL, 2.8)
    assert round(three(0), 4) == 0.4550 and round((2 * BEST / math.pi) ** 0.75, 2) == 0.28
    assert all(abs(three(x) - math.exp(-x) / math.sqrt(math.pi)) < 0.01 for x in (0.3, 0.5, 1, 2, 3, 4))
    f = frame(c, (-4, 4), (0, 0.6), (1.0, 1.0, 11.8, 6.3))
    f.axes("x", "", "a_0", xticks=range(-4, 5), yticks=(0, 0.2, 0.4, 0.6), over=0.25)
    f.curve(lambda x: (2 * BEST / math.pi) ** 0.75 * math.exp(-BEST * x * x), -4, 4, color=TWO, width=1.5, dash="dashed")
    f.curve(lambda x: math.exp(-abs(x)) / math.sqrt(math.pi), -4, 4, color=GREY, width=2.6, n=400)
    f.curve(three, -4, 4, color=SQUARE, width=1.3, n=400)
    c.text(f(0.35, 0.53), "hydrogen", pos="right", color=TOTAL)
    c.path([f(0.36, 0.53), f(0.09, 0.525)], color=GREY, width=0.7)
    c.text(f(0.75, 0.40), "three bells", pos="right", color=SQUARE)
    c.path([f(0.76, 0.40), f(0.2, three(0.2))], color=SQUARE, width=0.7)
    c.text(f(-1.75, 0.27), "one bell", pos="left", color=TWO)
    c.path([f(-1.74, 0.265), f(-0.95, 0.222)], color=TWO, width=0.7)
