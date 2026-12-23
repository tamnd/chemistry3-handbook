"""Shared by the figures of S15, Chapter 4: the measured gases, the table of 1858, a litre box, a closed bottle, a card and a cube.

RHO is the density in g/L of eight gases at 25 degrees and 1 bar. It is the molar mass over the volume of one mole; the volumes of one mole
are from the NIST Chemistry WebBook (webbook2026), and D is the density against hydrogen. SHARE is typed from page 9 of cannizzaro1858 and is
checked against data/S15/cannizzaro-1858 on each run.
"""

import csv
from pathlib import Path

from _s15 import GREY, MARK, STRUT

from chb.figlib import chem as ch
from chb.figlib import tint
from chb.figlib.particles import Vessel

MASS = {"H2": 2.016, "He": 4.003, "CH4": 16.04, "NH3": 17.03, "N2": 28.02, "air": 28.97, "O2": 32.00, "CO2": 44.01}          # g/mol
VOLUME = {"H2": 24.8041, "He": 24.8014, "CH4": 24.7468, "NH3": 24.53, "N2": 24.7849, "air": 24.79, "O2": 24.7734, "CO2": 24.6663}       # L/mol
RHO = {g: MASS[g] / VOLUME[g] for g in MASS}
D = {g: RHO[g] / RHO["H2"] for g in MASS}
assert [f"{RHO[g]:.3g}" for g in ("H2", "O2", "CO2")] == ["0.0813", "1.29", "1.78"]

HYDROGEN, OXYGEN, CHLORINE = "#64748B", "#B91C1C", "#15803D"        # the tint of a cube of gas; its name stands beside it

NAMES = {"hydrogen": "H2", "oxygen": "O2", "nitrogen": "N2", "chlorine": "Cl2", "hydrogen chloride": "HCl", "water": "H2O", "ammonia": "NH3",
         "carbon monoxide": "CO", "carbon dioxide": "CO2", "diethyl ether": "C4H10O", "ethylene": "C2H4", "propylene": "C3H6", "acetic acid": "C2H4O2",
         "acetic anhydride": "C4H6O3", "ethanol": "C2H6O", "nitrogen monoxide": "NO"}
ELEMENTS = ("H", "C", "N", "O", "Cl")


def _page_9():
    file = Path(__file__).resolve().parents[2] / "data/S15/cannizzaro-1858/extract/page-9.csv"
    rows = {}
    for row in csv.DictReader(file.open(encoding="utf-8")):
        if row["today"] in NAMES:
            rows[row["today"]] = {"molecule": float(row["molecule"]), **{e: float(row[e]) for e in ELEMENTS if row[e]}}
    return rows


SHARE = _page_9()
assert set(SHARE) == set(NAMES)
for _r in SHARE.values():
    assert sum(v for k, v in _r.items() if k != "molecule") == _r["molecule"]


def num(v):
    """A number of the table: 35.5 or 12."""
    return f"{v:g}"


def words(c, x, y, lines, step=0.42, **kw):
    """Lines of words under each other, the first with its middle at the height y."""
    lines = [lines] if isinstance(lines, str) else lines
    for k, t in enumerate(lines):
        c.text((x, y - step * k), STRUT + t, **kw)


def litre(c, x, y, w, contents, seed=1, r=0.2, name="", shapes=None, fill=None):
    """A closed box, one litre, with its lower left corner at (x, y), and molecules in it. name stands under it as a formula or words."""
    v = ch.box(c, x, y, x + w, y + w, fill=fill)
    if contents:
        ch.fill(c, v, contents, r=r, seed=seed, shapes=shapes)
    if name:
        c.text((x + w / 2, y - 0.32), STRUT + name)
    return v


def volume_row(c, y, left, product, n=4, w=1.92, r=0.24):
    """A row of litre boxes with n molecules each: the gases before, an arrow, and two boxes of the product (empty for None)."""
    x = 0.15
    for k, g in enumerate(left):
        litre(c, x, y, w, {g: n}, seed=7 + 3 * k, r=r)
        x += w
        if k + 1 < len(left):
            if left[k + 1] != g:
                c.text((x + 0.22, y + w / 2), "+", size="large")
                x += 0.44
            else:
                x += 0.08
    c.arrow((x + 0.08, y + w / 2), (x + 0.82, y + w / 2), width=1.2)
    x += 0.9
    for k in range(2):
        litre(c, x, y, w, {product: n} if product else {}, seed=31 + 3 * k, r=0.88 * r)
        x += w + 0.08


def bottle(c, x, y, w, h, contents=None, seed=1, r=0.2, colour=GREY):
    """A closed bottle of glass with the middle of its foot at (x, y), and molecules in its body. Gives the height of its top."""
    n, body = 0.17 * w, 0.76 * h
    c.path([(x - w / 2 + 0.08, y), (x + w / 2 - 0.08, y), (x + w / 2, y + 0.08), (x + w / 2, y + body - 0.12), (x + n, y + body + 0.1), (x + n, y + 0.93 * h),
            (x - n, y + 0.93 * h), (x - n, y + body + 0.1), (x - w / 2, y + body - 0.12), (x - w / 2, y + 0.08)], closed=True, width=1.1, fill=tint(colour, 0.94))
    c.rounded_rect(x - 1.25 * n, y + 0.87 * h, x + 1.25 * n, y + h, 0.04, width=0.8, fill=tint("ink", 0.55))
    if contents:
        ch.fill(c, Vessel((x - w / 2 + 0.03, y + 0.03, x + w / 2 - 0.03, y + body - 0.1)), contents, r=r, seed=seed)
    return y + h


def card(c, x, y, w, h, colour=MARK, open_=False):
    """An empty card with its middle at (x, y). open_ gives it the dashed border of a thing that is missing."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.14, color=colour, width=1.2, dash="dashed" if open_ else "solid", fill="white" if open_ else tint(colour, 0.94))


def cube(c, x, y, a, colour, k=0.32):
    """A cube with the lower left corner of its front at (x, y) and the edge a."""
    d = k * a
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, width=0.8, fill=tint(colour, 0.78))
    c.path([(x, y + a), (x + a, y + a), (x + a + d, y + a + d), (x + d, y + a + d)], closed=True, width=0.8, fill=tint(colour, 0.9))
    c.path([(x + a, y), (x + a + d, y + d), (x + a + d, y + a + d), (x + a, y + a)], closed=True, width=0.8, fill=tint(colour, 0.62))
    return a + d


def glass(c, x, y, w, h, level, colour="#0369A1"):
    """A glass with water, with the middle of its foot at (x, y). level is the part of its height."""
    a, b = 0.4 * w, 0.5 * w
    t = a + (b - a) * level
    c.path([(x - a, y), (x + a, y), (x + t, y + level * h), (x - t, y + level * h)], closed=True, color=None, fill=tint(colour, 0.68))
    c.segment((x - t, y + level * h), (x + t, y + level * h), color=colour, width=0.8)
    c.path([(x - b, y + h), (x - a, y), (x + a, y), (x + b, y + h)], width=1.2)
