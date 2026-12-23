"""Helpers of A2, Chapter 14: the sheets of the thirty files, drawn from the measured lines in data/A2/cold-cases.

    pair(c, 1, 2)          two files, one above the other: carbon on the left, proton on the right
    single(c, 24)          one file: carbon above, proton below
    mapped(c, 23)          one file with its HMBC
    full(c, "first")       a case with all four witnesses: mass and infrared above, carbon and proton below

A digit over a carbon line is the number of hydrogen atoms on this carbon atom. A letter names a proton signal, and the slips
above the axis show each comb once more, all with the same scale in Hz and each with its own height. The files of the BMRB
have the heights of the record. The others have none: there all carbon lines with hydrogen are equally tall, and those without
have half the height; a heap of lines of which only the two ends are known is a flat block. No program and no alternative text says the name of a substance.
"""

import csv
from pathlib import Path

import numpy as np
from _a2 import CARBON, GREY, MASS, PROTON, STRUT, tint
from _a2_spectra import Sheet, infrared, mass, two

from chb.figlib import FULL, molecules

DATA = Path(__file__).resolve().parents[2] / "data/A2/cold-cases/extract"
FORMULA = {1: "C3H4O", 2: "C4H8O2", 3: "C4H8O2", 4: "C5H8", 5: "C4H7BrO2", 6: "C7H8O", 7: "C7H8O", 8: "C7H8O", 9: "C7H5ClO", 10: "C5H8O",
           11: "C8H8O", 12: "C8H8O", 13: "C8H8O", 14: "C8H8O2", 15: "C8H8O3", 16: "C8H8O3", 17: "C7H6O2", 18: "C9H18O", 19: "C8H6O3",
           20: "C6H6O2", 21: "C7H7NO", 22: "C9H14O"}
MASSES = {23: "152.0468", 24: "166.0624", 25: "192.1145", 26: "205.9726 and 207.9705", 27: "135.0679", 28: "150.1039", 29: "192.1509", 30: "164.0832"}
LIMIT = {23: 40, 25: 200, 28: 44, 29: 300}             # the smallest height of a spot in the drawing, in units of the noise
PATTERN = {"d": (1,), "t": (1, 1), "quint": (1,) * 4, "sext": (1,) * 5, "sept": (1,) * 6}


def rows(name):
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


SIGNALS, LINES, SPOTS = rows("signals.csv"), rows("bmrb-lines.csv"), rows("spots.csv")
TITLE = {"first": "The first case", "second": "The second case", "sealed": "The sealed case"}
FORMULA |= {"first": "C9H10O3", "second": "C11H12O4"}
MASSES["sealed"] = "236.0681"
PEAKS = {"first": ((166, 26), (124, 100)), "sealed": ((236, 6), (194, 35), (152, 93), (137, 100))}
STRONG = {"vs": 0.8, "s": 0.55, "m": 0.33, "w": 0.14}       # how deep a band hangs: the record has these words and no numbers
BANDS = {
    "first": "3357 s, 2919 w, 2847 w, 1725 vs, 1697 w, 1604 vs, 1500 w, 1463 m, 1429 m, 1377 m, 1370 m, 1344 w, 1312 s, 1293 s, 1232 vs, 1218 vs, 1154 vs, "
             "1119 vs, 1034 vs, 999 s, 970 vs, 904 vs, 854 s, 817 vs, 725 m, 673 vs, 622 vs, 606 vs",
    "sealed": "1765 vs, 1684 vs, 1604 s, 1579 m, 1490 w, 1424 w, 1412 m, 1366 s, 1303 w, 1271 w, 1248 s, 1186 vs, 1149 vs, 1119 vs, 1064 s, 1045 m, 1013 vs, 982 s, "
              "953 m, 909 s, 841 m, 823 m, 779 m, 739 m, 670 m, 640 m"}
LISTS = {                                  # the lists of the text: shift and hydrogen atoms; shift, comb, steps, atoms
    "first": ("170.3 0, 156.5 0, 151.3 0, 140.8 0, 114.4 1, 114.1 1, 106.4 1, 21.5 3, 21.3 3",
              "6.48 to 6.46|m||2, 6.36|t|1.7|1, 5.65|br s||1, 2.28|s||3, 2.27|s||3"),
    "second": ("169.2 0, 151.0 0, 140.5 0, 119.8 1, 112.6 1, 21.5 3, 21.2 3", "6.80 to 6.79|m||2, 6.72|t|1.8|1, 2.35|s||3, 2.27|s||6"),
    "sealed": ("196.4 0, 169.1 0, 168.4 0, 154.1 0, 150.2 0, 131.5 1, 128.2 0, 119.2 1, 117.5 1, 29.5 3, 21.2 3",
               "7.84|d|8.6|1, 7.09|dd|8.6 2.1|1, 6.95|d|2.1|1, 2.53|s||3, 2.33|s||3, 2.29|s||3")}
