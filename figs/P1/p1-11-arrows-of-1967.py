"""P1, Chapter 11, fig:sha-arrows-of-1967. Forty dipole moments of 1967: two families with F and Cl, and three columns."""

import csv
import math
from pathlib import Path

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

with open(Path(__file__).resolve().parents[2] / "data" / "P1" / "dipoles-1967" / "extract" / "dipoles.csv", encoding="utf-8") as _f:
    ROWS = {r["formula"]: r for r in csv.DictReader(_f)}
MU = {name: float(r["dipole_D"]) for name, r in ROWS.items()}
SHARE = {"S": 0, "A": 0.01, "B": 0.02, "C": 0.05, "D": 0.10}


def range_of(name):
    """The plus and minus of the letter, in debye: a share of the value from 1 D on, and a fixed step below."""
    return SHARE[ROWS[name]["quality"]] * max(1.0, MU[name])


EQUAL = [1, 2 / math.sqrt(3), 1, 0]                          # one to four equal arrows to the corners of a tetrahedron
FAMILY = {"F": ["CH3F", "CH2F2", "CHF3", "CF4"], "Cl": ["CH3Cl", "CH2Cl2", "CHCl3", "CCl4"]}
PART = {x: [MU[m] / MU[row[0]] for m in row] for x, row in FAMILY.items()}

# The numbers of the text.
assert len(ROWS) == 40 and sum(r["quality"] == "S" for r in ROWS.values()) == 8
assert [round(100 * a / b) for a, b in zip(PART["F"][1:3], EQUAL[1:3])] == [92, 89]
assert [round(100 * a / b) for a, b in zip(PART["Cl"][1:3], EQUAL[1:3])] == [74, 54]
assert [round(MU["CH3F"] * e, 2) for e in EQUAL] == [1.85, 2.14, 1.85, 0] and round(MU["CH3Cl"] * EQUAL[1], 2) == 2.16
assert max((range_of(m) / MU[m], m) for m in MU if MU[m])[1] == "SbH3" and round(100 * range_of("SbH3") / MU["SbH3"]) == 42
assert MU["SbH3"] + range_of("SbH3") > MU["AsH3"] - range_of("AsH3")
for _x in FAMILY:
    for _m, _e in zip(FAMILY[_x][1:3], EQUAL[1:3]):
        assert MU[_m] + range_of(_m) < _e * (MU[FAMILY[_x][0]] - range_of(FAMILY[_x][0]))
_CHARGE = 1.08 * 3.33564e-30 / 127.5e-12 / 1.602177e-19      # of an electron, at each end of HCl
assert round(_CHARGE, 3) == 0.176 and round(_CHARGE * 1e6, -3) == 176000
assert max(range_of(m) for m in ("HF", "HCl", "HBr", "HI", "NH3", "PH3", "AsH3", "SbH3", "NF3", "PF3", "AsF3")) < 0.053   # the size of a dot
COLUMNS = ((["HF", "HCl", "HBr", "HI"], "ink", "solid", False), (["NH3", "PH3", "AsH3", "SbH3"], "ink", "dashed", True),
           (["NF3", "PF3", "AsF3"], "accent", "solid", False))


@figure("p1-11-arrows-of-1967", size=(FULL, 2.8), panels=2, kind="graph",
        alt="Two graphs. (a) The dipole moment over that of the molecule with one X, for one to four X on a carbon. Equal arrows "
            "give 1, 1.15, 1 and 0. Fluorine gives 1, 1.06, 0.89 and 0. Chlorine gives 1, 0.86, 0.54 and 0. (b) The dipole moment "
            "against the row of the table. HF to HI falls from 1.82 to 0.44 debye, NH3 to SbH3 from 1.47 to 0.12, and NF3 "
            "to AsF3 rises from 0.24 to 2.59.")
def arrows_of_1967(a, b):
    f = ph.Frame(a, (0.7, 4.3), (0, 1.35), box=(0, 0, 7.0, 5.4))
    f.axes("", r"\mu / \mu_1", "", "", [], [0, 0.5, 1], grid=False)
    for n, name in enumerate((r"\mathrm{CH_3X}", r"\mathrm{CH_2X_2}", r"\mathrm{CHX_3}", r"\mathrm{CX_4}"), 1):
        a.label(f(n, 0), name, pos="below", gap=6)
    a.curve([f(n, y) for n, y in enumerate(EQUAL, 1)], color="ink", width=1.0, dash="dashed")
    for x, colour in (("F", "ink"), ("Cl", "accent")):
        a.curve([f(n, y) for n, y in enumerate(PART[x], 1)], color=colour, width=1.5)
        for n, y in enumerate(PART[x], 1):
            a.point(f(n, y), r=2.7, color=colour)
    a.text(f(2, EQUAL[1]), "equal arrows", pos="above", gap=4)
    a.text(f(2.62, 0.91), "F", pos="below left", gap=2)
    a.text(f(2.5, 0.70), "Cl", pos="below left", color="accent", gap=3)

    g = ph.Frame(b, (1.6, 5.5), (0, 2.9), box=(0, 0, 7.0, 5.4))
    g.axes(r"\text{row}", r"\mu", "", r"\mathrm{D}", [2, 3, 4, 5], [0, 1, 2], grid=False)
    for names, colour, dash, hollow in COLUMNS:
        b.curve([g(row, MU[m]) for row, m in enumerate(names, 2)], color=colour, width=1.3, dash=dash)
        for row, m in enumerate(names, 2):
            b.point(g(row, MU[m]), r=2.6, color=colour, hollow=hollow)
    for (row, y), words, place, colour in (((2, 1.82), r"\mathrm{HF}", "above right", "ink"), ((5, 0.44), r"\mathrm{HI}", "above right", "ink"),
                                           ((2.3, 1.12), r"\mathrm{NH_3}", "below left", "ink"), ((5.02, 0.17), r"\mathrm{SbH_3}", "right", "ink"),
                                           ((2.05, 0.235), r"\mathrm{NF_3}", "right", "accent"), ((4, 2.59), r"\mathrm{AsF_3}", "right", "accent")):
        b.label(g(row, y), words, pos=place, gap=4, color=colour)
