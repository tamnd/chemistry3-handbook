"""F1, Chapter 13, fig:num-log-axis-helps. The same halving on two scales: in mol/L and in pH."""

import math

from _f1_13 import FOURTH, H_ACETIC, MINUS, PH_ACETIC, ROOT, halve, over

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

IN_PH = [r[2] for r in halve(lambda p: over(10 ** -p) > 0, 1, 7, 14)]
IN_H = [-math.log10(r[2]) for r in halve(lambda h: over(h) < 0, 1e-7, 0.1, 14)]
assert f"{IN_H[4]:.2f}" == "2.51" or f"{IN_H[4]:.1f}" == "2.5"
assert [round(10 ** -p, 5) for p in IN_H[:6]] == [0.05, 0.025, 0.0125, 0.00625, 0.00313, 0.00156]


@figure("f1-13-log-axis-helps", size=(FULL, 2.6), kind="graph",
        alt="Guesses against their number, 1 to 12, as pH. Halving in mol per litre starts at 1.3 and climbs by 0.3 with each guess until "
            "it meets the answer at guess 6. Halving in pH starts at 4 and swings around the answer 2.88, closer each time.")
def log_axis_helps(c):
    f = ph.Frame(c, (0, 12), (1, 4.2), box=(0, 0, 13, 6))
    f.axes(r"\mathrm{guess}", r"\mathrm{pH}", "", "", xticks=range(1, 13), yticks=(1, 2, 3, 4), over=0.3)
    c.path([f(0, PH_ACETIC), f(12, PH_ACETIC)], color=ROOT, width=1.2, dash="dashed")
    for guesses, colour in ((IN_H, FOURTH), (IN_PH, MINUS)):
        pts = [f(i + 1, p) for i, p in enumerate(guesses[:12])]
        c.path(pts, color=colour, width=1.0)
        c.points(pts, color=colour, r=2.6)
    c.text(f(1.3, 4.05), "halving the pH", pos="right", gap=0, color=MINUS)
    c.text(f(2.3, 1.45), "halving the concentration", pos="right", gap=0, color=FOURTH)
    c.text(f(12.2, PH_ACETIC), f"answer {PH_ACETIC:.2f}", pos="right", gap=0, color=ROOT)
    assert abs(H_ACETIC - 0.00131) < 1e-5
    c.view(-0.8, 17.0, -1.0, 7.0)
