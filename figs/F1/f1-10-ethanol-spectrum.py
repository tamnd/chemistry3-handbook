"""F1, Chapter 10, fig:wav-ethanol-spectrum. The computed spectrum of ethanol with the scales in ppm and in hertz."""

import numpy as np

from _f1_10 import CARRIER, CH2, CH3, FIRST, LINES, MHZ, SECOND, line

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HIGH, LOW = 5.0, 0.0


def hertz(ppm):
    return ppm * MHZ - CARRIER


assert round(hertz(4.7)) == 0 and round((CH2 - CH3) / MHZ, 2) == 2.47


@figure("f1-10-ethanol-spectrum", size=(FULL, 2.7), kind="spectrum",
        alt="A spectrum with ppm growing to the left, from 5 to 0. A group of thin lines stands at 3.65 ppm and a higher group at 1.18 ppm. The rest is "
            "empty. A second axis gives the frequencies from 0 to minus 1800 Hz.")
def ethanol_spectrum(c):
    f = ph.Frame(c, (0, HIGH - LOW), (0, 0.82), box=(0, 0, 13.6, 3.9))
    nu = np.sort(np.concatenate([np.linspace(hertz(LOW), hertz(HIGH), 800)] + [q + np.linspace(-3, 3, 61) for q, _ in LINES]))
    ppm = (nu + CARRIER) / MHZ
    c.curve(f.pts(HIGH - ppm, line(nu).real), color=FIRST, width=0.9)
    c.path([(0, 0), (13.7, 0)], width=0.8)
    for p in range(6):
        c.tick(f(HIGH - p, 0), (0, 1))
        c.text(f(HIGH - p, 0), str(p), pos="below", gap=4, tick=True)
    c.text((13.9, -0.35), "ppm", pos="right", gap=2)
    c.path([(0, -1.35), (13.7, -1.35)], width=0.8, color=SECOND)
    for v in (0, -500, -1000, -1500):
        x = f(HIGH - (v + CARRIER) / MHZ, 0)[0]
        c.tick((x, -1.35), (0, 1), color=SECOND)
        c.text((x, -1.35), f"{v:,}".replace("-", "−"), pos="below", gap=4, color=SECOND, tick=True)
    c.text((13.9, -1.7), "Hz", pos="right", gap=2, color=SECOND)
    for centre, words, side in ((CH2, "two hydrogens\nat 3.645 ppm", 0.42), (CH3, "three hydrogens\nat 1.175 ppm", 0.7)):
        x = f(HIGH - (centre + CARRIER) / MHZ, 0)[0]
        one, two = words.split("\n")
        c.text((x - 0.3, 3.9 * side / 0.82 + 0.25), one, pos="left", gap=0)
        c.text((x - 0.3, 3.9 * side / 0.82 - 0.3), two, pos="left", gap=0)
    c.view(-0.4, 15.0, -2.1, 4.1)