for _n, (_c, _p) in LISTS.items():
    for _v in _c.split(", "):
        SIGNALS.append({"file": _n, "witness": "carbon", "solvent": "CDCl3", "shift": _v.split()[0], "kind": ("C", "CH", "CH2", "CH3")[int(_v.split()[1])]})
    for _k, _v in enumerate(_p.split(", ")):
        _s, _kind, _steps, _atoms = _v.split("|")
        SIGNALS.append({"file": _n, "witness": "proton", "solvent": "CDCl3", "mhz": "400", "letter": "abcdefg"[_k], "shift": _s, "kind": _kind, "steps_hz": _steps,
                        "atoms": _atoms})


def tex(formula):
    """C4H8O2 or (CD3)2CO with its numbers set low."""
    return "".join(f"$_{{{a}}}$" if a.isdigit() else a for a in formula)


def carbon_lines(n):
    """(shift, height from 0 to 1, number of hydrogen atoms) for each carbon line."""
    mine = [(float(r["shift"]), {"C": 0, "CH": 1, "CH2": 2, "CH3": 3}[r["kind"]]) for r in SIGNALS if r["file"] == str(n) and r["witness"] == "carbon"]
    high = [(float(r["shift"]), float(r["height"])) for r in LINES if r["file"] == str(n) and r["witness"] == "carbon" and r["list"] == "line"]
    if not high:
        return [(at, 0.9 if k else 0.45, k) for at, k in mine]
    most = max(h for _, h in high)
    return [(at, max(h for s, h in high if abs(s - at) == min(abs(q - at) for q, _ in high)) / most, k) for at, k in mine]


def comb(at, steps, atoms, mhz):
    """The lines (shift, height) of a comb from its steps, as (7.5, 7.5) for a triplet."""
    lines = [(0.0, 1.0)]
    for j in steps:
        lines = [(p + s * j / 2, h / 2) for p, h in lines for s in (-1, 1)]
    return [(at + p / mhz, h * atoms) for p, h in lines]


def proton_signals(n):
    """For each proton signal: its letter, its middle, its lines (shift, height), and whether it gets a slip of its own."""
    out = []
    mine = [r for r in SIGNALS if r["file"] == str(n) and r["witness"] == "proton"]
    mhz = float(mine[0]["mhz"])
    ends = [[float(v) for v in r["shift"].split(" to ")] for r in mine]
    found = [(float(r["shift"]), float(r["height"])) for r in LINES if r["file"] == str(n) and r["witness"] == "proton" and r["list"] == "line"]
    if found:
        share = [[] for _ in mine]
        for s, h in found:
            away = [max(min(e) - s, s - max(e), 0) for e in ends]
            share[away.index(min(away))].append((s, h))
        for r, e, q in zip(mine, ends, share, strict=True):
            spread = (max(q)[0] - min(q)[0]) * mhz if q else 0
            out.append((r["letter"], sum(e) / len(e), q or [(e[0], max(h for _, h in found))], 3 < spread < 75))
        return out, mhz
    for r, e in zip(mine, ends, strict=True):
        atoms = float(r["atoms"])
        kind, steps = r["kind"], [float(v) for v in r["steps_hz"].split()]
        if kind in ("s", "br s"):
            out.append((r["letter"], e[0], [(e[0], atoms if kind == "s" else atoms * 0.35)], False))
        elif kind == "m":                                                  # only its two ends are known: a flat block
            out.append((r["letter"], sum(e) / len(e), [(v, atoms / 12) for v in np.linspace(e[0], e[-1], round(abs(e[0] - e[-1]) / 0.002) + 1)], False))
        else:
            js = [j for w, j in zip(({"dt": "dt", "td": "td", "dd": "dd", "ddd": "ddd", "dq": "dq"}.get(kind) or [kind]), steps, strict=True) for _ in PATTERN.get(w, (1,) * 3)]
            out.append((r["letter"], e[0], comb(e[0], js, atoms, mhz), True))
    return out, mhz


