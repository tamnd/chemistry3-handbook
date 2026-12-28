"""T3, Chapter 8, fig:dgr-stuck-thinned-changed-gone. Four jars in which the instrument finds nothing in the water."""

from _t3 import GONE, MARK, RIGHT, WRONG, arrow, page, tint, words
from _t3_08 import MUD, jar, mud, water

from chb.figlib import FULL, figure


@figure("t3-08-stuck-thinned-changed-gone", size=(FULL, 3.4), kind="drawing",
        alt="Four jars. In the first the molecules sit in the mud on the ground, whole. In the second, much larger, a few molecules "
            "are far apart. In the third the molecules have been broken into short pieces. In the fourth there is only water, and "
            "carbon dioxide leaves at the top.")
def views(c):
    page(c, FULL, 3.4)
    def small(x, y, n=6, ink="ink", dot=True):
        c.path([(x + 0.11 * i, y + (0.045 if i % 2 else -0.045)) for i in range(n)], color=ink, width=1.5, layer=MARK)
        if dot:
            c.circle((x - 0.07, y), 0.085, fill=ink, color=None, layer=MARK)
    JARS = ((1.55, 2.3, "stuck", "whole, in the mud"), (5.0, 3.6, "thinned", "whole, too few to see"), (8.6, 2.3, "changed", "pieces, another name"), (11.8, 2.3, "gone", "gas and cells"))
    for x, w, name, what in JARS:
        jar(c, x, 2.1, w, 4.6, 0.78, lid=False)
        mud(c, x - w / 2 + 0.05, x + w / 2 - 0.05, 2.14, 2.75, seed=round(x))
        words(c, x, 1.55, name, colour=RIGHT if name == "gone" else WRONG)
        words(c, x, 1.05, what, colour="mutedtext")
    for x, y in ((0.65, 2.58), (1.6, 2.58), (0.95, 2.32), (1.9, 2.32)):
        small(x, y)
    for x, y in ((3.7, 5.0), (5.9, 3.5)):
        small(x, y)
    for x, y in ((7.8, 5.0), (8.9, 4.6), (8.0, 3.8), (8.95, 3.6), (8.2, 3.1)):
        small(x, y, n=3, ink=WRONG)
        small(x + 0.42, y + 0.18, n=3, ink=WRONG, dot=False)
    for x in (11.2, 11.8, 12.4):
        arrow(c, [(x, 5.2), (x, 7.0)], colour=GONE, width=1.6)
    words(c, 11.8, 7.35, "CO$_2$", colour=GONE)
    for x, y in ((11.1, 3.6), (11.9, 4.3), (12.4, 3.3), (11.5, 3.1)):
        c.circle((x, y), 0.13, fill=tint(MUD, 0.35), color=MUD, width=0.8, layer=MARK)
    words(c, 5.0, 8.1, "the instrument finds nearly nothing in the water of all four")
