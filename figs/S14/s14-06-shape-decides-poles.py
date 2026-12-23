"""S14, Chapter 6, fig:shp-shape-decides-poles. Six molecules with the arrows of their bonds, and the sum.

An arrow goes from the minus end to the plus end, as in Chapter 5. All bond arrows have one length: they show the direction
only. The thick arrow has the direction of the computed sum and the length of the measured moment (Nelson, Lide and Maryott 1967)."""

import csv

import numpy as np
from _s14 import page
from _s14_06 import ANGLE, bent, pyramid, shape

from chb.figlib import FULL, domains, figure

with open("data/P1/dipoles-1967/extract/dipoles.csv", encoding="utf-8") as f:
    MU = {r["formula"]: float(r["dipole_D"]) for r in csv.DictReader(f) if r["formula"] in ("H2O", "NH3", "CHCl3", "BF3", "CCl4", "CO2")}
assert MU["H2O"] == 1.85 and MU["NH3"] == 1.47 and MU["CHCl3"] == 1.01 and MU["BF3"] == MU["CCl4"] == MU["CO2"] == 0
LONG = 0.75                                                 # centimetres for one debye


@figure("s14-06-shape-decides-poles", size=(FULL, 3.35), kind="molecule-3d",
        alt="Six models with a thin arrow beside each bond. Upper row: carbon dioxide, boron trifluoride and carbon tetrachloride, where "
            "the arrows cancel, 0 D. Lower row: water with a thick arrow down, 1.85 D, ammonia with a thick arrow down, 1.47 D, and "
            "trichloromethane with a thick arrow up toward its H, 1.01 D.")
def poles(c):
    page(c, FULL, 3.35)
    k = {"scale": 0.92, "bond": 1.45, "gap": 0.42}
    tetra = domains.directions(4)[0]
    zero = [shape(c, 2, 0, turn=0, tilt=0, at=(2.3, 6.55), centre="C", ends="O", orders=[2, 2], arrows=[-1, -1], **k),
            shape(c, 3, 0, turn=0, tilt=0, at=(6.8, 6.3), centre="B", ends="F", arrows=[-1] * 3, **k),
            shape(c, 4, 0, places=tetra, turn=36, tilt=12, at=(11.3, 6.3), centre="C", ends="Cl", arrows=[-1] * 4, **k)]
    assert all(np.linalg.norm(z) < 1e-9 for z in zero)

    def one(x, y, key, foot, **more):
        way, arrows = np.asarray(more["places"]), more["arrows"]
        whole = np.linalg.norm(sum(s * d for s, d in zip(arrows, way, strict=False)))
        shape(c, 4, turn=more.pop("turn"), tilt=more.pop("tilt"), at=(x, y), total=(foot, LONG * MU[key] / whole), **more, **k)

    one(2.3, 2.55, "H2O", (0.75, 2.75), lone=2, places=bent(ANGLE["H2O"]), turn=0, tilt=0, centre="O", ends="H", arrows=[1, 1], hide=True)
    one(6.8, 2.7, "NH3", (5.2, 2.75), lone=1, places=pyramid(ANGLE["NH3"], start=0), turn=0, tilt=20, centre="N", ends="H", arrows=[1, 1, 1], hide=True)
    one(11.3, 2.2, "CHCl3", (9.75, 1.95), places=tetra, turn=36, tilt=12, centre="C", ends=["H", "Cl", "Cl", "Cl"], arrows=[1, -1, -1, -1])
    for x, y, t in ((2.3, 4.6, "CO_2"), (6.8, 4.6, "BF_3"), (11.3, 4.6, "CCl_4"), (2.3, 0.3, "H_2O"), (6.8, 0.3, "NH_3"), (11.3, 0.3, "CHCl_3")):
        key = t.replace("_", "")
        c.text((x, y), f"$\\mathrm{{{t}}}$: {MU[key]:.2f} D" if MU[key] else f"$\\mathrm{{{t}}}$: 0 D", size="small")
    c.segment((0.2, 4.2), (13.2, 4.2), color="light", width=0.8)
