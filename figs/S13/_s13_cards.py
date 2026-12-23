"""Shared by the figures of S13, Chapters 8 to 11: the card of an element, with its numbers from the data of the book.

    from _s13_cards import CARDS, card

    g = card("Ge")
    g.name, g.Z, g.period, g.group      # germanium, 32, 4, 14
    g.mass                              # 72.63, the relative atomic mass, from elements.yaml
    g.price                             # 7.88, the price of the first electron in eV, from data/P1/moore-1958
    g.radius                            # 120, picometres
    g.density                           # 5.327, g/cm3, for a solid or a liquid; None for a gas
    g.gas_density                       # None; for a gas its density in g/L at 0 degrees Celsius and 1 atmosphere
    g.melting, g.boiling                # degrees Celsius

A value is None when the set has no value; data/S13/element-cards/CITATION.md says why. Radon and francium have no mass,
because nature has no fixed mixture of their atoms.
"""

import csv
import functools
from pathlib import Path
from types import SimpleNamespace

import yaml

ROOT = Path(__file__).resolve().parents[2]
VOLT = 1.000276     # electronvolts of today for one volt of the table of 1958, see data/P1/moore-1958/CITATION.md


def _rows(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def _number(text, zero=0.0):
    return round(float(text) - zero, 2 if zero else 6) if text else None


@functools.cache
def _cards():
    elements = {r["symbol"]: r for r in yaml.safe_load((ROOT / "elements.yaml").read_text(encoding="utf-8"))}
    prices = {r["symbol"]: r["I"] for r in _rows("data/P1/moore-1958/extract/table-34.csv")}
    out = {}
    for r in _rows("data/S13/element-cards/extract/cards.csv"):
        s, e = r["symbol"], elements[r["symbol"]]
        price = _number(prices.get(s))
        out[s] = SimpleNamespace(
            symbol=s, Z=int(r["Z"]), name=e["name_en"], period=e["period"], group=e.get("group"),
            mass=float(e["weight"]["abridged"]) if e.get("weight") else None,
            price=round(price * VOLT, 3) if price else None, radius=int(r["radius_pm"]), form=r["form"],
            density=_number(r["density_g_per_cm3"]), gas_density=_number(r["gas_density_g_per_L"]),
            melting=_number(r["melting_K"], 273.15), boiling=_number(r["boiling_K"], 273.15))
    return out


CARDS = _cards()


def card(symbol):
    """The card of one element. A symbol that is not in the set is an error, with the elements that are."""
    if symbol not in CARDS:
        raise ValueError(f"no card for {symbol!r}; the set has {' '.join(CARDS)}")
    return CARDS[symbol]
