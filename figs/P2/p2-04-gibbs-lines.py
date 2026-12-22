"""P2, Chapter 4, fig:why-gibbs-lines. Ice that melts: the enthalpy change, T times the entropy change, and the gap.

The still picture of interactive/gibbs-lines.
"""

from _p2_04 import DH_FUS, S_MELT, SURR, ZERO_C

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

H = DH_FUS / 1000


@figure("p2-04-gibbs-lines", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="Two lines against the temperature from 240 to 320 kelvin for one mole of ice that melts. The enthalpy change is "
            "level at 6.01 kilojoules. T times the entropy change rises from 5.3 to 7.0 and crosses it at 273 kelvin. The gap at "
            "minus 10 degrees is plus 0.22 kilojoules, and at 25 degrees it is minus 0.55.")
def gibbs_lines(c):
    pl.plot_frame(c, 240, 320, 5.0, 7.2, x="T", y="\\text{energy}", xunit="K", yunit="kJ/mol",
                  xticks=(240, 263, 273, 298, 320), yticks=(5, 6, 7))
    c.segment((240, H), (318, H), color=SURR, width=1.4)
    c.segment((240, 0.24 * S_MELT), (318, 0.318 * S_MELT), color="accent", width=1.4)
    for deg, word in ((-10, "ΔG = +0.22"), (25, "ΔG = −0.55")):
        t = ZERO_C + deg
        y = t * S_MELT / 1000
        assert f"{H - y:+.2f}".replace("-", "−") == word[5:]
        c.segment((t, H), (t, y), color="ink", width=2.2)
        c.segment((t, 5.0), (t, min(H, y)), color="muted", width=0.5, dash="dashed")
    c.text((264.5, 5.6), "ΔG = +0.22", pos="right")
    c.text((299.5, 6.27), "ΔG = −0.55", pos="right")
    c.text((247.5, 6.13), "ΔH = 6.01", pos="center", color=SURR)
    c.text((306, 6.93), "T ΔS", pos="left", color="accent")
    c.point((ZERO_C, H), r=2.6)
    c.text((251, 6.75), "ice stays", pos="center", color="muted")
    c.text((280.5, 6.75), "ice melts", pos="center", color="muted")
