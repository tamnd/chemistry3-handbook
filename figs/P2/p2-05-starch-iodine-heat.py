"""P2, Chapter 5, fig:far-starch-iodine-heat. ln K of six simulated readings, for three guesses of the full blue."""

from _p2_05 import BACKWARD
from _p2_05_home import R_J, TOPS

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl


@figure("p2-05-starch-iodine-heat", size=(WIDE, 3.0), aspect="auto", kind="graph",
        alt="ln K, up to a constant, against 1000 divided by the temperature in kelvin from 3.15 to 3.6. The same six readings are "
            "drawn three times with their lines. For a full absorbance of 0.50 the line is steep and the points bend around it. For "
            "0.55 and 0.70 the points lie on lines that are less steep.")
def heat(c):
    pl.plot_frame(c, 3.15, 3.6, -1.5, 3.5, x="1000/T", y="\\ln K", xunit="K^{-1}", xticks=(3.2, 3.3, 3.4, 3.5, 3.6), yticks=(-1, 0, 1, 2, 3))
    for (top, (points, b, a)), colour in zip(TOPS.items(), ("ink", "accent", BACKWARD), strict=True):
        c.segment((3.17, a + 3.17 * b), (3.6, a + 3.6 * b), color=colour, width=0.9)
        for p in points:
            c.point(p, r=2.4, color=colour)
        c.text((3.6, a + 3.6 * b), f"$A_\\mathrm{{m}} = {top:.2f}$", pos="right", gap=4, color=colour)
    assert f"{TOPS[0.55][1] * R_J:.0f}" == "57"
