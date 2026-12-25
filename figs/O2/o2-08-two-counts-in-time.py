"""O2, Chapter 8, fig:mic-time. The near and the far product against time. The still twin of interactive/near-far-time."""

from _o2_08 import CONSTANTS, FAR, FULL, NEAR, curves, figure, page, say

H = 2.6


@figure("o2-08-two-counts-in-time", size=(FULL, H), aspect="auto", kind="graph",
        alt="A graph of the share in per cent against time, with equal steps for equal factors from 0.1 to 3000. The orange line of the near product climbs first, has its top of about 80 per cent near the time 4, and falls. The blue dashed line of the far product climbs slowly, crosses the orange line near the time 70 and ends at 98 per cent.")
def counts(c):
    page(c, FULL, H)
    at = curves(c, (1.2, 1.05, 13.2, 5.75), CONSTANTS, words=(("near product", NEAR, 0.55, 0.9), ("far product", FAR, 2.95, 0.88)))
    say(c, 0.2, 6.3, "share in \\%", "mutedtext", "right")
    say(c, 7.2, 0.28, "time (equal steps for equal factors)", "mutedtext")
    x, y = at(1.836, 0.478)
    c.circle((x, y), 0.16, color="ink", width=1.0)
    say(c, x + 0.3, y, "the crossing", "ink", "right")
