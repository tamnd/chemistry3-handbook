"""F2, Chapter 8, fig:dis-lab-coloured-water. Simulated: the temperature in the flask and at the arm while water leaves salt water."""

from pathlib import Path

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

DATA = Path(__file__).resolve().parents[2] / "data/F2/salt-water-still/extract/temperatures.csv"
ROWS = [tuple(float(x) for x in line.split(",")) for line in DATA.read_text(encoding="utf-8").splitlines()[2:]]


def boils(collected, salt=10.0, water=190.0):
    """0.513 K for each mole of particles in 1 kg of water, two particles for each unit of salt, and 0.95 for the pulls between them."""
    return 100 + 0.513 * 2 * 0.95 * salt / 58.44 / ((water - collected) / 1000)


FIRST = 190 - 10.0 / 0.39
assert all(abs(boils(m) - t) < 0.15 for m, t, _ in ROWS) and round(FIRST) == 164 and round(1000 / 60, 1) == 16.7


@figure("f2-08-lab-coloured-water", size=(WIDE, 2.5), kind="graph",
        alt="Temperature against the grams collected. The points of the vapour at the arm stay at 100 degrees. The points of the liquid start at 100.9, rise slowly and then faster to 103.3 degrees at 140 grams. "
            "A dashed line stands at 164 grams.")
def curves(c):
    f = ph.Frame(c, (0, 185), (99, 106), box=(0, 0, 9.0, 5.0))
    f.axes("", "", "", "", xticks=(0, 50, 100, 150), yticks=(100, 102, 104), xticklabels=("0", "50", "100", "150"), yticklabels=("100", "102", "104"))
    c.path([f(m, boils(m)) for m in range(0, 159, 2)], smooth=True, color="series2", width=1.0)
    c.segment(f(0, 100), f(158, 100), color="series1", width=1.0)
    for m, t, v in ROWS:
        c.circle(f(m, t), 0.12, fill="series2", color="series2")
        c.circle(f(m, v), 0.12, fill="series1", color="series1")
    c.segment(f(FIRST, 99), f(FIRST, 105.2), color="muted", width=1.0, dash="dashed")
    c.text(f(FIRST - 4, 99.4), "first grains of salt", pos="left", color="muted")
    c.text(f(60, 101.75), "in the liquid", pos="above", color="series2")
    c.text(f(60, 99.75), "at the arm", pos="below", color="series1")
    c.text(f(0, 106) + (0.15, 0.25), "temperature, °C", pos="right")
    c.text(f(185, 0 + 99) + (0, -0.75), "collected, g", pos="left")
