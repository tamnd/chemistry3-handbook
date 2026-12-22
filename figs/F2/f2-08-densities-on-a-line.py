"""F2, Chapter 8, fig:dis-densities-on-a-line. Eight solvents and water on one scale of density at 20 degrees (PubChem)."""

from _f2_08 import GOOD, WATER

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

APART = (("hexane", 0.659), ("diethyl ether", 0.713), ("toluene", 0.867), ("ethyl acetate", 0.900), ("dichloromethane", 1.326))
MIXED = (("acetone", 0.785), ("ethanol", 0.789), ("methanol", 0.791))
assert sum(d < 0.998 for _, d in APART) == 4


@figure("f2-08-densities-on-a-line", size=(FULL, 2.1), kind="graph",
        alt="A scale from 0.6 to 1.4 grams per millilitre. Over it stand the solvents that make a layer with water: hexane, diethyl ether, toluene and ethyl acetate to the left of water, which is at 1.0, and "
            "dichloromethane far to the right at 1.33. Under the scale stand acetone, ethanol and methanol near 0.79, which mix with water.")
def line(c):
    f = ph.Frame(c, (0.58, 1.42), (0, 1), box=(0, 0, 13.0, 1.0))
    c.arrow(f(0.58, 0), f(1.42, 0), color="ink")
    for k in range(6, 15):
        c.segment(f(k / 10, 0) + (0, -0.1), f(k / 10, 0) + (0, 0.1), color="ink", width=0.8)
        c.text(f(k / 10, 0) + (0, -0.12), f"{k / 10:.1f}", pos="below", size="footnotesize")
    c.text(f(1.42, 0) + (0, -0.75), "g/mL", pos="left")
    high = {"hexane": 1.0, "diethyl ether": 1.7, "toluene": 1.0, "ethyl acetate": 1.7, "dichloromethane": 1.0}
    for name, d in APART:
        c.segment(f(d, 0), f(d, 0) + (0, high[name]), color="muted", width=0.6)
        c.circle(f(d, 0), 0.13, fill="series2", color="series2")
        c.text(f(d, 0) + (0, high[name] - (0.12 if name == "toluene" else 0)), name, pos="left" if name == "toluene" else "above")
    c.segment(f(0.998, 0), f(0.998, 0) + (0, 2.6), color=WATER, width=1.6)
    c.text(f(0.998, 0) + (0, 2.6), "water", pos="above", color=WATER)
    c.segment(f(0.788, 0), f(0.788, 0) + (0, -1.0), color="muted", width=0.6)
    for _, d in MIXED:
        c.circle(f(d, 0), 0.11, fill="white", color=GOOD, width=1.2)
    c.text(f(0.788, 0) + (0, -1.0), "acetone, ethanol, methanol: they mix with water", pos="below", color=GOOD)
