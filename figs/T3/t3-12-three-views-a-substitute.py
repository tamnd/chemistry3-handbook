"""T3, Chapter 12, fig:gwr-three-views-a-substitute. Seen, drawn, written: a new label, a new bridge in the molecule, and two trends in one clinic."""

from _t3 import MASS, arrow, page, says, words
from _t3_12 import SULFUR, bisphenol, pack

from chb.figlib import FULL, figure


@figure("t3-12-three-views-a-substitute", size=(FULL, 3.2), kind="three-views",
        alt="Three panels. Seen: a bottle with an old label, and the same bottle with a new label, Free of BPA. Drawn: bisphenol A "
            "and bisphenol S, two molecules that differ in the bridge in the middle. Written: in the samples of one clinic "
            "bisphenol A falls by 6.3 percent a year and bisphenol S rises by 3.9 percent a year.")
def views(c):
    page(c, FULL, 3.2)
    for x, t in ((2.1, "seen"), (6.9, "drawn"), (11.6, "written")):
        words(c, x, 7.65, t, colour="mutedtext")
    for x in (4.1, 9.7):
        c.segment((x, 0.5), (x, 7.7), color="light", width=0.8)
    pack(c, 2.1, 4.6, 2.3, 1.7, "Bottle", "bottle", MASS)
    arrow(c, [(2.1, 4.35), (2.1, 3.65)], colour="ink")
    pack(c, 2.1, 1.35, 2.3, 1.7, ["Bottle", "Free of BPA"], "bottle", MASS)
    words(c, 2.1, 0.75, "a new label")
    bisphenol(c, 6.9, 5.75, "A", 0.5)
    arrow(c, [(6.9, 4.7), (6.9, 3.95)], colour="ink")
    bisphenol(c, 6.9, 2.9, "S", 0.5)
    words(c, 6.9, 0.75, "a new bridge")
    for x, ink, name, rate, up in ((10.75, MASS, "BPA", "$-$6.3 \\%", -1), (12.45, SULFUR, "BPS", "$+$3.9 \\%", 1)):
        words(c, x, 6.3, name, colour=ink)
        arrow(c, [(x, 4.15 - 1.3 * up), (x, 4.15 + 1.3 * up)], colour=ink, width=2.4)
        words(c, x, 2.1, rate, colour=ink)
    words(c, 11.6, 1.6, "each year", colour="mutedtext")
    words(c, 11.6, 0.75, "one falls, one rises")
    says(c, 13.3, 0.25, "measured in people at one clinic")
