"""S1, Chapter 9, fig:grn-problem-which-grains. Problem: which lens shows salt, and which one shows sand?"""

from _s1 import lens, number, page
from _s1_09 import view

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-09-problem-which-grains", size=(FULL, 2.4), kind="drawing",
        alt="Two hand lenses with the numbers 1 and 2. In lens 1 lie small round stones in brown, yellow and grey. In lens 2 lie small white boxes.")
def problem_which_grains(c):
    page(c, FULL, 2.4)
    for k, (what, n, size) in enumerate((("sand", 10, 0.88), ("salt", 12, 0.78))):
        p = (2.75 + 6.35 * k, 3.55)
        view(c, p, 2.15, what, n, size, seed=11 + k)
        lens(c, p, 2.15, handle=-35)
        number(c, (p[0] - 2.3, 5.45), k + 1)