def spread(xs, gap):
    """The places xs from left to right, moved apart until each two are gap apart, as little as possible."""
    groups = [[x, 1, i] for i, x in enumerate(xs)]                          # middle, number, first index
    k = 0
    while k + 1 < len(groups):
        a, b = groups[k], groups[k + 1]
        if b[0] - a[0] < gap * (a[1] + b[1]) / 2:
            m = a[1] + b[1]
            groups[k:k + 2] = [[(a[0] * a[1] + b[0] * b[1]) / m, m, a[2]]]
            k = max(k - 1, 0)
        else:
            k += 1
    return [g[0] + gap * (i - (g[1] - 1) / 2) for g in groups for i in range(g[1])]


def names(c, xs, ys, words, y, gap, colour):
    """Words in a row at the height y, with a thin line from each one to the place (x, y) that it names."""
    for x, q, v, w in zip(xs, spread(xs, gap), ys, words, strict=True):
        c.path([(x, v + 0.05), (x, max(v + 0.05, y - 0.42)), (q, y - 0.2)], color="muted", width=0.4)
        c.text((q, y), STRUT + r"\footnotesize " + w, color=colour)


def carbon_sheet(c, n, box, axis=True):
    """The carbon lines from 220 to 0 ppm. box is (x0, x1, y0, y1) with the row of digits at its top."""
    x0, x1, y0, y1 = box
    s = Sheet(c, (x0, x1, y0, y1 - 0.75), 220, 0, "carbon", (200, 150, 100, 50, 0), "", CARBON, mark=False)
    if axis:
        c.text(((x0 + x1) / 2, y0 - 0.72), STRUT + "shift of the carbon in ppm")
    lines = carbon_lines(n)
    for at, h, _ in lines:
        s.bar(at, max(h, 0.08), width=1.2)
    names(c, [s.x(a) for a, _, _ in lines], [s.y(max(h, 0.08)) for _, h, _ in lines], [str(k) for *_, k in lines], y1 - 0.2, 0.27, CARBON)
    return s


def curve(lines, at, wide):
    """The sum of the lines, each with the width `wide` in ppm at half its height."""
    return sum(h / (1 + ((at - p) / (wide / 2)) ** 2) for p, h in lines)


def ends_of(n):
    """The left and the right end of the proton axis: whole numbers with some room."""
    at = [p for _, _, q, _ in proton_signals(n)[0] for p, _ in q]
    return int(np.ceil(max(at) + 0.3)), max(int(np.floor(min(at) - 0.3)), 0)


def proton_sheet(c, n, box, axis=True, ends=None, slips=1.35):
    """The proton lines, their letters, and above them a slip for each comb. slips is the height of the slips."""
    x0, x1, y0, y1 = box
    signals, mhz = proton_signals(n)
    left, right = ends or ends_of(n)
    top = y1 - slips - 0.7
    step = 1 if left - right <= 11 else 2
    s = Sheet(c, (x0, x1, y0, top), left, right, "proton", [t for t in range(right, left + 1) if t % step == 0], "", PROTON, mark=False)
    if axis:
        c.text(((x0 + x1) / 2, y0 - 0.72), STRUT + "shift of the proton in ppm")
    lines = [q for _, _, a, _ in signals for q in a]
    grid = np.unique(np.concatenate([np.linspace(right, left, 300), *(p + np.linspace(-0.05, 0.05, 25) for p, _ in lines)]))
    grid = grid[(grid >= right) & (grid <= left)][::-1]
    wide = 1.6 / mhz if left - right <= 6 else 2.4 / mhz
    y = curve(lines, grid, wide)
    most = y.max()
    c.path([(s.x(a), s.y(b / most)) for a, b in zip(grid, y, strict=True)], color=PROTON, width=0.8)
    names(c, [s.x(m) for _, m, _, _ in signals], [s.y(max(curve(q, p, wide) for p, _ in q) / most) for _, _, q, _ in signals],
          [a for a, *_ in signals], top + 0.42, 0.27, PROTON)
    combs = [(a, q) for a, _, q, own in signals if own]
    if not combs or not slips:
        return s
    spans = [(max(q)[0] - min(q)[0]) * mhz + 14 for _, q in combs]
    room, gap = x1 - x0 - 1.05, 0.12
    k = min(0.036, (room - gap * (len(combs) - 1)) / sum(spans))                     # centimetres for one Hz
    at, low, high = x0 + 1.05, y1 - slips + 0.05, y1
    for (a, q), span in zip(combs, spans, strict=True):
        w, mid = k * span, (max(q)[0] + min(q)[0]) / 2
        c.rounded_rect(at, low, at + w, high, 0.04, color="light", width=0.5, fill=tint(PROTON, 0.95))
        v = np.linspace(mid + span / 2 / mhz, mid - span / 2 / mhz, 160)
        h = curve(q, v, max(1.0, 0.03 / k) / mhz)
        c.path([(at + w * i / 159, low + 0.06 + (high - low - 0.42) * t / h.max()) for i, t in enumerate(h)], color=PROTON, width=0.8)
        c.text((at + w / 2, high - 0.17), STRUT + r"\footnotesize " + a, color=PROTON)
        at += w + gap
    y = (low + high) / 2 - 0.1
    c.segment((x0 + 0.1, y), (x0 + 0.1 + 20 * k, y), color="ink", width=1.0)
    for e in (0, 20 * k):
        c.segment((x0 + 0.1 + e, y - 0.07), (x0 + 0.1 + e, y + 0.07), color="ink", width=1.0)
    c.text((x0 + 0.1 + 10 * k, y + 0.27), STRUT + r"\footnotesize 20 Hz")
    return s


