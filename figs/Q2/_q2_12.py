"""Shared by the figures of Q2, Chapter 12: the 74 molecules with their errors, a mark for each of the six kinds, and small tables.

The numbers come from data/Q2/hydration-kinds, changed from kcal/mol to kJ/mol. An error is computed minus measured.
"""

import csv
import math
from pathlib import Path

import numpy as np
from _q2 import (BACK, BAD, FORCE, GOOD, HF, HYBRID, INK, MEASURED, SLOPE, STRUT, WAVE, bar, box, by_others, card, computed, frame, lines,
                 measured, num, page, pl, tint)

from chb.figlib import FULL, figure
from chb.figlib.models import molecule
from chb.figlib.molecules import structure

DATA = Path(__file__).resolve().parents[2] / "data"
KCAL = 4.184                       # kJ for one kcal
KINDS = ("alkane", "alkene", "benzene with a chain", "alcohol", "ketone", "ester")
COLORS = dict(zip(KINDS, ("#4B5563", "#B45309", "#7C3AED", "#1D4ED8", "#BE123C", "#166534"), strict=True))
PLURAL = {"alkane": "alkanes", "alkene": "alkenes", "benzene with a chain": "benzene with a chain", "alcohol": "alcohols", "ketone": "ketones", "ester": "esters"}


def rows(*path):
    with open(DATA.joinpath(*path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _list():
    out = []
    for r in rows("Q2", "hydration-kinds", "extract", "hydration.csv"):
        m, k = KCAL * float(r["measured_kcal_per_mol"]), KCAL * float(r["computed_kcal_per_mol"])
        out.append({"kind": r["kind"], "name": r["name"], "formula": r["formula"], "measured": m, "computed": k, "d": k - m})
    return out


ALL = _list()
D = np.array([r["d"] for r in ALL])


def of(kind):
    return [r for r in ALL if r["kind"] == kind]


def one(name):
    return next(r for r in ALL if r["name"] == name)


def me(d):
    return float(np.mean(d))


def mae(d):
    return float(np.mean(np.abs(d)))


def rmse(d):
    return float(np.sqrt(np.mean(np.square(d))))


def worst(d):
    return float(np.max(np.abs(d)))


def count(formula, *symbols):
    """The number of atoms of some elements in a formula such as C10H22O."""
    import re
    return sum(int(n or 1) for s, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula) if s in symbols)


def mark(c, p, kind, r=0.075, width=0.9):
    """The mark of a kind: another shape for each, and its colour."""
    x, y = p
    col = COLORS[kind]
    if kind == "alkane":
        c.circle(p, r, color=col, fill="white", width=width)
    elif kind == "alcohol":
        c.circle(p, r, color=col, fill=col, width=width)
    elif kind == "alkene":
        c.polygon([(x - r, y - 0.8 * r), (x + r, y - 0.8 * r), (x, y + r)], color=col, fill="white", width=width)
    elif kind == "ketone":
        c.polygon([(x - r, y - 0.8 * r), (x + r, y - 0.8 * r), (x, y + r)], color=col, fill=col, width=width)
    elif kind == "benzene with a chain":
        c.polygon([(x - r, y), (x, y - r), (x + r, y), (x, y + r)], color=col, fill="white", width=width)
    else:
        q = 0.85 * r
        c.polygon([(x - q, y - q), (x + q, y - q), (x + q, y + q), (x - q, y + q)], color=col, fill=col, width=width)


def legend(c, x, y, step=0.45, kinds=KINDS):
    """The marks and names of the kinds under each other."""
    for i, k in enumerate(kinds):
        mark(c, (x, y - i * step), k, r=0.09)
        c.text((x + 0.2, y - i * step), STRUT + PLURAL[k], pos="right", gap=0, size="footnotesize")


def middle(c, mol, turn, tilt, scale, at, xyz=None, **kw):
    """A molecule with the middle of its drawing at `at`. It gives the places of the atoms on the page."""
    from chb.figlib.models import EYE, mo, view
    xyz = np.array(mo.solid(mol)[1] if xyz is None else xyz, float)
    xyz = xyz - (xyz.max(axis=0) + xyz.min(axis=0)) / 2
    q = view(xyz, turn, tilt)
    q = q[:, :2] * (EYE / (EYE - q[:, 2]))[:, None]
    at = np.asarray(at, float) - scale * (q.max(axis=0) + q.min(axis=0)) / 2
    molecule(c, mol, turn=turn, tilt=tilt, scale=scale, at=at, xyz=xyz, **kw)
    return [at + scale * p for p in q]


def table(c, x0, y1, widths, body, h=0.5, head=True, colors=None, lines_at=None, size="", left=(0,)):
    """A small table: the columns in `left` stand left, the others right in their widths. `body` is a list of rows of words."""
    edge = np.concatenate([[0], np.cumsum(widths)]) + x0
    for i, r in enumerate(body):
        y = y1 - (i + 0.5) * h
        for j, w in enumerate(r):
            kw = {"color": (colors or {}).get((i, j), "muted" if head and i == 0 else "ink"), "size": size}
            if j in left:
                c.text((edge[j] + 0.1, y), STRUT + w, pos="right", gap=0, **kw)
            else:
                c.text((edge[j + 1] - 0.1, y), STRUT + w, pos="left", gap=0, **kw)
    if head:
        c.segment((edge[0], y1 - h), (edge[-1], y1 - h), color="muted", width=0.7)
    for i in lines_at or ():
        c.segment((edge[0], y1 - i * h), (edge[-1], y1 - i * h), color="light", width=0.6)
    return edge


__all__ = ["ALL", "BACK", "BAD", "COLORS", "D", "FORCE", "FULL", "GOOD", "HF", "HYBRID", "INK", "KCAL", "KINDS", "MEASURED", "PLURAL", "SLOPE", "STRUT", "WAVE",
           "bar", "box", "by_others", "card", "computed", "count", "figure", "frame", "legend", "lines", "mae", "mark", "math", "me", "measured", "middle",
           "np", "num", "of", "one", "page", "pl", "rmse", "rows", "structure", "table", "tint", "worst"]
