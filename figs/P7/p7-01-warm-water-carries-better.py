"""P7, Chapter 1, fig:mob-warm-water-carries-better. Potassium follows the thinness of the water, the proton does not."""

from _p7 import STRUT, measured, page
from _p7_01 import names, rows, water_viscosity

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DEGREES = (0, 18, 25, 50, 75, 100)
TABLE = {r["ion"]: [float(r[f"t{t}"]) for t in DEGREES] for r in rows("ions-1920", "table-424") if r["ion"] in ("K+", "H+")}
GAIN = {k: [v / row[2] for v in row] for k, row in TABLE.items()}


def thin(celsius):
    return water_viscosity(25) / water_viscosity(celsius)


assert round(thin(50), 2) == 1.63 and round(GAIN["K+"][3], 2) == 1.54 and round(GAIN["H+"][3], 2) == 1.33


@figure("p7-01-warm-water-carries-better", size=(FULL, 2.9), kind="graph",
        alt="The conductivity of an ion divided by its value at 25 degrees Celsius, against the temperature from 0 to 100. A line "
            "for one over the viscosity of water rises from 0.5 to 3.2. The points of the potassium ion stay a little below the "
            "line and reach 2.8. The points of the hydrogen ion rise far less and reach 1.8.")
def warm(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0, 100), (0, 3.3), box=(1.2, 1.15, 9.4, 6.3))
    f.axes("", "", "", "", xticks=(0, 25, 50, 75, 100), yticks=(0, 1, 2, 3), over=0.2)
    names(c, f, "temperature in °C", "how many times as good as at 25 °C", up=0.3)
    f.curve(thin, 0, 100, color="ink", width=1.1)
    c.text(f(100, thin(100)) + (0.35, 0.5), STRUT + "one over the", pos="right", gap=0)
    c.text(f(100, thin(100)) + (0.35, 0.05), STRUT + "viscosity", pos="right", gap=0)
    for name, col, dash, tex, dy in (("K+", "#B45309", "dashed", r"\mathrm{K^+}", 0), ("H+", "#1D4ED8", "dotted", r"\mathrm{H^+}", 0)):
        pts = [f(t, g) for t, g in zip(DEGREES, GAIN[name], strict=True)]
        c.path(pts, color=col, width=0.9, dash=dash)
        measured(c, pts, col, r=0.085)
        c.label((pts[-1][0] + 0.35, pts[-1][1] + dy), tex, pos="right", color=col, gap=0)
