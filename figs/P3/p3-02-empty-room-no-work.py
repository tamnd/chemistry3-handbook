"""P3, Chapter 2, fig:acc-empty-room. A gas goes into an empty bulb: no push, no work."""

from _p3 import STRUT, page, tint
from _p3_02 import COOL, GREY, molecules

from chb.figlib import FULL, figure

W, H = FULL, 1.95


@figure("p3-02-empty-room-no-work", size=(W, H), kind="drawing",
        alt="Two glass bulbs that are joined by a tube with a tap, before and after. Before: the tap is shut, the left bulb has gas, the right one is empty. After: the tap is open, and the gas is in both bulbs. Outside nothing has "
            "moved. For an ideal gas q, w and delta U are zero.")
def empty(c):
    page(c, W, H)
    for x, opened in ((0.4, False), (7.2, True)):
        y = 2.65
        for k in (0, 1):
            m = x + 1.15 + 3.55 * k
            c.circle((m, y), 1.1, color="ink", width=1.4, fill="white" if (k and not opened) else tint(COOL, 0.88 if opened else 0.78))
        c.polygon([(x + 2.2, y - 0.14), (x + 3.65, y - 0.14), (x + 3.65, y + 0.14), (x + 2.2, y + 0.14)], fill="white", color=None)
        for s in (-1, 1):
            c.segment((x + 2.23, y + 0.14 * s), (x + 3.62, y + 0.14 * s), color="ink", width=1.2)
        c.circle((x + 2.92, y), 0.27, color="ink", width=1.2, fill=tint(GREY, 0.6))
        c.segment((x + 2.92 - (0.27 if opened else 0), y - (0 if opened else 0.27)), (x + 2.92 + (0.27 if opened else 0), y + (0 if opened else 0.27)), color="ink", width=2.2)
        for k, n in ((0, 7 if opened else 14), (1, 7 if opened else 0)):
            if n:
                m = x + 1.15 + 3.55 * k
                molecules(c, (m - 0.78, y - 0.78, m + 0.78, y + 0.78), n, seed=8 + k, colour=COOL)
        c.text((x + 2.92, 4.5), STRUT + ("the tap is open" if opened else "the tap is shut"))
        if not opened:
            c.text((x + 4.7, y), STRUT + "empty", color="mutedtext")
    c.arrow((6.35, 2.65), (7.05, 2.65), color="ink", width=1.2)
    c.text((6.73, 0.7), r"$w = 0$, \quad $q = 0$, \quad $\Delta U = 0$")
