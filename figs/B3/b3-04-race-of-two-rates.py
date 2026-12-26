"""B3, Chapter 4, fig:rpl-race. The race at a right end (1000 against 50 in a second) and at a wrong end (1 against 99). The width of an arrow is the share of the ends that take this road. Round numbers, chosen for the chapter."""

from _b3 import RIGHT, WRONG, page, tint
from _b3_01 import panel, words
from _b3_strand import APART, duplex
from chb.figlib import FULL, figure

RACES = (("a right end", "GAT", "CTA", 1000, 50), ("a wrong end", "GAG", "CTT", 1, 99))


def road(c, x0, x1, y0, y1, wide, ink):
    """A road that climbs or falls from (x0, y0) to (x1, y1), with a head; wide is its width in cm."""
    h, m = 0.45, (x0 + x1 - 0.45) / 2
    way = [(x0 + (x1 - h - x0) * k / 20, y0 + (y1 - y0) * (3 * (k / 20) ** 2 - 2 * (k / 20) ** 3)) for k in range(21)]
    c.polygon([*[(x, y + wide / 2) for x, y in way], *[(x, y - wide / 2) for x, y in reversed(way)]], fill=ink, color=None)
    d = wide / 2 + 0.16
    c.polygon([(x1 - h, y1 + d), (x1, y1), (x1 - h, y1 - d)], fill=ink, color=None)
    return m


@figure("b3-04-race-of-two-rates", size=(FULL, 2.85), aspect="auto", kind="mechanism",
        alt="Two panels with a short helix and two arrows. At the right end a broad arrow goes on, 1000 in a second, and a thin one is cut, 50 in a second. At the wrong end a thin arrow goes on, 1 in a second, and a broad one is cut, 99 in a second.")
def race(c):
    page(c, FULL, 2.85)
    for k, (title, top, low, on, cut) in enumerate(RACES):
        x = 0.1 + 6.72 * k
        ink = (RIGHT, WRONG)[k]
        panel(c, x, 0.1, x + 6.55, 7.1, ink, 0.965)
        words(c, x + 3.3, 6.75, title, colour=ink)
        duplex(c, x + 0.85, 2.9, top, low, ends=False)
        a = on / (on + cut)
        s = 0.95
        road(c, x + 2.85, x + 4.75, 4.0, 5.2, max(0.035, s * a), RIGHT)
        road(c, x + 2.85, x + 4.75, 3.0, 1.75, max(0.035, s * (1 - a)), WRONG)
        words(c, x + 4.85, 5.35, "goes on", "right", RIGHT)
        words(c, x + 4.85, 4.93, f"{on} in 1 s", "right")
        words(c, x + 4.85, 1.95, "is cut", "right", WRONG)
        words(c, x + 4.85, 1.53, f"{cut} in 1 s", "right")
        words(c, x + 1.55, 2.9 + APART + 0.6, "new strand", colour="mutedtext")
        words(c, x + 1.55, 2.35, "template", colour="mutedtext")
        words(c, x + 3.3, 0.45, f"{100 * a:.0f} of 100 stay" if k else f"{100 * a:.0f} of 100 stay at once", colour=tint("#111827", 0.2))
