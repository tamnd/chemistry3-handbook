"""Shared by the figures of P1, Chapter 7: the measured depths of the electrons, the rule of filling, and three drawers.

The depth of a level is the energy that it takes to free one electron from it, in eV, for the lowest state of the ion that
stays behind. "a": free atoms, from the NIST Atomic Spectra Database 5.12 (the first ionization energy, plus the lowest
level of the ion that has the hole). "x": the X-ray Data Booklet, Table 1-1: solids for most of the elements, gases for
N, O, F, Ne, Cl and Ar. Where a p level is two peaks, the larger one (p 3/2) stands here.
"""

import math
import re
from pathlib import Path

import yaml

from chb.figlib import elements as el
from chb.figlib import physics as ph
from chb.figlib import tint

ACC = "#0F6868"
WARM = "#B45309"
BLOCK = {"s": "#1D4ED8", "p": "#B45309", "d": "#0D9488", "f": "#86198F"}      # the four blocks, in this order
LETTER = "spdfg"
RIDGE = {"1s": "#1D4ED8", "2s": "#B45309", "2p": "#0D9488", "3s": "#86198F", "3p": "#BE123C"}      # one colour for one ridge
ROOMS = {"s": 1, "p": 3, "d": 5, "f": 7, "g": 9}
_ROWS = yaml.safe_load((Path(__file__).resolve().parents[2] / "elements.yaml").read_text(encoding="utf-8"))
_ROWS = _ROWS if isinstance(_ROWS, list) else _ROWS["elements"]
CONFIG = {row["symbol"]: row["configuration"] for row in _ROWS if "configuration" in row}

LEVELS = {
    "H": {"1s": (13.598, "a")},
    "He": {"1s": (24.587, "a")},
    "Li": {"1s": (64.41, "a"), "2s": (5.392, "a")},
    "Be": {"1s": (123.6, "a"), "2s": (9.323, "a")},
    "B": {"1s": (200.7, "a"), "2s": (12.93, "a"), "2p": (8.298, "a")},
    "C": {"1s": (284.2, "x"), "2s": (16.59, "a"), "2p": (11.260, "a")},
    "N": {"1s": (409.9, "x"), "2s": (20.33, "a"), "2p": (14.534, "a")},
    "O": {"1s": (543.1, "x"), "2s": (28.48, "a"), "2p": (13.618, "a")},
    "F": {"1s": (696.7, "x"), "2s": (37.86, "a"), "2p": (17.423, "a")},
    "Ne": {"1s": (870.2, "x"), "2s": (48.47, "a"), "2p": (21.565, "a")},
    "Na": {"1s": (1070.8, "x"), "2s": (70.96, "a"), "2p": (37.99, "a"), "3s": (5.139, "a")},
    "Mg": {"1s": (1303.0, "x"), "2s": (88.7, "x"), "2p": (57.56, "a"), "3s": (7.646, "a")},
    "Al": {"1s": (1559.6, "x"), "2s": (117.8, "x"), "2p": (72.55, "x"), "3s": (10.62, "a"), "3p": (5.986, "a")},
    "Si": {"1s": (1839.0, "x"), "2s": (149.7, "x"), "2p": (99.42, "x"), "3s": (13.46, "a"), "3p": (8.152, "a")},
    "P": {"1s": (2145.5, "x"), "2s": (189.0, "x"), "2p": (135.0, "x"), "3s": (16.15, "a"), "3p": (10.487, "a")},
    "S": {"1s": (2472.0, "x"), "2s": (230.9, "x"), "2p": (162.5, "x"), "3s": (20.20, "a"), "3p": (10.360, "a")},
    "Cl": {"1s": (2822.4, "x"), "2s": (270.0, "x"), "2p": (200.0, "x"), "3s": (24.54, "a"), "3p": (12.968, "a")},
    "Ar": {"1s": (3205.9, "x"), "2s": (326.3, "x"), "2p": (248.4, "x"), "3s": (29.24, "a"), "3p": (15.760, "a")},
}


# ------------------------------------------------------------------------------------------------ the rule of filling
def order(key=lambda n, l: (n + l, n), top=9, deep=4):
    """The subshells in the order of filling, as names. The rule: the smaller n + l first, and of two equal sums the
    smaller n."""
    pairs = [(n, l) for n in range(1, top) for l in range(min(n, deep))]
    return [f"{n}{LETTER[l]}" for n, l in sorted(pairs, key=lambda q: key(*q))]


ORDER = order()


def fill(z, names=None, rooms=2):
    """The configuration of z electrons by the rule: a dict from the name of a subshell to its electrons."""
    out = {}
    for name in names or ORDER:
        if z <= 0:
            break
        out[name] = min(z, rooms * ROOMS[name[1]])
        z -= out[name]
    if z > 0:
        raise ValueError("not enough subshells")
    return out


def block(z):
    """The block of element z by the rule: the kind of the subshell that takes the last electron."""
    return list(fill(z))[-1][1]


