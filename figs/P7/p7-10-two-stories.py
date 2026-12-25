"""P7, Chapter 10, fig:duk-two-stories. The six measured distances and two reasons that both fit."""

import math

from _p7 import STRUT, page
from _p7_10 import DISC, RT_F, cobalt_peaks, measured, names, peaks, scan, unit, volts

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

D, RATE, OHM = 4.4e-10, 2.0e-4, 300                 # m^2/s, m/s and ohm
SPEEDS = (0.05, 0.1, 0.2, 0.32, 0.5, 0.8, 1.26, 1.6, 2.0, 2.2)


def distance(v, part, slow):
    """The distance of the peaks in mV at v volts in a second, with this part of 1 mmol/L, for a slow electron or for a resistance."""
    words = {"slow": RATE / math.sqrt(D * v / RT_F)} if slow else {"rho": OHM * part * unit(v, d=D) * DISC / 1000 / RT_F}
    a, b = peaks(scan(-10.0, 11.25, d=0.1, **words))
    return volts(a[0] - b[0])


LINES = {(part, slow): [(v, distance(v, part, slow)) for v in SPEEDS] for part in (1, 0.1) for slow in (True, False)}
assert max(abs(p[1] - q[1]) for p, q in zip(LINES[1, True], LINES[1, False], strict=True)) < 0.5 or SPEEDS[0] < 0.2
assert [round(y) for v, y in LINES[0.1, False] if 0.2 <= v <= 2] == [59, 59, 60, 60, 61, 61, 62]
DOTS = [(float(v), 1000 * (p[2] - p[0])) for v, p in cobalt_peaks().items()]


@figure("p7-10-two-stories", size=(FULL, 3.1), kind="graph",
        alt="Two graphs of the distance of the peaks in millivolts against the scan speed. Left: six measured dots from 71 to 96 and two computed lines, solid and dashed, that lie on each other and go through the dots. Right, for a "
            "tenth of the partner: the solid line, a slow electron, is the same as before; the dashed one, a resistance, is nearly flat near 60.")
def stories(c):
    page(c, FULL, 3.1)
    for x0, part, title in ((1.35, 1, "1 mmol/L"), (7.8, 0.1, "a tenth of it")):
        f = ph.Frame(c, (0, 2.3), (40, 110), box=(x0, 1.25, x0 + 4.8, 6.2))
        f.axes("", "", "", "", xticks=(0, 1, 2), yticks=(40, 60, 80, 100), over=0.12)
        names(c, f, "scan speed, V/s", "distance, mV", down=0.85, up=0.2)
        c.text((x0 + 3.4, 6.65), r"\strut\textbf{" + title + "}")
        f.curve(tuple(zip(*LINES[part, True], strict=True)), color="accent", width=2.8)
        f.curve(tuple(zip(*LINES[part, False], strict=True)), color="ink", width=1.4, dash="dashed")
        if part == 1:
            measured(c, [f(*p) for p in DOTS], r=0.1)
        else:
            c.text(f(0.75, 90), STRUT + "slow electron", pos="center", color="accent")
            c.text(f(1.2, 53), STRUT + "resistance", pos="center")
