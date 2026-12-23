"""P3, Chapter 1, fig:zer-gas-line-to-zero. The ratio of the two pressures against the density for three gases, from data/P3/gas-thermometer."""

from _p3 import STRUT
from _p3_01 import ratios

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GASES = ratios()
FITS = {g: ph.linear_fit(*zip(*pts, strict=True)) for g, pts in GASES.items()}
assert all(abs(f.intercept - 1.36595) < 0.00002 for f in FITS.values())
LO, HI = 1.3650, 1.3710
STYLE = {"carbon dioxide": ("series2", "dashed", "left", (0.0335, 1.3700)), "nitrogen": ("series1", "solid", "right", (0.0415, 1.36715)), "helium": ("series3", "dotted", "right", (0.0415, 1.3657))}


@figure("p3-01-gas-line-to-zero", size=(FULL, 3.1), kind="graph", aspect="auto",
        alt="The ratio of the pressures against the density, 0 to 0.04 moles per litre, for boiling water and the triple point. The points of helium lie on a flat line, those of nitrogen climb a "
            "little to 1.3669, those of carbon dioxide climb to 1.3703. The three lines meet at density zero at 1.36595. A scale on the right gives the temperature that each ratio stands for, "
            "from 373 to 374.5 kelvin.")
def to_zero(c):
    ph.plot_frame(c, 0, 0.05, LO, HI, x=r"\rho", xunit="mol/L", y="p/p_3", xticks=(0, 0.01, 0.02, 0.03, 0.04), yticks=(1.365, 1.366, 1.367, 1.368, 1.369, 1.370, 1.371),
                  yticklabels=("1.365", "1.366", "1.367", "1.368", "1.369", "1.370", "1.371"))
    for gas, (colour, dash, side, at) in STYLE.items():
        f = FITS[gas]
        c.path([(0, float(f(0))), (0.04, float(f(0.04)))], color=colour, width=1.2, dash=dash)
        c.points(GASES[gas], color=colour, r=2.2)
        c.text(at, STRUT + gas, pos=side, color=colour, gap=1)
    c.point((0, 1.36595), color="ink", hollow=True, r=3.4)
    c.arrow((0.0065, 1.3678), (0.0006, 1.36612), color="muted", width=0.7)
    c.text((0.0025, 1.3681), STRUT + "one end: 1.36595", pos="right", gap=0)
    x = 0.05
    c.segment((x, LO), (x, HI), color="ink", width=0.5)
    for kelvin in (373.0, 373.5, 374.0, 374.5):
        y = kelvin / 273.16
        if LO <= y <= HI:
            c.tick((x, y), (1, 0))
            c.text((x, y), f"{kelvin:.1f} K", pos="right", size="footnotesize", gap=3)