def rows_of(names=None, rooms=2, top=118):
    """The rows of a table in which a new row begins with each s subshell: a list of rows of [name, places]."""
    out = []
    for name in names or ORDER:
        if name[1] == "s":
            out.append([])
        n = min(rooms * ROOMS[name[1]], top)
        if n:
            out[-1].append((name, n))
        top -= n
        if not top:
            break
    return [r for r in out if r]


def measured(symbol):
    """The measured ground configuration, from elements.yaml."""
    text, out = CONFIG[symbol], {}
    if text.startswith("["):
        core, _, text = text.partition("]")
        out = measured(core[1:])
    for name, n in re.findall(r"(\d[spdf])(\d+)", text):
        out[name] = int(n)
    return out


def hund(name, held):
    """The electrons in the rooms of one subshell, one in each room first."""
    rooms = ROOMS[name[1]]
    return [(1 if i < held else 0) + (1 if i < held - rooms else 0) for i in range(rooms)]


NOBLE = (0, 2, 10, 18, 36, 54, 86, 118)
assert [sum(n for _, n in r) for r in rows_of()] == [b - a for a, b in zip(NOBLE, NOBLE[1:], strict=False)] == [2, 8, 8, 18, 18, 32, 32]
assert ORDER[:9] == ["1s", "2s", "2p", "3s", "3p", "4s", "3d", "4p", "5s"]
for _s, _row in LEVELS.items():                   # each element has a peak for each subshell that the rule fills
    assert list(_row) == list(fill(el.element(_s).number)) and measured(_s) == fill(el.element(_s).number)
    _d = [e for e, _ in _row.values()]
    assert _d == sorted(_d, reverse=True)


# ---------------------------------------------------------------------------------------------------------- drawers
def peak(f, at, n, colour=ACC, s=0.022, high=1.0, under=None, fill_k=0.6):
    """One peak at the energy `at`, on a log axis. The width is the same for all, so the area counts the electrons."""
    x0 = math.log10(at)
    xs = [x0 + s * k / 10 for k in range(-36, 37)]
    ys = [high * n * math.exp(-0.5 * (k / 10) ** 2) for k in range(-36, 37)]
    pts = [tuple(f(x, y)) for x, y in zip(xs, ys, strict=True)]
    f.c.polygon([*pts], fill=tint(colour, fill_k) if under is None else under, color=colour, width=1.0)


def log_axis(f, ticks, name="depth of the level", unit="eV", words=True):
    """The horizontal axis: depth on a log scale, the deep levels on the left."""
    c, (a, b) = f.c, f.xr
    c.segment(f(a, 0), f(b, 0), width=0.7)
    for t in ticks:
        c.tick(f(math.log10(t), 0), (0, 1), length=4)
        c.label(f(math.log10(t), 0), f"{t:g}", pos="below", size="footnotesize", gap=3, tick=True)
    if words:
        c.text(f((a + b) / 2, 0), f"{name} ({unit}), log scale: the deep levels are on the left", pos="below", gap=14)


def spectrum(c, symbol, box, lo=3, hi=5000, top=6.6, ticks=(1000, 100, 10), axis=True, names=True, s=0.022,
             levels=None, colour=ACC, numbers=True, push=None):
    """The spectrum of one element: a peak for each subshell, with its name and its electrons."""
    f = ph.Frame(c, (math.log10(hi), math.log10(lo)), (0, top), box=box)
    rows, held = levels or LEVELS[symbol], fill(el.element(symbol).number) if levels is None else None
    for name, value in rows.items():
        e, n = (value[0], held[name]) if held else value
        peak(f, e, n, colour=colour, s=s)
        if names:
            c.label(f(math.log10(e), n), rf"\mathrm{{{name}}}", pos="above", gap=3)
        if numbers:
            c.label(f(math.log10(e) + (push or {}).get(name, 0), n), f"{e:.4g}" if e >= 1000 else f"{e:.1f}", pos="above", gap=13 if names else 3,
                    size="footnotesize")
    log_axis(f, ticks, words=axis)
    return f


U = 0.62


def boxes(c, x, y, held, name="", u=U, fill_box="white", colour="ink", size="footnotesize", mark=()):
    """A row of rooms with its lower left corner at (x, y): an arrow for each electron. mark: rooms in a warm tint."""
    for i, n in enumerate(held):
        x0 = x + u * i
        c.polygon([(x0, y), (x0 + u, y), (x0 + u, y + u), (x0, y + u)],
                  fill=tint(WARM, 0.75) if i in mark else fill_box, width=0.9, color=colour)
        spots = {0: (), 1: ((0.5, True),), 2: ((0.33, True), (0.67, False))}[n] if isinstance(n, int) else n
        for at, up in spots:
            a, b = y + 0.12 * u, y + 0.88 * u
            c.arrow((x0 + at * u, a if up else b), (x0 + at * u, b if up else a), width=1.1, color=colour)
    if name:
        c.label((x + u * len(held) / 2, y), rf"\mathrm{{{name}}}", pos="below", gap=3, size=size)
    return x + u * len(held)
