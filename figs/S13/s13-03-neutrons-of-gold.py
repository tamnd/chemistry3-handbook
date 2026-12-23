"""S13, Chapter 3, fig:zed-neutrons-of-gold. The 79 protons and 118 neutrons of gold-197 in rows of twenty."""

from _s13 import page
from _s13_03 import ball

from chb.figlib import FULL, figure

assert 79 + 118 == 197


@figure("s13-03-neutrons-of-gold", size=(FULL, 2.1), kind="particles",
        alt=("The particles in the nucleus of gold, sorted into rows of twenty. 79 red protons with a plus fill four rows, and one "
             "place is empty. 118 grey neutrons fill six rows, and two places are empty."))
def gold(c):
    page(c, FULL, 2.1)
    step, y = 0.47, 5.0
    for kind, n, words in (("p", 79, "79 protons"), ("n", 118, "118 neutrons")):
        rows = -(-n // 20)
        for k in range(n):
            ball(c, kind, 3.6 + step * (k % 20), y - step * (k // 20), 0.2)
        c.text((3.1, y - step * (rows - 1) / 2), words, pos="left", gap=0)
        y -= step * rows + 0.18
