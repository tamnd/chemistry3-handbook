"""F3, Chapter 5, fig:bud-lab-temperature. The density of water from 10 to 30 °C, and the total of the budget for ten fillings."""

from _f3_05 import JUG_TEN, READ, SPREAD, WATER

from chb.figlib import BACK, WIDE, figure, tint
from chb.figlib import physics as ph

T = range(10, 31)
assert f"{100 * (WATER[10] / WATER[30] - 1):.1f}" == "0.4"
assert [f"{WATER[t]:.4f}" for t in (10, 15, 20, 25, 30)] == ["0.9997", "0.9991", "0.9982", "0.9970", "0.9956"]


@figure("f3-05-lab-temperature", size=(WIDE, 2.1), aspect="auto", kind="graph",
        alt="Density of water against temperature from 10 to 30 degrees Celsius, on an axis from 0.96 to 1.04 grams in a millilitre. The curve falls only "
            "from 0.9997 to 0.9956. A band of 1.66 percent on each side is much wider than this fall. Data: nist-water-density.")
def lab_temperature(c):
    f = ph.Frame(c, (10, 31), (0.96, 1.04))
    f.axes("", "", xticks=(10, 15, 20, 25, 30), yticks=(0.96, 0.98, 1.0, 1.02, 1.04), yticklabels=["0.96", "0.98", "1.00", "1.02", "1.04"], over=(0, 0))
    c.text(f(20, 0.941), "temperature, in °C")
    c.text(f(10, 1.0455), "density, in g/mL", pos="right", gap=0)
    u = JUG_TEN / 100
    c.polygon([f(t, WATER[t] * (1 + u)) for t in T] + [f(t, WATER[t] * (1 - u)) for t in reversed(T)], color=None, fill=tint(SPREAD, 0.8),
              layer=BACK)
    c.path([f(t, WATER[t]) for t in T], color=READ, width=1.8)
    c.text(f(20, 1.022), "what our budget leaves open", color=SPREAD)
    c.text(f(20, 1.004), "water, from the table", color=READ)
