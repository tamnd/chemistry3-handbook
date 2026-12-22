"""P2, Chapter 13, fig:sea-ion-bars. The ions of one kilogram of sea water by amount, on a logarithmic axis."""

import math

from _p2_13 import BICARB, BORATE, CARB, GAS, PLUS, table, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

MMOL = 35.16504 / 31.4038218 * 1000 * 1e-7             # mmol in 1 kg of sea water for each unit of the table
ROWS = sorted(((r["solute"], int(r["x_1e-7"]) * MMOL) for r in table("sea-water-reference", "composition.csv")),
              key=lambda r: -r[1])
FILL = {"HCO3-": BICARB, "CO3^2-": CARB, "B(OH)4-": BORATE, "B(OH)3": BORATE, "CO2": GAS}
AMOUNT = dict(ROWS)
assert [round(AMOUNT[n], 2) for n in ("Na+", "HCO3-", "CO3^2-", "CO2")] == [468.97, 1.72, 0.24, 0.01]


@figure("p2-13-ion-bars", size=(FULL, 2.7), kind="graph", aspect="auto",
        alt="Fifteen bars on a logarithmic axis, from chloride with 546 millimoles in a kilogram down to hydroxide and carbon "
            "dioxide with about a hundredth of a millimole. Chloride, sodium, magnesium, sulfate, calcium and potassium are "
            "over 10. Hydrogencarbonate has 1.7, boric acid 0.31, carbonate 0.24, borate 0.10; these are coloured.")
def ion_bars(c):
    low, k, wide = -2.6, 0.75, 0.62
    for v in (0.01, 0.1, 1, 10, 100):
        y = k * (math.log10(v) - low)
        c.segment((-0.1, y), (0.94 * len(ROWS), y), color="light", width=0.5)
        c.label((-0.2, y), f"{v:g}", pos="left", gap=0, tick=True)
    for j, (n, v) in enumerate(ROWS):
        x, y = 0.94 * j + 0.1, k * (math.log10(v) - low)
        c.path([(x, 0), (x + wide, 0), (x + wide, y), (x, y)], closed=True, color="ink", width=0.4,
               fill=tint(FILL[n], 0.3) if n in FILL else tint(PLUS, 0.7))
        c.text((x + wide / 2, y), f"{v:.0f}" if v >= 5 else f"{v:.1f}" if v >= 1 else f"{v:.2f}", pos="above", gap=2, tick=True)
        c.label((x + wide / 2, -0.28 - 0.38 * (j % 2)), ch.tex(n), pos="center")
    c.segment((-0.1, 0), (0.94 * len(ROWS), 0), width=0.8)
    c.text((0.94 * len(ROWS), 3.7), "mmol in 1 kg of sea water", pos="left", gap=0, halo=True)
