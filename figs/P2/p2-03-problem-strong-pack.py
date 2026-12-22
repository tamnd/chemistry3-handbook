"""P2, Chapter 3, fig:hea-problem-strong-pack. The heat of dissolving ammonium nitrate in little water, from Technical Note 270-3,
page 68. The values are the enthalpies of formation of the solution in kcal/mol, less that of the salt."""

from _p2_03 import HEAT_IN, hf

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

KCAL = 4.184             # kJ, the calorie of the table
WET = {3: -83.485, 3.5: -83.320, 4: -83.218, 4.5: -83.130, 5: -83.050, 6: -82.905, 7: -82.775, 8: -82.660, 10: -82.470,
       12: -82.336, 15: -82.080, 20: -82.000, 25: -81.866, 30: -81.765, 40: -81.626, 50: -81.538, 75: -81.412, 100: -81.340}
HEAT = {n: KCAL * h - hf("NH4NO3(cr)") for n, h in WET.items()}
LIMIT = hf("NH4+(aq)") + hf("NO3-(aq)") - hf("NH4NO3(cr)")
assert [round(HEAT[n], 1) for n in (5, 10, 20, 40, 100)] == [18.1, 20.5, 22.5, 24.0, 25.2] and round(LIMIT, 2) == 25.69


@figure("p2-03-problem-strong-pack", size=(WIDE, 2.6), aspect="auto", kind="graph",
        alt="The heat of dissolving ammonium nitrate against the number of water molecules for each unit of salt, from 5 to 50. It "
            "rises from 18 to 24 kilojoules per mole, first fast and then slowly. A dashed line at 25.7 shows the value for "
            "much water. The points lie on a smooth curve, apart from one.")
def strong_pack(c):
    ph.plot_frame(c, 0, 52, 17, 27, x="", y="", xunit=None, yunit=None, xticks=range(0, 51, 10), yticks=range(18, 27, 2))
    c.text((0, 28), r"heat of dissolving (kJ/mol)", pos="right", gap=0)
    c.text((26, 15.4), "water molecules for each unit of salt", pos="center")
    c.segment((0, LIMIT), (52, LIMIT), color="muted", width=0.9, dash="dashed")
    c.text((6, LIMIT), "much water: 25.69", pos="above right", gap=2)
    for n, h in HEAT.items():
        if 5 <= n <= 50:
            c.point((n, h), color=HEAT_IN, r=2.0)
