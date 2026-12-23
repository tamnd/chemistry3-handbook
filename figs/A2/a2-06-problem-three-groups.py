"""A2, Chapter 6, fig:cnm-three-groups. The three patterns of three equal groups on a benzene ring, without the kinds."""

from _a2 import page
from _a2_06 import ring, words

from chb.figlib import FULL, figure

H = 1.75
PATTERNS = (("1,2,3", ("R", "R", "R", "", "", ""), 4), ("1,2,4", ("R", "R", "", "R", "", ""), 6), ("1,3,5", ("R", "", "R", "", "R", ""), 2))


@figure("a2-06-problem-three-groups", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three benzene rings with three groups R each: on the corners 1, 2 and 3, on 1, 2 and 4, and on 1, 3 and 5.")
def three(c):
    page(c, FULL, H)
    for k, (name, groups, count) in enumerate(PATTERNS):
        x = 2.25 + 4.48 * k
        assert len(ring(c, x, 2.5, 0.95, groups, marks=False)) == count
        words(c, x, 0.35, name)
