"""F1, Chapter 10, fig:wav-hum-to-lines. The computed hum of ethanol and its Fourier transform."""

import numpy as np

from _f1_10 import CH2, CH3, FIRST, QUARTET, READINGS, SECOND, STEP, SUM, TRIPLET, hum, line, ribbon

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TOP = 0.82
assert max(line(f).real for f, _ in TRIPLET) < TOP and round(line(TRIPLET[1][0]).real, 2) == 0.75


@figure("f1-10-hum-to-lines", size=(FULL, 2.4), kind="graph",
        alt="Left: the fading hum as a band against the time. An arrow leads to the right. Right: sharp lines on a frequency axis with a gap. "
            "Near minus 1410 Hz stand three lines with the heights 1 to 2 to 1, near minus 422 Hz stand four lines with the heights "
            "1 to 3 to 3 to 1.")
def hum_to_lines(c):
    f = ph.Frame(c, (0, 3.408), (-5, 5), box=(0, 0, 5.2, 4.2))
    f.axes("t", "s", "s", "", xticks=(0, 1, 2, 3), yticks=(-5, 0, 5))
    t = np.arange(READINGS) * STEP
    c.curve(f.pts(*ribbon(t, hum(t).real, 400)), color=SUM, width=0.35)
    c.arrow((6.2, 2.1), (7.3, 2.1), width=1.4)
    for x0, centre, group, colour, words in ((7.9, CH3, TRIPLET, FIRST, "three hydrogens"), (11.5, CH2, QUARTET, SECOND, "two hydrogens")):
        g = ph.Frame(c, (centre - 20, centre + 20), (0, TOP), box=(x0, 0, x0 + 3.1, 4.2))
        nu = np.sort(np.concatenate([np.linspace(centre - 20, centre + 20, 300)] + [q + np.linspace(-1.5, 1.5, 61) for q, _ in group]))
        c.path([g(centre - 20, 0), g(centre + 20, 0)], color="ink", width=0.6, arrow="->" if x0 > 10 else "")
        c.curve(g.pts(nu, line(nu).real), color=colour, width=1.0)
        for tick in (-1420, -1400) if centre == CH3 else (-430, -410):
            c.tick(g(tick, 0), (0, 1))
            c.text(g(tick, 0), f"−{abs(tick):,}", pos="below", gap=3, tick=True)
        c.text(g(centre, 0.80), words, pos="above", gap=0, color=colour)
    for x in (11.17, 11.33):
        c.segment((x - 0.08, -0.16), (x + 0.08, 0.16), width=0.7)
    c.label((11.25, -0.75), r"\nu\ /\ \mathrm{Hz}", pos="below", gap=1)
    c.view(-0.8, 14.9, -1.35, 4.9)
