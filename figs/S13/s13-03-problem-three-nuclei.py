"""S13, Chapter 3, fig:zed-problem-three-nuclei. Three nuclei to name: boron-11, carbon-11 and beryllium-9."""

from _s13 import nucleus, page

from chb.figlib import FULL, figure


@figure("s13-03-problem-three-nuclei", size=(FULL, 1.2), kind="particles",
        alt=("Three nuclei as heaps of balls. The first has 5 balls with a plus and 6 without a sign. The second has 6 with a plus "
             "and 5 without. The third has 4 with a plus and 5 without."))
def three(c):
    page(c, FULL, 1.2)
    for k, (p, n) in enumerate(((5, 6), (6, 5), (4, 5))):
        x = 2.3 + 4.43 * k
        nucleus(c, x, 1.85, p, n, 0.27)
        c.text((x, 0.35), str(k + 1), pos="center", color="mutedtext")
