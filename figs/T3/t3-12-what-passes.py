"""T3, Chapter 12, fig:gwr-what-passes. The same twenty invented substances before two sieves, counted from one list."""

from _t3 import GREY, MASS, WRONG, page, words
from _t3_12 import SULFUR, TWENTY, sieve, substance

from chb.figlib import FULL, figure


@figure("t3-12-what-passes", size=(FULL, 3.4), kind="drawing",
        alt="Two panels with twenty marks each. A list stops 3 and lets 17 pass, and 4 of the 17 do harm. The duty to show data "
            "stops 12 and lets 8 pass. 8 of the 12 are harmless, and 3 of the 8 do harm.")
def views(c):
    page(c, FULL, 3.4)
    for x, name, ink, held in ((3.45, "the list", MASS, [s for s in TWENTY if s[1]]), (10.0, "the duty to show data", SULFUR, [s for s in TWENTY if not s[2]])):
        gone = [s for s in TWENTY if s not in held]
        words(c, x, 8.25, name, colour=ink)
        for i, s in enumerate(held):
            substance(c, x - 1.6 + 0.8 * (i % 5), 5.4 + 0.65 * (i // 5), s[0], s[2])
        sieve(c, x, 4.85, 5.0, ink, 13)
        for i, s in enumerate(gone):
            substance(c, x - 2.55 + 0.63 * (i % 9), 3.55 - 0.65 * (i // 9), s[0], s[2])
        words(c, x, 4.35, f"{len(held)} stopped above, {len(gone)} passed below", colour="ink")
        assert (len(held), len(gone)) in ((3, 17), (12, 8))
        bad = sum(s[0] for s in gone)
        good = sum(not s[0] for s in held)
        words(c, x, 1.95, f"harmful and let through: {bad}", colour=WRONG)
        words(c, x, 1.45, f"harmless and stopped: {good}", colour=GREY)
    c.segment((6.73, 1.2), (6.73, 8.3), color="light", width=0.8)
    for x, s, t in ((0.6, (True, True), "does harm"), (4.2, (False, True), "does no harm"), (8.3, (False, False), "with a ring: not tested")):
        substance(c, x, 0.5, *s)
        words(c, x + 0.35, 0.5, t, pos="right", colour="mutedtext")