def head(c, n, x0, x1, y):
    """The first line of a sheet: the number, the formula or the mass, and the solvent."""
    solvents = list(dict.fromkeys(r["solvent"] for r in SIGNALS if r["file"] == str(n)))
    c.rounded_rect(x0, y - 0.26, x1, y + 0.26, 0.06, color=MASS, width=0.7, fill=tint(MASS, 0.88))
    first = tex(FORMULA[n]) if n in FORMULA else "molecular ion " + MASSES[n]
    c.text((x0 + 0.15, y), STRUT + f"\\textbf{{{TITLE.get(n, f'File {n}')}}}", pos="right", gap=0)
    c.text(((x0 + x1) / 2, y), STRUT + first)
    c.text((x1 - 0.15, y), STRUT + ("carbon in CDCl$_3$, proton in DMSO" if len(solvents) > 1 else "in " + tex(solvents[0])), pos="left", gap=0)


def pair(c, one, other, height, ends=None):
    """Two files, one above the other. ends gives both the same proton axis."""
    tall = 2.54 * height
    for k, n in enumerate((one, other)):
        y = tall - 0.32 - k * tall / 2
        head(c, n, 0.1, 13.36, y)
        low = tall / 2 * (1 - k) + 0.98
        carbon_sheet(c, n, (0.35, 5.6, low, y - 0.32))
        proton_sheet(c, n, (6.35, 13.2, low, y - 0.4), ends=ends)


def single(c, n, height):
    """One file: carbon above and proton below, both over the whole width."""
    tall = 2.54 * height
    head(c, n, 0.1, 13.36, tall - 0.32)
    carbon_sheet(c, n, (0.35, 13.1, tall - 3.6, tall - 0.62))
    proton_sheet(c, n, (0.35, 13.1, 1.05, tall - 4.85))


def mapped(c, n, height):
    """One file with its HMBC: carbon and map above, proton below."""
    tall = 2.54 * height
    head(c, n, 0.1, 13.36, tall - 0.32)
    carbon_sheet(c, n, (0.35, 5.9, tall - 3.95, tall - 0.62))
    proton_sheet(c, n, (0.35, 13.1, 1.05, tall - 5.15))
    left, right = ends_of(n)
    spots = [(float(r["proton"]), float(r["partner"])) for r in SPOTS if r["file"] == str(n) and r["map"] == "HMBC" and int(r["height"]) >= LIMIT[n]]
    fx, fy = two(c, (6.75, 12.4, tall - 3.95, tall - 0.75), "HMBC", spots, (left, right), (0, 220), xticks=range(right, left + 1),
                 yticks=(0, 50, 100, 150, 200), xaxis="across: proton, down: carbon, in ppm", r=0.075)
    c.text((6.9, tall - 0.95), STRUT + r"\footnotesize HMBC", pos="right", gap=0, color="#C2410C")
    return fx, fy


