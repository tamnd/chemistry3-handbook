"""Q1, How to use this book, fig:q1-units-ruler. One line of energies in electronvolts, hartrees and kilojoules per mole.

Each mark is computed from a data folder or a constant of nature, and each of them stands in a chapter."""

import csv
import math
from pathlib import Path

from _q1_00 import GREY, KINETIC, PLUS, POTENTIAL, SQUARE, STRUT, page

from chb.figlib import FULL, figure

DATA = Path(__file__).resolve().parents[2] / "data" / "Q1"
EV, KJ, CM, KT, PLANCK = 27.211386, 96.485332, 1.239841984e-4, 8.617333e-5, 4.135667696e-15


def read(path):
    with open(DATA / path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


turn = float(read("co-lines/extract/co-lines.csv")[0]["frequency_mhz"]) * 1e6 * PLANCK
h2 = next(r for r in read("diatomic-constants/extract/constants.csv") if r["formula"] == "H2")
shake = (float(h2["we"]) - 2 * float(h2["wexe"])) * CM
helium = next(r for r in read("atoms-hf/extract/atoms.csv") if r["atom"] == "He")
missing = (float(helium["one_determinant_hartree"]) - float(helium["measured_hartree"])) * EV
one = float(read("atoms-hf/extract/ionization.csv")[0]["energy_ev"])
both = -float(helium["measured_hartree"]) * EV
assert [round(v, 3) for v in (1e3 * turn, shake, missing, one)] == [0.477, 0.516, 1.136, 13.598] and round(both, 1) == 79.0 and round(298.15 * KT * 1e3, 1) == 25.7
# (value in eV, two lines, colour, height of the words, shift of the words)
MARKS = [(turn, ("one step in the", "turning of CO"), POTENTIAL, 1, 0), (298.15 * KT, ("the warmth", "of a room"), GREY, 1, -0.4), (shake, (r"H\textsubscript{2} shakes", "one step more"), PLUS, 1, -0.5),
         (missing, ("what one orbital", "misses in He"), KINETIC, 2, -0.75), (4.478, ("the bond", r"of H\textsubscript{2}"), SQUARE, 2, 0.35), (one, ("the electron", "of H leaves"), PLUS, 1, 0.45), (both, ("both leave", "helium"), GREY, 2, 0.1)]
LO, HI, X0, X1 = -4, 2.2, 0.75, 13.1


def at(ev):
    return X0 + (math.log10(ev) - LO) / (HI - LO) * (X1 - X0)


@figure("q1-00-units-ruler", size=(FULL, 2.45), kind="map",
        alt="A ruler of energies in steps of ten, with three scales: from 0.0001 to 100 electronvolts, from 0.00001 to 1 hartree, and from 0.01 to 10000 kilojoules per mole. Marks: one step in the turning of carbon monoxide at 0.00048 eV; "
            "the warmth of a room at 0.026 eV; one step in the shaking of hydrogen at 0.52 eV; what one orbital misses in helium at 1.1 eV; a coloured band for visible light from 1.8 to 3.1 eV; the bond of hydrogen at 4.5 eV; "
            "the electron of hydrogen leaves at 13.6 eV; both electrons leave helium at 79 eV.")
def ruler(c):
    page(c, FULL, 2.45)
    base = 2.55
    for i, (unit, factor, first, last, ink) in enumerate((("eV", 1, -4, 2, "ink"), (r"$E_\mathrm{h}$", EV, -5, 0, SQUARE), ("kJ/mol", 1 / KJ, -2, 4, POTENTIAL))):
        y = base - 0.92 * i
        c.segment((X0, y), (X1, y), color=ink, width=1.0)
        for n in range(first, last + 1):
            c.segment((at(factor * 10.0**n), y), (at(factor * 10.0**n), y - 0.14), color=ink, width=1.0)
            words = {-2: "0.01", -1: "0.1", 0: "1", 1: "10", 2: "100", 3: "1000", 4: r"10\,000"}.get(n, rf"$10^{{{n}}}$")
            c.text((at(factor * 10.0**n), y - 0.36), STRUT + words, size="footnotesize", color=ink, gap=0)
            for m in range(2, 10):
                if X0 <= at(factor * m * 10.0**n) <= X1:
                    c.segment((at(factor * m * 10.0**n), y), (at(factor * m * 10.0**n), y - 0.07), color=ink, width=0.5)
        c.text((X0 - 0.08, y + 0.03), STRUT + unit, size="small", color=ink, pos="left", gap=0)
    # visible light, 700 to 400 nm
    a, b = (1239.84 / 700, 1239.84 / 400)
    rain = ("#D32F2F", "#F57C00", "#FBC02D", "#43A047", "#1E88E5", "#5E35B1")
    for i, col in enumerate(rain):
        u, v = at(a) + (at(b) - at(a)) * i / 6, at(a) + (at(b) - at(a)) * (i + 1) / 6
        c.polygon([(u, base), (v, base), (v, base + 0.3), (u, base + 0.3)], fill=col, color=None)
    for ev, words, ink, row, shift in MARKS:
        x, y = at(ev), base + (1.45 if row == 1 else 2.65)
        c.path([(x, base), (x, base + 0.95 if row == 1 else y - 0.5), (x + shift * 0.6, y - 0.42)], color=ink, width=0.8)
        c.point((x, base), color=ink, r=2.2)
        for k, w in enumerate(words):
            c.text((x + shift, y + 0.2 - 0.4 * k), STRUT + w, size="small", color=ink, gap=0)
