"""F1, Chapter 10, fig:wav-prob-phase. The real part of one line with three different phases."""

import cmath
import math

from _f1_10 import SUM

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def real(x, phi):
    return (cmath.exp(1j * phi) / (1 + 1j * x)).real


assert abs(real(0, math.pi) + 1) < 1e-12 and abs(real(1, math.pi / 2) - 0.5) < 1e-12 and abs(real(-1, -math.pi / 2) - 0.5) < 1e-12


@figure("f1-10-prob-phase", size=(FULL, 2.1), kind="graph",
        alt="Three curves around a centre. A is a peak that points down. B is negative on the left of the centre and positive on the right. C is positive on the "
            "left and negative on the right.")
def prob_phase(c):
    for k, (name, phi) in enumerate((("A", math.pi), ("B", math.pi / 2), ("C", -math.pi / 2))):
        f = ph.Frame(c, (-8, 8), (-1.1, 1.1), box=(4.9 * k, 0, 4.9 * k + 4.0, 3.6))
        c.path([f(-8, 0), f(8.6, 0)], width=0.7, arrow="->")
        c.segment(f(0, -1.1), f(0, 1.1), color="muted", width=0.6, dash="dashed")
        c.curve(f.fn(lambda x, phi=phi: real(x, phi), n=400), color=SUM, width=1.6)
        c.text((4.9 * k + 0.1, 3.5), name, pos="right", gap=0)
        c.label(f(8.4, 0), r"\nu", pos="below", gap=3)
    c.view(-0.3, 14.6, -0.2, 3.9)
