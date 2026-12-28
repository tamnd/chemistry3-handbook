"""P5, Chapter 14, fig:unk-case-d. The two bands of bottle D."""

import importlib.util
from pathlib import Path

from _p5_14 import BLUE, BROWN, FULL, RED, figure, mark, page, say, says, strip

H = 3.3
R = (3028.84, 3038.58, 3048.25, 3057.79, 3067.30, 3076.74, 3086.02, 3095.22, 3104.36)                      # plyler1960, Table 10
P = (2999.10, 2988.27, 2979.00, 2968.67, 2958.20, 2947.92, 2937.34)                                         # from P(2)


@figure("p5-14-case-d", size=(FULL, H), kind="graph",
        alt="Above, the strip of bottle D from 1210 to 1406 with a deep place at 1306 and groups of teeth on both sides. Below, sticks from 2937 to 3104 about ten apart, and a thick bar at 3016 to 3019.")
def draw(c):
    page(c, FULL, H)
    x = strip(c, "ch4", 5.0, 2.4, 1210, 1406, range(1220, 1401, 20), "D")
    mark(c, x(1306), 7.6, RED, r=-0.1)
    say(c, x(1306), 8.1, "1306", pos="center", color=RED)
    x = strip(c, "", 1.35, 2.0, 2930, 3110, range(2940, 3101, 20), "", trace=[])
    for p in R + P:
        c.segment((x(p), 1.35), (x(p), 2.75), color=BLUE if p > 3017 else BROWN, width=1.2)
    c.rounded_rect(x(3016), 1.35, x(3019), 2.95, 0.02, color=RED, width=0.6, fill=RED)
    say(c, x(3017.5), 3.2, "needle at 3017", pos="center", color=RED)
    say(c, x(3070), 3.05, "9 to 10 apart", pos="center", color=BLUE)
    say(c, x(2965), 3.05, "9 to 11 apart", pos="center", color=BROWN)
    say(c, 0.1, 0.35, "wavenumber, cm⁻¹", color="mutedtext")
    says(c, 13.3, 0.35, "measured, the heights below are only drawn")
