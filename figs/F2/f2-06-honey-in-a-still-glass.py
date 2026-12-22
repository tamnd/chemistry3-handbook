"""F2, Chapter 6, fig:bat-honey-in-a-still-glass. The time a sugar molecule needs for a way in still water, t = x^2/(2D)."""

import math

from _f2_06 import COLD, HOT

from chb.figlib import FULL, figure

D = 5.2e-10               # m2/s, sugar in water at 25 °C, from the text
MM = [(0.05, "0.05 mm", "2.4 s"), (10, "1 cm", "a day and a bit")]


def seconds(mm):
    return (mm / 1000) ** 2 / (2 * D)


assert round(seconds(0.05), 1) == 2.4 and round(seconds(10) / 3600) == 27


@figure("f2-06-honey-in-a-still-glass", size=(FULL * 0.86, 2.7), kind="graph",
        alt="A graph with the way in millimetres from 0.01 to 100 on the lower side and the time on the left, both with equal steps for each factor of ten. The line is "
            "straight and steep: for ten times the way it goes up two steps of ten. At 0.05 mm it stands at 2.4 seconds, at 1 cm at a little more than a day.")
def honey(c):
    c.view(0, 14.6, 0, 8.4)

    def q(mm, s):
        return 3.0 + (math.log10(mm) + 2) / 4 * 11.0, 1.4 + (math.log10(s) + 2) / 11 * 6.3
    c.segment(q(0.01, 0.01), q(100, 0.01), width=1.0)
    c.segment(q(0.01, 0.01), q(0.01, 1e9), width=1.0)
    for mm, w in ((0.01, "0.01 mm"), (0.1, "0.1 mm"), (1, "1 mm"), (10, "1 cm"), (100, "10 cm")):
        x, y = q(mm, 0.01)
        c.segment((x, y), (x, y - 0.12), width=0.8)
        c.text((x, y - 0.42), w, gap=0, size="small")
    for s, w in ((1, "1 second"), (60, "1 minute"), (3600, "1 hour"), (86400, "1 day"), (86400 * 365.25, "1 year")):
        x, y = q(0.01, s)
        c.segment((x, y), (x - 0.12, y), width=0.8)
        c.segment((x, y), (q(100, 1)[0], y), width=0.4, color="muted", dash="dotted")
        c.text((x - 0.25, y), w, pos="left", gap=0, size="small")
    c.segment(q(0.01, seconds(0.01)), q(100, seconds(100)), width=1.8, color=COLD)
    c.text((8.5, 0.35), "the way", gap=0, size="small")
    for mm, a, b in MM:
        p = q(mm, seconds(mm))
        c.segment((p[0], q(1, 0.01)[1]), p, width=0.8, dash="dashed", color=HOT)
        c.circle(p, 0.13, fill=HOT, color=None)
        c.text((p[0] - 0.25, p[1] + 0.35) if mm > 1 else (p[0] + 0.25, p[1] - 0.35), f"{a}: {b}", pos="left" if mm > 1 else "right", gap=0, size="small", color=HOT)
