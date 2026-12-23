"""S13, Chapter 1, fig:ray-seven. The seven values of the second method of thomson1897, in micrograms for one coulomb."""

from _s13_01 import ELECTRON, MEAN, PLATES, WIDE, figure
from chb.figlib import physics as ph


@figure("s13-01-seven-measurements", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="A graph with seven points, one for each measurement, five with an aluminium cathode and two with a platinum cathode. The "
            "values in micrograms for one coulomb are 0.013, 0.011, 0.012, 0.015, 0.015, 0.013 and 0.011. A dashed line marks the mean, "
            "0.0129.")
def seven(c):
    ph.plot_frame(c, 0.2, 7.6, 0, 0.020, x=r"\text{measurement}", y=r"\text{mass for one coulomb, µg}", xticks=[1, 2, 3, 4, 5, 6, 7],
                  yticks=[0, 0.005, 0.010, 0.015, 0.020])
    c.segment((0.2, MEAN), (7.6, MEAN), color="muted", width=0.9, dash="dashed")
    c.text((7.6, MEAN), "mean 0.0129", pos="right", gap=3, color="mutedtext")
    for k, (gas, metal, x) in enumerate(PLATES, 1):
        c.point((k, x / 100), color=ELECTRON, r=2.6, hollow=metal == "platinum")
        c.text((k, x / 100), {"Air": "air", "Hydrogen": "hydrogen", "Carbonic acid": "CO₂"}[gas], pos="right" if k == 3 else "below" if x < 1.25 else "above", gap=5)
    c.text((3, 0.0182), "cathode of aluminium", pos="center")
    c.text((6.5, 0.0182), "of platinum", pos="center")
    c.segment((5.5, 0), (5.5, 0.020), color="light", width=0.8)
