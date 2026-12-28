"""T3, Chapter 7, fig:cgr-same-chain. The same piece of chain from oil and from cane."""

from _t3 import MARK, page, tint, words
from _t3_07 import OLD, YOUNG, atom, cane

from chb.figlib import FULL, figure


@figure("t3-07-same-chain", size=(FULL, 2.7), kind="structure",
        alt="Two chains of ten carbon atoms with two hydrogen atoms at each. The upper one is from oil and the lower one from cane. "
            "Angles, bonds and lengths are the same. Only the drawn colour of the carbon atoms differs.")
def views(c):
    page(c, FULL, 2.7)
    for y, ink, name in ((5.2, OLD, "from oil"), (2.6, YOUNG, "from cane")):
        words(c, 0.4, y, name, pos="right", colour=ink)
        pts = [(3.3 + 0.95 * i, y + (0.28 if i % 2 else -0.28)) for i in range(10)]
        c.path([(2.7, y), *pts, (12.45, y)], color="ink", width=1.6)
        for i, (px, py) in enumerate(pts):
            s = 1 if i % 2 else -1
            for d in (-0.24, 0.24):
                c.segment((px, py), (px + d, py + s * 0.55), color="ink", width=1.0)
                c.circle((px + d, py + s * 0.55), 0.09, fill="white", color="ink", width=0.8, layer=MARK)
            c.circle((px, py), 0.2, fill=ink if ink == OLD else tint(ink, 0.45), color=ink, width=1.0, layer=MARK)
    words(c, 7.5, 3.92, "every angle, every bond and every length is the same", colour="mutedtext")
    words(c, 6.73, 0.75, "large dots: carbon, small dots: hydrogen. The colour is a mark of ours, no atom has it.", colour="mutedtext")
