"""Shared by the figures of Q2, Chapter 2, that show the nine boxes: times and errors out of data/Q2/methods-15 and data/Q2/chain-times."""

import re

from _q2_02 import math, np, table

POWERS = ("PBE", "HF", "B3LYP", "MP2", "CCSD(T)")


def shop():
    """For each method and set, in the order of the runs: the seconds of ethanol, those of all eighteen molecules, the errors by reaction."""
    out = {}
    for r in table("methods-15", "energies"):
        b = out.setdefault((r["method"], r["set"]), {"all": 0.0, "errors": {}})
        b["all"] += float(r["processor_s"])
        b.setdefault("energy", {})[r["molecule"]] = float(r["energy_Eh"])
        if r["molecule"] == "ethanol":
            b["ethanol"] = float(r["processor_s"])
    for r in table("methods-15", "errors"):
        out[r["method"], r["set"]]["errors"][r["reaction"]] = float(r["error_kJ_mol"])
    for b in out.values():
        b["size"] = sum(map(abs, b["errors"].values())) / len(b["errors"])
        b["worst"] = max(b["errors"].items(), key=lambda e: abs(e[1]))
    return out


def two(v):
    """A number with two digits that count, and none after the point from ten on."""
    return f"{v:.0f}" if v >= 9.95 else f"{v:.1f}"


def clock(seconds):
    for size, unit in ((3600, "h"), (60, "min")):
        if seconds >= 1.5 * size:
            return two(seconds / size) + " " + unit
    return two(seconds) + " s"


def formula(text):
    """The numbers of a formula at their low place, and an arrow."""
    return re.sub(r"(?<=[A-Za-z])(\d)", r"$_\1$", text).replace(" -> ", r" $\rightarrow$ ")


def chain_line(method):
    """The times of the five chains and the line through the last three: seconds for K functions."""
    p = [(int(r["functions"]), float(r["total_s"])) for r in table("chain-times", "times") if r["method"] == method]
    x, y = [math.log10(k) for k, _ in p[-3:]], [math.log10(t) for _, t in p[-3:]]
    slope, start = np.polyfit(x, y, 1)
    return p, lambda k: 10 ** (start + slope * math.log10(k))


__all__ = ["POWERS", "chain_line", "clock", "formula", "shop", "two"]
