"""Shared by the figures of Q2, Chapter 2, that show the nine boxes: energies and errors out of data/Q2/many-levels, and the price by the law of the chapter."""

import re

from _q2_02 import table

POWER = {"PBE": 3, "HF": 4, "B3LYP": 4, "wB97X-D": 4, "MP2": 5, "CCSD(T)": 7}
FUNCTIONS = {"STO-3G": 21, "6-31G*": 57, "cc-pVDZ": 72, "cc-pVTZ": 174}          # for ethanol: two carbon atoms, one oxygen atom, six hydrogen atoms


def shop():
    """For each method and set: the energies and the errors, the functions of ethanol K and the power p. In the order of K to the power p."""
    out = {}
    for r in table("many-levels", "energies"):
        b = out.setdefault((r["method"], r["set"]), {"errors": {}, "energy": {}})
        b["energy"][r["molecule"]] = float(r["energy_Eh"])
    for r in table("many-levels", "errors"):
        out[r["method"], r["set"]]["errors"][r["reaction"]] = float(r["error_kJ_mol"])
    for (m, basis), b in out.items():
        b["size"] = sum(map(abs, b["errors"].values())) / len(b["errors"])
        b["worst"] = max(b["errors"].items(), key=lambda e: abs(e[1]))
        b["functions"], b["power"] = FUNCTIONS[basis], POWER[m]
    return dict(sorted(out.items(), key=lambda e: e[1]["functions"] ** e[1]["power"]))


def two(v):
    """A number with one digit after the point, and none from 100 on."""
    return f"{v:.0f}" if v >= 99.95 else f"{v:.1f}"


def twice(b):
    """What a molecule of twice the size costs."""
    return f"{2 ** b['power']} times"


def formula(text):
    """The numbers of a formula at their low place, and an arrow."""
    return re.sub(r"(?<=[A-Za-z])(\d)", r"$_\1$", text).replace(" -> ", r" $\rightarrow$ ")


__all__ = ["FUNCTIONS", "POWER", "formula", "shop", "twice", "two"]
