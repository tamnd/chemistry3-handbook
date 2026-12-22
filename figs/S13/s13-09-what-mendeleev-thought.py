"""S13, Chapter 9, fig:mos-what-mendeleev-thought. Two witnesses about tellurium, and what Mendeleev said to each."""

from _s13 import page
from _s13_09 import RED, TEAL
from _s13_tags import box, link

from chb.figlib import FULL, figure


@figure("s13-09-what-mendeleev-thought", size=(FULL, 2.05), kind="drawing",
        alt="Four boxes. The chemistry says: tellurium stands before iodine. Mendeleev: I believe it. Today: right. The scale says: tellurium has the mass 128. Mendeleev: it cannot be 128. Today: 127.60, so he was wrong here.")
def witnesses(c):
    page(c, FULL, 2.05)
    w, g = 3.75, 2.54 * FULL / 3
    for y, colour, a, b, d, good in (
            (3.75, TEAL, ["the chemistry says:", "tellurium is first"], ["Mendeleev:", "yes, it is first"], ["today:", "right"], True),
            (1.25, RED, ["the scale says:", "tellurium has 128"], ["Mendeleev:", "it cannot be 128"], ["today:", "127.60: he was wrong"], False)):
        p = box(c, g * 0.5, y, w, 1.35, a, "#6B7280")
        q = box(c, g * 1.5, y, w, 1.35, b, "#6B7280")
        r = box(c, g * 2.5, y, w, 1.35, d, colour, strong=True)
        link(c, p, q)
        link(c, q, r)