def full(c, n, height):
    """A case with all four witnesses: mass and infrared above, carbon and proton below."""
    tall = 2.54 * height
    head(c, n, 0.1, 13.36, tall - 0.32)
    low, high = tall - 3.85, tall - 0.9
    peaks = PEAKS[n]
    left = 100
    s = mass(c, (0.35, 5.1, low, high - 0.3), peaks, left, 250, ticks=(100, 150, 200, 250), axis="", mark=False)
    for at, h in peaks:
        s.name(at, h / 100, str(at), dx=-0.12 if at == 137 else 0.12 if at == 152 else 0)
    c.text((2.72, low - 0.72), STRUT + "$m/z$")
    bands = [(int(b.split()[0]), STRONG[b.split()[1]], 260 if b == "3357 s" else 22) for b in BANDS[n].split(", ")]
    infrared(c, (6.0, 13.2, low, high + 0.15), bands, ticks=(4000, 3000, 2000, 1500, 1000), axis="")
    c.text((9.6, low - 0.72), STRUT + "wavenumber in cm$^{-1}$")
    carbon_sheet(c, n, (0.35, 5.6, 0.98, low - 1.05))
    proton_sheet(c, n, (6.35, 13.2, 0.98, low - 1.1))


def words(c, x, y, text, colour="ink", pos="center", **kw):
    """One line of words on its baseline."""
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, **kw)


def lines(c, x, y, texts, colour="ink", pos="center", step=0.42):
    """Lines of words, the first one at y."""
    for k, t in enumerate(texts):
        words(c, x, y - step * k, t, colour, pos)


def small(c, name, x, y, wide, high=99.0, most=0.5, **kw):
    """The skeletal formula of a record with the middle of the whole drawing at (x, y), as large as the room allows."""
    mol = molecules.structure(f"structures/{name}.yaml")
    at = np.asarray(mol.xy, float)
    mid = (at.min(axis=0) + at.max(axis=0)) / 2
    put = lambda px, py, bond: molecules.skeletal(c, mol, at=tuple(np.array([px, py]) + bond * (at[0] - mid)), bond=bond, **kw)
    for bond in np.arange(most, 0.2, -0.02):
        n = len(c.items)
        try:
            a, b, p, q = put(x, y, bond).box
        except ValueError:
            break
        del c.items[n:]
        if p - a <= wide and q - b <= high:
            return put(2 * x - (a + p) / 2, 2 * y - (b + q) / 2, bond)
    del c.items[n:]
    raise ValueError(f"{name} does not fit in {wide} cm")


def hexagon(c, x, y, r, groups, colour="ink"):
    """A ring of benzene with a corner at the top. groups is {place from 0, clockwise from the top: (letter, colour)}."""
    at = [(x + r * np.sin(np.pi * k / 3), y + r * np.cos(np.pi * k / 3)) for k in range(6)]
    c.polygon(at, color=colour, width=0.8)
    for k in (0, 2, 4):
        p, q = at[k], at[k + 1]
        inner = [(x + 0.8 * (u - x), y + 0.8 * (v - y)) for u, v in (p, q)]
        inner = [(m[0] + 0.12 * (n[0] - m[0]), m[1] + 0.12 * (n[1] - m[1])) for m, n in (inner, inner[::-1])]
        c.segment(*inner, color=colour, width=0.8)
    for k, (letter, ink) in groups.items():
        u, v = np.sin(np.pi * k / 3), np.cos(np.pi * k / 3)
        c.segment(at[k], (x + 1.4 * r * u, y + 1.4 * r * v), color=colour, width=0.8)
        c.circle((x + (1.4 * r + 0.15) * u, y + (1.4 * r + 0.15) * v), 0.15, color=ink, fill=tint(ink, 0.8), width=0.8)
        c.text((x + (1.4 * r + 0.15) * u, y + (1.4 * r + 0.15) * v), r"\scriptsize " + letter, color=ink)


def answers(c, cards, x0, x1, y1, w_h, across):
    """Cards with a number and a structure, in rows of `across`. cards are pairs (words, record)."""
    w, h = w_h
    for k, (n, name) in enumerate(cards):
        x, y = x0 + (k % across + 0.5) * (x1 - x0) / across, y1 - (k // across + 0.5) * h
        c.rounded_rect(x - w / 2 + 0.05, y - h / 2 + 0.05, x + w / 2 - 0.05, y + h / 2 - 0.05, 0.08, color=GREY, width=0.7, fill="white")
        c.text((x - w / 2 + 0.16, y + h / 2 - 0.27), STRUT + r"\textbf{" + n + "}", pos="right", gap=0, color=MASS)
        small(c, name, x, y - 0.14, w - 0.45, h - 0.6)


__all__ = ["CARBON", "FULL", "GREY", "MASS", "MASSES", "PROTON", "STRUT", "answers", "carbon_lines", "carbon_sheet", "comb", "curve", "full", "head",
           "hexagon", "lines", "mapped", "names", "pair", "proton_sheet",
           "proton_signals", "rows", "single", "small", "spread", "tex", "tint", "words"]
