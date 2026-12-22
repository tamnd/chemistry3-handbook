"""F2, Chapter 8, fig:dis-never-closed. The same end of a still with a way out for the air, and without one."""

from _f2_08 import GOOD, PUSH, STEEL, WATER, note, still

from chb.figlib import FULL, figure


@figure("f2-08-never-closed", size=(FULL, 2.4), panels=2, kind="apparatus",
        alt="Two stills. In the first the end of the condenser hangs free in the neck of the receiver, and an arrow shows the air that goes out there. In the second a stopper closes the gap, "
            "and arrows press from inside on the glass everywhere.")
def closed(a, b):
    for c, words in ((a, "one end is open"), (b, "no end is open")):
        c.view(-7.4, 25.0, -5.4, 23.0)
        c.caption = words
        s = still(c, stands=False, collected=8, heat=False, drop=c is a, pale=WATER)
        x, y = s.end
        if c is a:
            c.arrow((x + 0.95, y - 0.6), (x + 1.4, y + 3.6), color=GOOD, width=1.3)
            c.text((x + 1.2, y + 4.8), "air out", gap=0, color=GOOD)
        else:
            c.path([(x - 1.2, y + 0.9), (x - 0.5, y + 0.9), (x - 0.5, y + 2.6), (x - 1.4, y + 2.6)], closed=True, fill=STEEL, width=0.6)
            c.path([(x + 1.2, y + 0.9), (x + 0.5, y + 0.9), (x + 0.5, y + 2.6), (x + 1.4, y + 2.6)], closed=True, fill=STEEL, width=0.6)
            note(c, (x - 0.6, y + 6.6), "tight", (x + 0.9, y + 2.7), pos="above", color=PUSH)
            for p, q in (((-1.6, 5.4), (-3.4, 6.6)), ((1.6, 5.4), (3.4, 6.6)), ((x, y - 3.8), (x + 2.2, y - 3.8)), ((x, y - 3.8), (x - 2.2, y - 3.8)), ((0, 12.6), (0, 9.4))):
                c.arrow(p, q, color=PUSH, width=1.3)
