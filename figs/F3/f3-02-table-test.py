"""F3, Chapter 2, fig:usi-table-test. Printed meq/L minus those that follow from the printed mg/L, for 32 pairs."""

import csv
from pathlib import Path

from _f3_02 import CE, GOOD, POINT, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

M = {"Ca^2+": 40.08, "Mg^2+": 24.31, "Na+": 22.99, "K+": 39.10, "HCO3-": 61.02, "SO4^2-": 96.06, "Cl-": 35.45, "F-": 19.00, "NO3-": 62.00}     # g/mol
NAME = {"Ca^2+": CE["Ca"], "Mg^2+": CE["Mg"], "Na+": CE["Na"], "K+": r"\mathrm{K^{+}}", "HCO3-": CE["HCO3"], "SO4^2-": CE["SO4"], "Cl-": CE["Cl"],
        "F-": r"\mathrm{F^{-}}", "NO3-": CE["NO3"]}
RIVERS = ("amazon", "mississippi", "world-1963", "world-1979")
with (Path(__file__).resolve().parents[2] / "data/P2/rivers-hem-1985/extract/rivers.csv").open(encoding="utf-8") as f:
    ROWS = [r for r in csv.DictReader(f) if r["mg_per_L"] != "nan"]
OFF = {(r["river"], r["constituent"]): 1000 * (float(r["meq_per_L"]) - float(r["mg_per_L"]) * abs(int(r["charge"])) / M[r["constituent"]]) for r in ROWS}
BAD = {k: v for k, v in OFF.items() if abs(v) > 0.51}          # 0.5, and 0.002 for the rounded molar mass
assert len(OFF) == 32 and {k: f"{v:.1f}" for k, v in BAD.items()} == {("world-1963", "SO4^2-"): "10.0", ("world-1963", "NO3-"): "0.9"}


@figure("f3-02-table-test", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A graph with nine columns, one for each ion, and up to four dots in a column. A grey band runs from minus 0.5 to plus 0.5. Thirty dots lie in the "
            "band. The nitrate of the mean river of 1963 lies a little above it, at 0.9, and the sulfate of the same river far above, at 10.")
def table_test(c):
    f = ph.Frame(c, (0, 9), (-1.2, 11))
    c.polygon([f(0, -0.5), f(9, -0.5), f(9, 0.5), f(0, 0.5)], color=None, fill=tint(GOOD, 0.75))
    f.axes("", "", xticks=(), yticks=(0, 2, 4, 6, 8, 10), over=(0, 0), grid=False)
    c.segment(f(0, 0), f(9, 0), color=GOOD, width=0.7)
    for i, ion in enumerate(M):
        for k, river in enumerate(RIVERS):
            if (river, ion) in OFF:
                bad = (river, ion) in BAD
                c.point(f(i + 0.2 + 0.2 * k, OFF[river, ion]), color=POINT if bad else GOOD, r=3.0 if bad else 2.2)
        c.label(f(i + 0.5, -1.85), NAME[ion], pos="center", size="footnotesize")
    c.text(f(5.45, 10), "mean river of 1963, sulfate", pos="left", gap=0, color=POINT)
    c.text(f(8.55, 1.9), "nitrate", pos="center", color=POINT)
    c.text(f(0.1, 1.05), "what rounding allows", pos="right", gap=0, color=GOOD)
    c.text(f(0, 11.9), "Printed minus computed, in units of 0.001 meq/L", pos="right", gap=0)
