"""P7, Chapter 9, fig:way-profiles-of-a-minute. The profile after 1, 4, 16 and 64 s."""

import math

from _p7 import STRUT, page
from _p7_09 import MARK, D, names, profile

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

TIMES = (1, 4, 16, 64)
HALF = [1e6 * 0.4769362762 * math.sqrt(4 * D * t) for t in TIMES]
assert [round(h, 1) for h in HALF] == [25.2, 50.5, 100.9, 201.9] and all(abs(profile(1e-6 * h, t) - 0.5) < 1e-6 for h, t in zip(HALF, TIMES, strict=True))


@figure("p7-09-profiles-of-a-minute", size=(FULL, 3.1), kind="graph",
        alt="The concentration as a part of the full one against the distance from the metal, from 0 to 400 micrometres. Four curves start at zero at the metal and rise to one. The curve of 1 "
            "second reaches one half at 25 micrometres, that of 4 seconds at 50, that of 16 seconds at 101 and that of 64 seconds at 202.")
def profiles(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 400), (0, 1.1), box=(1.6, 1.25, 12.7, 6.8))
    f.axes("", "", "", "", xticks=(0, 100, 200, 300, 400), yticks=(0, 0.5, 1), over=0.12)
    names(c, f, "distance from the metal, µm", "part of the full concentration", down=0.85, up=0.2)
    c.segment(f(0, 1), f(400, 1), color="muted", width=0.8, dash="dashed")
    for t, h, at in zip(TIMES, HALF, (0.86, 0.79, 0.72, 0.68), strict=True):
        xs = [2 * k for k in range(201)]
        f.curve((xs, [profile(1e-6 * x, t) for x in xs]), color="accent", width=2.1)
        c.circle(f(h, 0.5), 0.09, color="ink", width=0.5, fill="ink", layer=MARK)
        x = next(v for v in range(400) if profile(1e-6 * v, t) >= at)
        c.text(f(x, at), STRUT + f"{t} s", pos=-35, gap=3)
    c.text(f(397, 0.14), STRUT + "dots: half of the full concentration", pos="left", gap=0, color="mutedtext")
