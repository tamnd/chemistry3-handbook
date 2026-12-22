"""P1, Chapter 8, fig:pul-steps-against-error. The four steps of the toothpicks and the error of a difference."""

import math

from _p1_08 import FIRST, LEFT, PUSH
from _p1_08_relief import DIPS, GOT, MM

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

ERROR = math.sqrt(0.4 ** 2 + 0.4 ** 2)
STEPS = [MM * (FIRST[a] - FIRST[b]) for a, b in DIPS]
READ = [GOT[a] - GOT[b] for a, b in DIPS]
assert f"{ERROR:.1f}" == "0.6" and READ == [2, 2.5, 3.5, 0] and all(s > 3 * ERROR for s in STEPS[:3]) and STEPS[3] < ERROR


@figure("p1-08-steps-against-error", size=(WIDE, 2.7), kind="graph",
        alt="Four steps down in millimetres, each with a bar of 0.6 up and down. Beryllium to boron 2.0, nitrogen to oxygen 1.8 "
            "and magnesium to aluminium 3.3 stand well above zero. Phosphorus to sulfur is 0.3, and its bar crosses the zero "
            "line. Brown crosses show the simulated readings 2, 2.5, 3.5 and 0.")
def against_error(c):
    f = ph.Frame(c, (0.4, 4.6), (-0.8, 4.4), box=(0, 0, 8.6, 4.4))
    f.axes("", r"\text{step}", "", "mm", xticks=[1, 2, 3, 4], yticks=range(0, 5), grid=False,
           xticklabels=[rf"\mathrm{{{a}}}\to\mathrm{{{b}}}" for a, b in DIPS])
    c.path([f(0.4, 0), f(4.6, 0)], color="ink", width=0.9, dash="dashed")
    for x, (s, r) in enumerate(zip(STEPS, READ, strict=True), 1):
        c.segment(f(x, s - ERROR), f(x, s + ERROR), color=LEFT, width=1.4)
        for y in (s - ERROR, s + ERROR):
            c.segment(f(x - 0.07, y), f(x + 0.07, y), color=LEFT, width=1.4)
        c.point(f(x, s), color=LEFT, r=3)
        c.text(f(x + 0.16, s), f"{s:.1f}", pos="right", color=LEFT, gap=3) if x < 4 else c.text(f(x + 0.08, 1.1), "0.3", pos="above", color=LEFT, gap=0)
        px, py = f(x - 0.18, r)
        for q in (-1, 1):
            c.segment((px - 0.1, py - 0.1 * q), (px + 0.1, py + 0.1 * q), color=PUSH, width=1.4)
    c.text(f(0.45, 0), "no step", pos="above right", size="footnotesize", gap=2)
