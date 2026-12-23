"""F2, Chapter 4, fig:wei-density-of-water. The density of water from 0 to 30 degrees, by the formula in Lembeck 1974."""

from _f2_04 import WATER
from _f2_04_judge import water

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


@figure("f2-04-density-of-water", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The density of water against the temperature. The curve is highest at 4 degrees, almost 1.000 grams per millilitre, and falls faster and faster. "
            "Dots mark 0.9991 at 15 degrees, 0.9982 at 20, 0.9978 at 22 and 0.9970 at 25 degrees.")
def density_of_water(c):
    f = ph.Frame(c, (0, 30), (0.995, 1.0005))
    f.axes(r"\text{temperature / °C}", r"\text{density / (g/mL)}", xticks=[0, 5, 10, 15, 20, 25, 30], yticks=[0.995, 0.996, 0.997, 0.998, 0.999, 1.0],
           yticklabels=["0.995", "0.996", "0.997", "0.998", "0.999", "1.000"], over=(0.8, 0.0002))
    f.curve(water, 0, 30, color=WATER, width=1.6)
    for t in (15, 20, 22, 25):
        f.point(t, water(t), color=WATER, r=2.8)
        c.text(f(t, water(t)), f"{water(t):.4f}", pos="above right", color=WATER, gap=2)
