"""P1, Chapter 9, fig:bon-lab-gap. The band gap of 17 solids and the zero of six metals against the higher electronegativity."""

import csv

from _p1_09 import CHI, DATA, METAL, METAL_BELOW

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

ROWS = list(csv.DictReader((DATA / "triangle-30" / "extract" / "substances.csv").open(encoding="utf-8")))
GAPS = {r["name"]: (CHI[r["second"]], float(r["gap_eV"])) for r in ROWS if r["gap_eV"]}
METALS = {r["name"]: CHI[r["second"]] for r in ROWS if r["kind"] == "metal"}
OTHERS = [CHI[r["second"]] for r in ROWS if r["kind"] != "metal"]
# Every border between these two values parts the thirty substances with no mistake.
LOW, HIGH = max(METALS.values()), min(OTHERS)
assert (len(GAPS), len(METALS), LOW, HIGH) == (17, 6, 1.64, 1.78)
NAMES = {"CsF": "CsF, CaF_2", "Al2O3": "Al_2O_3", "SiO2": "SiO_2", "Mg2Si": "Mg_2Si", "I2": "I_2", "S8": "S_8"}
SIDE = {"CsF": "above", "LiF": "left", "BN": "left", "KBr": "below", "NaCl": "right", "MgO": "right", "SiO2": "right", "Al2O3": "right",
        "Mg2Si": "right", "Si": "above", "GaAs": "right", "SiC": "right", "C": "above", "S8": "above", "ZnS": "left", "I2": "right"}


@figure("p1-09-lab-gap", size=(FULL, 3.0), kind="graph",
        alt="A graph of the band gap from 0 to 14 electronvolts against the higher of two electronegativities from 0.6 to "
            "4. Six metals lie at zero, from caesium at 0.77 to aluminium at 1.64. From silicon at 1.98 on the points climb, "
            "over diamond at 5.5 and salt at 9, to lithium fluoride at 13.6. Iodine lies far below the rest. A grey "
            "strip from 1.64 to 1.78 parts the metals from the others, and a dashed line stands at 2.10.")
def lab_gap(c):
    c.aspect = "auto"
    f = ph.Frame(c, (0.6, 4.0), (0, 14.5))
    c.polygon([f(LOW, 0), f(HIGH, 0), f(HIGH, 14.5), f(LOW, 14.5)], fill=tint("muted", 0.75), color="none", width=0)
    c.path([f(METAL_BELOW, 1.4), f(METAL_BELOW, 14.5)], color="muted", width=0.9, dash="dashed")
    f.axes("\\chi_\\mathrm{high}", "", "", "", xticks=(1, 1.5, 2, 2.5, 3, 3.5, 4), yticks=(0, 5, 10), grid=False, over=(0.05, 0.6))
    c.text(f(0.64, 13.6), "band gap in eV", pos="right", gap=2)
    c.label(f(METAL_BELOW, 13.6), "2.10", pos="right", gap=3, size="footnotesize")
    for x in METALS.values():
        f.point(x, 0, color=METAL)
    c.text(f(1.15, 0), "six metals", pos="above", gap=5, color=METAL)
    assert GAPS["CsF"] == GAPS["CaF2"]  # one circle with two names
    for name, (x, y) in GAPS.items():
        c.point(f(x, y), r=2.4, color="ink", hollow=True)
        if name == "CaF2":
            continue
        c.label(f(x, y), f"\\mathrm{{{NAMES.get(name, name)}}}", pos=SIDE[name], gap=4, size="footnotesize")
