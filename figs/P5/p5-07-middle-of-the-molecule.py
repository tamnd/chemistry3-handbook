"""P5, Chapter 7, fig:ram-middle. Each atom goes through the middle to the other side: what does the dance look like then?"""

from _p5 import GREY, STRUT, page
from _p5_07 import AGAINST, IN_STEP, dioxide

from chb.figlib import figure


def turned(ways):
    """Each arrow goes to the atom on the other side and points the other way."""
    return tuple(-w for w in reversed(ways))


assert turned(IN_STEP) == IN_STEP and turned(AGAINST) == tuple(-w for w in AGAINST)


@figure("p5-07-middle-of-the-molecule", size=(5.3, 2.5), kind="drawing",
        alt="Two columns. Left, carbon dioxide in step, both arrows outward; a long arrow with the words through the middle leads to the same picture below, and under it the words: the same, so no dipole. Right, the dance against each other; below all three arrows are turned around, and the words: turned around, so a valley.")
def middle(c):
    page(c, 5.3, 2.5)
    c.segment((6.73, 0.4), (6.73, 6.1), color="light", width=0.7)
    for x, ways, name, words in ((3.4, IN_STEP, "in step", "the same: no dipole"), (10.1, AGAINST, "against each other", "turned around: a valley")):
        c.text((x, 5.95), STRUT + name)
        for y, w in ((4.5, ways), (1.75, turned(ways))):
            dioxide(c, x, y, w, size=1.15)
        c.arrow((x, 3.95), (x, 2.75), color=GREY, width=1.2)
        c.text((x + 0.15, 3.35), STRUT + "through the middle", pos="right", size="small", color="mutedtext", gap=0)
        c.text((x, 0.75), STRUT + words)
