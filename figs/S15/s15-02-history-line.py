"""S15, Chapter 2, fig:doz-history-line. Nine measured values from 1910 to 2015, on two scales."""

from _s15 import MARK, STRUT, TWO, page
from _s15_02_history import BALLS, EARLY, LATE, NOW

from chb.figlib import FULL, figure

LEFT, RIGHT = (5.9, 7.2), (6.022140, 6.022143)
ZOOM = ((LEFT[1] - LEFT[0]) / 4.6) / ((RIGHT[1] - RIGHT[0]) / 5.6)
assert 5.2e5 < ZOOM < 5.4e5


@figure("s15-02-history-line", size=(FULL, 3.2), kind="graph",
        alt="Two graphs side by side, with the year beside each value. Left, from 5.9 to 7.2: the value of 1910 lies at 7.05 and has no bar, the value of 1913 at 6.062 has a bar that just does not reach the dashed line "
            "of today at 6.022. Right, a piece that is stretched about 500,000 times: the bars of 1998, 2006, 2010 and 2014 lie to the right of the dashed line, those of 2002, 2011 and 2015 cross it.")
def history(c):
    page(c, FULL, 3.2)
    y0, y1 = 1.35, 7.35
    for x0, w, (a, b), rows, marks in ((1.0, 4.6, LEFT, EARLY, ("6.0", "6.4", "6.8", "7.2")), (7.4, 5.6, RIGHT, LATE, ("6.022140", "6.022142"))):
        def at(v, x0=x0, w=w, a=a, b=b):
            return x0 + w * (v - a) / (b - a)
        c.rounded_rect(x0, y0, x0 + w, y1, 0.02, color="muted", width=0.7, fill="white")
        c.segment((at(NOW), y0), (at(NOW), y1), width=1.0, dash="dashed")
        for m in marks:
            c.segment((at(float(m)), y0), (at(float(m)), y0 - 0.1), width=0.7)
            c.text((at(float(m)), y0 - 0.35), m, pos="center", size="small")
        for k, (year, (v, u)) in enumerate(rows.items()):
            y = y1 - 0.5 - 0.83 * k
            colour = MARK if year in BALLS else TWO
            c.text((x0 - 0.12, y), STRUT + str(year), pos="left", gap=0, color=colour)
            if u:
                c.segment((at(v - u), y), (at(v + u), y), color=colour, width=2.0)
                for s in (-u, u):
                    c.segment((at(v + s), y - 0.1), (at(v + s), y + 0.1), color=colour, width=1.0)
            c.circle((at(v), y), 0.1, color=colour, fill=colour, width=0.4)
        if rows is EARLY:
            c.text((at(NOW) + 0.2, 2.3), STRUT + "today", pos="right", gap=0)
            c.arrow((at(NOW) + 0.95, 2.0), (at(NOW) + 0.05, 1.65), width=0.7)
    c.text((3.3, 7.75), STRUT + "the whole line", pos="center")
    c.text((10.2, 7.75), STRUT + "a small piece, 500,000 times finer", pos="center")
    c.label((6.7, 0.35), r"\text{number of things in a mole, in units of}\ 10^{23}", pos="center")
