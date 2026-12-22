"""Shared by the figures of P2, Chapter 3 on the peroxide cup: the output of the simulation, and the numbers of the text."""

import json
import os

from _p2_03 import ROOT, dh

CUP = os.path.join(ROOT, "sims", "P2", "coffee-cup", "out")
with open(os.path.join(CUP, "summary.json"), encoding="utf-8") as file:
    COFFEE = json.load(file)                           # simulated: no cup was mixed
DH_PEROXIDE = dh({"H2O2(aq)": 1}, {"H2O(l)": 1, "O2(g)": 0.5})
assert round(DH_PEROXIDE, 2) == COFFEE["dH_kJ_per_mol"] == -94.66
_read = COFFEE["readings"]
assert (_read["highest_rise_K"], round(_read["line_rise_K"], 1), round(_read["line_rise_error_K"], 1)) == (18.4, 19.5, 0.1)
assert (round(_read["dH_from_highest_kJ_per_mol"], 1), round(_read["dH_from_line_kJ_per_mol"], 1)) == (-90.3, -95.5)
assert round(_read["slope_K_per_min"], 2) == -0.38 and round(COFFEE["rise_with_no_loss_K"], 1) == 19.3
