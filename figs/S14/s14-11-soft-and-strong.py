"""S14, Chapter 11, fig:gia-soft-and-strong. The upper layer of graphite before and after a push to the right."""

from _s14_11 import FLAT, GAP, LONE, MARK, STRUT, View, page, paint, sheet

from chb.figlib import FULL, figure


@figure("s14-11-soft-and-strong", size=(FULL, 1.95), kind="crystal",
        alt="Two pictures of two layers of graphite. Left, the start: the upper layer lies over the lower one. Right, later: the upper layer has moved to the right by one ring and a half. "
            "Its rings are whole, and an arrow with two tips shows that the gap is as wide as before.")
def soft_and_strong(c):
    page(c, FULL, 1.95)
    for x, push, words in ((3.0, 0.0, "the start"), (8.75, 1.5 * FLAT * 3 ** 0.5, "later")):
        v = View(x, 2.7, 0.5, az=8, el=20)
        for z, d in ((-GAP / 2, 0.0), (GAP / 2, push)):
            pts, links = sheet(4, 2, z=z, shift=(d, 0))
            paint(c, v, pts, links, r=0.11, colour=MARK if z > 0 else "#30363D", line=MARK if z > 0 else "#4B5563", depth=(-6.5, 5.0))
        e = v((-5.6, 0, 0))[0]
        y = [v((-5.6, 0, z))[1] for z in (-GAP / 2, GAP / 2)]
        c.path([(e - 0.1, y[0] - 0.05), (e - 0.1, y[1] - 0.05)], color=LONE, width=1.2, arrow="<->")
        if push:
            a = v((push - 2.0, 0, GAP / 2 + 1.9))
            b = v((push + 2.0, 0, GAP / 2 + 1.9))
            c.arrow((a[0], a[1]), (b[0], a[1]), color=LONE, width=1.8)
        c.text((x + 0.25 * push, 0.4), STRUT + words)
