"""F7, Chapter 3, fig:fbd-small. Ten dipole moments that are allowed, by their size."""

import csv
from pathlib import Path

from _f7_02 import box_name, ce
from _f7_03 import page

from chb.figlib import FULL, figure

HERE = Path(__file__).resolve().parents[2] / "data/P1/dipoles-1967/extract/dipoles.csv"
TEN = {"CO": "Cov", "AsH3": "C3v", "NF3": "C3v", "OF2": "C2v", "PH3": "C3v", "OCS": "Cov", "NH3": "C3v", "SO2": "C2v", "H2O": "C2v", "CH3Cl": "C3v"}
COLOR = {"Cov": "#1D4ED8", "C2v": "#B45309", "C3v": "#0D9488"}


@figure("f7-03-allowed-but-small", size=(FULL, 2.9), kind="graph",
        alt="Ten bars for dipole moments in debye. CO 0.112, C infinity v. AsH3 0.20, C3v. NF3 0.235, C3v. OF2 0.297, C2v. PH3 0.58, C3v. OCS 0.712, C infinity v. NH3 1.47, C3v. SO2 1.63, C2v. H2O 1.85, C2v. CH3Cl 1.87, C3v. Each box has small and large values.")
def small(c):
    page(c, FULL, 2.9)
    value = {r["formula"]: r["dipole_D"] for r in csv.DictReader(HERE.open())}
    order = sorted(TEN, key=lambda f: float(value[f]))
    unit, x0 = 4.3, 3.0
    for t in (0.5, 1.0, 1.5, 2.0):
        c.segment((x0 + unit * t, 0.75), (x0 + unit * t, 7.2), color="light", width=0.7)
        c.text((x0 + unit * t, 0.5), f"{t:g}", size="footnotesize", tick=True)
    c.text((x0 + unit, 0.12), "dipole moment in D", size="footnotesize")
    for k, f in enumerate(order):
        y = 6.88 - 0.635 * k
        c.label((0.2, y), ce(f), pos="right", gap=0)
        c.label((2.8, y), box_name(TEN[f]), pos="left", gap=0, color=COLOR[TEN[f]])
        w = unit * float(value[f])
        c.path([(x0, y - 0.19), (x0 + w, y - 0.19), (x0 + w, y + 0.19), (x0, y + 0.19)], closed=True, color=None, fill=COLOR[TEN[f]])
        c.text((x0 + w + 0.15, y), value[f], pos="right", gap=0, size="small")
    c.segment((x0, 0.75), (x0, 7.2), color="ink", width=0.9)
