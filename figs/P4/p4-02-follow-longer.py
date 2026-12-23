"""P4, Chapter 2, fig:fad-follow-longer. The still picture of interactive/follow-longer: the run ends after one half-life."""

import math

from _p4_02 import FADE, FORWARD, FULL, USED, fade_fit, frame, page, rings

from chb.figlib import figure

END = 1.0
(K1, R1), (K2, R2) = fade_fit(1, END), fade_fit(2, END)


@figure("p4-02-follow-longer", size=(FULL, 2.4), kind="graph",
        alt="Six points from 1 down to one half after one half-life, and two curves through them. Up to there both curves pass all points within the scatter. "
            "After the end of the run the curves part. On the right a scale for the end of the run stands at 1, and two bars show what each curve leaves over.")
def longer(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 4), (0, 1), (1.0, 0.9, 8.0, 5.4))
    f.axes("t/t_{1/2}", "\\text{left}", xticks=range(5), yticks=(0, 0.25, 0.5, 0.75, 1), yticklabels=["0", "0.25", "0.5", "0.75", "1"], over=0.2)
    c.segment(f(END, 0), f(END, 1), color="muted", width=1.0)
    for col, law in ((USED, lambda t: math.exp(-K1 * t)), (FORWARD, lambda t: 1 / (1 + K2 * t))):
        f.curve(law, 0, END, color=col, width=1.6)
        f.curve(law, END, 4, color=col, width=0.8, dash="dashed")
    n = round(END / 0.2)
    rings(c, f, [0] + [0.2 * (i + 1) for i in range(n)], [1, *FADE[:n]], color="ink")
    c.text(f(2.0, math.exp(-K1 * 2.0)), "order 1", pos="below left", gap=3, color=USED)
    c.text(f(3.1, 1 / (1 + K2 * 3.1)), "order 2", pos="above right", gap=3, color=FORWARD)
    x0 = 9.9
    c.text((x0 + 1.5, 5.1), "the run ends here", pos="center")
    c.segment((x0, 4.5), (x0 + 3.0, 4.5), color="muted", width=1.6)
    c.circle((x0 + 3.0 * (END - 0.4) / 3.6, 4.5), 0.16, n=36, color="ink", width=1.0, fill="ink")
    c.text((x0 + 1.5, 3.5), "left over", pos="center", color="muted")
    for y, col, r in ((2.8, USED, R1), (2.1, FORWARD, R2)):
        c.path([(x0, y - 0.17), (x0 + 0.55 * r, y - 0.17), (x0 + 0.55 * r, y + 0.17), (x0, y + 0.17)], closed=True, color=col, width=0.8, fill=col)
        c.text((x0 + 0.55 * r, y), f"{r:.1f} percent", pos="right", gap=4, color=col)
