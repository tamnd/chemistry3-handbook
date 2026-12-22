"""P2, Chapter 13, fig:sea-is-it-the-air. The total carbon that ships found, and the one that the air of Mauna Loa asks for.

The line: water of the mean temperature, salinity 35 and the mean alkalinity stands under the yearly mean of the air, less 24 ppm,
the mean distance between the air and the sea. This one number comes from the sea and sets the height; the slope comes from the air.
"""

from collections import defaultdict

from _p2_13 import ACID, HOT, MARK, YEARS, column, constants, line, table, under_air

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

N = len(HOT)
WARM = sum(column("temperature_c")) / N
ALK = sum(float(r["alkalinity"]) * 35 / float(r["salinity"]) for r in HOT) / N
AIR = {int(r["year"]): float(r["co2_ppm"]) for r in table("scripps-o2-mlo", "yearly.csv") if int(r["year"]) < 2024}
SEA, FOUND = defaultdict(list), defaultdict(list)
for r in HOT:
    y = int(float(r["year"]))
    if y in AIR:
        SEA[y].append(float(r["pco2_uatm"]))
        FOUND[y].append((float(r["year"]), float(r["total_carbon"]) * 35 / float(r["salinity"])))
GAP = sum(AIR[y] - sum(v) / len(v) for y, v in SEA.items()) / len(SEA)
K = constants(WARM, 35)
ASKED = [(y + 0.5, under_air(ALK * 1e-6, (v - GAP) * 1e-6, K)[1] * 1e6) for y, v in AIR.items()]
MEANS = [tuple(sum(p[i] for p in v) / len(v) for i in (0, 1)) for v in FOUND.values()]
SLOPE_A = line(*zip(*ASKED))
SLOPE_M = line(*zip(*MEANS))
assert round(GAP) == 24 and round(WARM, 1) == 25.0 and round(ALK) == 2304 and len(MEANS) == 33
assert round(SLOPE_A[0], 2) == 1.23 and (round(SLOPE_M[0], 2), round(SLOPE_M[2], 2)) == (1.10, 0.07)


@figure("p2-13-is-it-the-air", size=(FULL, 2.9), kind="graph", aspect="auto",
        alt="Total carbon at salinity 35 against the years 1991 to 2023. Dots, the yearly means of the ships, rise from about 1968 to 2001 and "
            "scatter by about 5. A line computed from the air of Mauna Loa rises from 1966 to 2004 through the dots.")
def is_it_the_air(c):
    f = pl.Frame(c, (1988, 2026), (1950, 2015), box=(1.4, 0.3, 13.2, 5.2))
    f.axes("\\text{year}", "\\text{total carbon at salinity 35}", yunit="µmol/kg", xticks=(1990, 2000, 2010, 2020),
           yticks=(1960, 1980, 2000))
    c.path([f(*p) for p in ASKED], color=ACID, width=1.8)
    c.points([f(*p) for p in MEANS], color=MARK, r=2.8)
    c.text(f(1999, 1996), "computed from the air", pos="center", color=ACID)
    c.text(f(2015, 1970), "found by the ships", pos="center", color=MARK)
