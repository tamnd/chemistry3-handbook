"""F7, back matter: the page of tables, printed by a program. No number and no name of a row on it is typed.

    python _f7_99.py write      writes 99-back/02-f7-tables.md anew
    python _f7_99.py            says if the page on the disk is the one that the program prints

f7-99-axes-of-the-groups.py calls same() and stops when the page and the program differ. The tables of characters come from
_f7_groups.py, the counts of vibrations from the places of the atoms, and the key of the plane groups from data/F7/patterns."""

import csv
import math
import sys
from pathlib import Path

from _f7 import functions, group, move, row
from _f7_groups import (AMMONIA, BENZENE, CLASS, FLAT3, GROUP, HEAD, METHANE, OCTAHEDRON, ROWS, STAY, SYM2, TURN, WATER, XYZ, D, act,
                        arrows, chars, det, fall, trace, turn, vibrations)

ROOT = Path(__file__).resolve().parents[2]
PAGE = ROOT / "content" / "F7-symmetry-and-group-theory-in-chemistry" / "99-back" / "02-f7-tables.md"

# In the order of the page: the group, how it stands, and where the text works it out.
STANDS = [
    ("C2v", "The axis $C_2$ is $z$, and a flat molecule lies in the plane $yz$.", "water", "@sec:chr-four-signs"),
    ("C2h", "The axis $C_2$ is $z$, and a flat molecule lies in the plane $xy$.", "trans-1,2-dichloroethene", "@sec:chr-one-more-sign"),
    ("D2h", "The three axes $C_2$ are $x$, $y$ and $z$. The text says in which plane a flat molecule lies.", "ethene", "@sec:chr-d2h"),
    ("C3v", "The axis $C_3$ is $z$, and one mirror holds the axis $x$.", "ammonia", "@sec:chr-right-angles"),
    ("D3", "The axis $C_3$ is $z$, and one axis $C_2$ is $x$.", "a propeller with two like sides", "@sec:apt-same-numbers"),
    ("D3h", "The axis $C_3$ is $z$, and one axis $C_2$ is $x$. One mirror $\\sigma_\\mathrm{v}$ holds both.", "boron trifluoride", "@sec:apt-double"),
    ("D3d", "The axis $C_3$ is $z$, and one axis $C_2$ is $x$. One mirror $\\sigma_\\mathrm{d}$ is the plane $yz$.", "staggered ethane", "@sec:apt-double"),
    ("C4v", "The axis $C_4$ is $z$. The mirrors $\\sigma_\\mathrm{v}$ go through the atoms on $x$ and $y$, and $\\sigma_\\mathrm{d}$ go between them.", "bromine pentafluoride", "@sec:apt-same-numbers"),
    ("D2d", "The axis $S_4$ is $z$. The two axes $C_2'$ are $x$ and $y$, and the mirrors stand between them.", "allene", "@sec:apt-same-numbers"),
    ("D4h", "The axis $C_4$ is $z$. The axes $C_2'$ and the mirrors $\\sigma_\\mathrm{v}$ go through the atoms on $x$ and $y$, and $C_2''$ and $\\sigma_\\mathrm{d}$ go between them.", "xenon tetrafluoride", "@sec:apt-double"),
    ("D6", "The axis $C_6$ is $z$, and one axis $C_2'$ is $x$.", "", "@sec:cmb-d6h"),
    ("D6h", "The axis $C_6$ is $z$. The axes $C_2'$ and the mirrors $\\sigma_\\mathrm{v}$ go through atoms, and $C_2''$ and $\\sigma_\\mathrm{d}$ go through the middles of bonds.", "benzene", "@sec:cmb-d6h"),
    ("Td", "The three axes $S_4$ are $x$, $y$ and $z$. The atoms stand on four corners of a cube.", "methane", "@sec:apt-tetrahedron"),
    ("O", "The three axes $C_4$ are $x$, $y$ and $z$. The axes $C_2'$ go between two of them.", "the turns of a cube", "@sec:apt-octahedron"),
    ("Oh", "The six ligands stand on $x$, $y$ and $z$. The axes $C_2'$ go between two of them.", "sulfur hexafluoride", "@sec:apt-octahedron"),
]
assert {g for g, *_ in STANDS} == set(ROWS) == set(HEAD) and len(STANDS) == 15


def m(tex):
    return f"${tex}$"


def total(found, small=False):
    """A sum of rows in TeX: 2A1 + B2."""
    return m(" + ".join((str(n) if n > 1 else "") + row(r, small) for r, n in found.items()))


def minus(v):
    return str(v).replace("-", "−")


def line(cells):
    return "| " + " | ".join(cells) + " |"


def grid(head, rows, how):
    assert all(len(r) == len(head) == len(how) for r in rows), (head, rows)
    return "\n".join([line(head), line(how), *map(line, rows)])


# ------------------------------------------------------------------------------------------------------------ the character tables


def long_table(g):
    return len(HEAD[g]) > 6


def character_table(g):
    words = functions(g)
    head = [m(group(g))] + [m(move(name, many)) for many, name in HEAD[g]]
    body = [[m(row(r))] + [minus(v) for v in values] for r, values in ROWS[g].items()]
    how = [":--"] + ["--:"] * len(HEAD[g])
    if long_table(g):
        return grid(head, body, how)
    math_of = lambda s: m(s) if s else ""                                                                                  
    return grid([*head, "steps and turns", "squares and products"],
                [[*b, math_of(words[r][0]), math_of(words[r][1])] for b, r in zip(body, ROWS[g])], [*how, ":--", ":--"])


def functions_line(g):
    """For a wide table the functions stand under it."""
    words = functions(g)
    parts = [", ".join(f"{m(words[r][k])} in {m(row(r))}" for r in ROWS[g] if words[r][k]) for k in (0, 1)]
    return f"*Steps and turns:* {parts[0]}.\n\n*Squares and products:* {parts[1]}."


def characters():
    out = []
    for g, stands, like, where in STANDS:
        first = f"**{m(group(g))}**, {len(GROUP[g])} moves" + (f", as in {like}" if like else "") + f". {stands} See {where}."
        out += [first, character_table(g)] + ([functions_line(g)] if long_table(g) else [])
    return "\n\n".join(out)


# -------------------------------------------------------------------------------------------------- what the count says for a molecule


def ring3(r, z, start=0):
    a = math.radians(start)
    return [act(turn(3, k=k), (r * math.cos(a), r * math.sin(a), z)) for k in range(3)]


def both(points):
    return [*points, *[tuple(-v for v in p) for p in points]]


FORMALDEHYDE = [(0, 0, 0), (0, 0, 1.2), (0, 0.94, -0.59), (0, -0.94, -0.59)]
CHLOROFORM = [(0, 0, 0), (0, 0, 1.1), *ring3(1.68, -0.5)]
CARBON_DIOXIDE = [(0, 0, 0), (0, 0, 1.16), (0, 0, -1.16)]
PF5 = [*FLAT3, (0, 0, 1.1), (0, 0, -1.1)]
SQUARE = [(0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0)]
BRF5 = [(0, 0, 0), (0, 0, 1), *[(x, y, -0.1) for x, y, _ in SQUARE[1:]]]
ETHENE = [(0, 0, s * 0.67) for s in (1, -1)] + [(0, t * 0.93, s * 1.23) for s in (1, -1) for t in (1, -1)]
TRANS = both([(0.55, 0.38, 0), (0.5, 1.46, 0), (2.1, -0.4, 0)])
CIS = [(0, s * y, z) for y, z in ((0.66, 0), (1.2, 0.9), (1.65, -1.4)) for s in (1, -1)]
ETHANE = both([(0, 0, 0.77), *ring3(1.02, 1.16, 90)])
ALLENE = [(0, 0, 0), (0, 0, 1.3), (0, 0, -1.3), (0.65, 0.65, 1.9), (-0.65, -0.65, 1.9), (0.65, -0.65, -1.9), (-0.65, 0.65, -1.9)]
TRANS_SQUARE = [(0, 0, 0), (1, 0, 0), (-1, 0, 0), (0, 1.3, 0), (0, -1.3, 0)]
CIS_SQUARE = [(0, 0, 0), (0, 1, 1), (0, -1, 1), (0, 1.3, -1.3), (0, -1.3, -1.3)]

MOLECULES = [
    (r"\ce{H2O}", "C2v", WATER), (r"\ce{H2CO}", "C2v", FORMALDEHYDE), (r"\ce{NH3}", "C3v", AMMONIA), (r"\ce{CHCl3}", "C3v", CHLOROFORM),
    (r"\ce{CO2}", "D2h", CARBON_DIOXIDE), (r"\ce{BF3}", "D3h", FLAT3), (r"\ce{PF5}", "D3h", PF5), (r"\ce{CH4}", "Td", METHANE),
    (r"\ce{SF6}", "Oh", OCTAHEDRON), (r"\ce{XeF4}", "D4h", SQUARE), (r"\ce{BrF5}", "C4v", BRF5), (r"\ce{C2H4}", "D2h", ETHENE),
    ("trans-1,2-dichloroethene", "C2h", TRANS), ("cis-1,2-dichloroethene", "C2v", CIS), ("ethane, staggered", "D3d", ETHANE),
    ("allene", "D2d", ALLENE), (r"\ce{C6H6}", "D6h", BENZENE), (r"trans-$\ce{MA2B2}$, flat", "D2h", TRANS_SQUARE),
    (r"cis-$\ce{MA2B2}$, flat", "C2v", CIS_SQUARE),
]


def named(name):
    return m(name) if name.startswith("\\") else name


def swings(g, atoms):
    if all(abs(x) + abs(y) < 1e-6 for x, y, _ in atoms):                       # on a line: no atom moves in the turn about z
        assert g == "D2h"
        return fall(g, [a - b - c + d for a, b, c, d in zip(arrows(g, atoms), chars(g, XYZ), chars(g, TURN), ROWS[g]["B1g"])])
    found = vibrations(g, atoms)
    assert sum(n * ROWS[g][r][0] for r, n in found.items()) == 3 * len(atoms) - 6
    return found


def lights(g, found, straight=False):
    """How many places in the infrared, in Raman light and in both, and the rows that show in neither."""
    red, raman = fall(g, XYZ), fall(g, SYM2(XYZ))
    a, b, both_ = (sum(n for r, n in found.items() if test(r)) for test in (lambda r: r in red, lambda r: r in raman,
                                                                          lambda r: r in red and r in raman))
    return a - straight, b, both_, {r: n for r, n in found.items() if r not in red and r not in raman}


COUNTED = {}
for _name, _g, _atoms in MOLECULES:
    _found = swings(_g, _atoms)
    COUNTED[_name] = (_found, *lights(_g, _found, _name == r"\ce{CO2}"))
# the milestone of Chapter 9 and the pairs of the chapters 8, 9 and 12
assert COUNTED[r"\ce{CO2}"][1:4] == (2, 1, 0) and COUNTED[r"\ce{SF6}"][1:] == (2, 3, 0, {"T2u": 1}) and COUNTED[r"\ce{C6H6}"][1:4] == (4, 7, 0)
assert COUNTED[r"\ce{C2H4}"][1:] == (5, 6, 0, {"Au": 1}) and COUNTED["allene"][1:4] == (7, 11, 7) and COUNTED[r"\ce{PF5}"][1:4] == (5, 6, 3)
assert COUNTED["cis-1,2-dichloroethene"][1:4] == (10, 12, 10) and COUNTED["trans-1,2-dichloroethene"][1:4] == (6, 6, 0)


def vibrations_table():
    rows = []
    for name, g, _ in MOLECULES:
        found, red, raman, two, silent = COUNTED[name]
        rows.append([named(name), m(group(g)), total(found), str(red), str(raman), str(two), total(silent) if silent else ""])
    return grid(["Molecule", "Group", "Vibrations", "Infrared", "Raman", "In both", "In neither"], rows,
                [":-----------", ":------", ":----------------------", "----------:", "--------:", "--------:", ":----------"])


CORNERS = SQUARE[1:]
STRETCHES = [
    (r"two bonds M-A, trans, flat $\ce{MA2B2}$, along $x$", "D2h", [(1, 0, 0), (-1, 0, 0)]),
    (r"two bonds M-A, cis, flat $\ce{MA2B2}$", "C2v", [(0, 1, 1), (0, -1, 1)]),
    (r"\ce{M(CO)6}", "Oh", OCTAHEDRON[1:]), (r"\ce{M(CO)5L}", "C4v", [(0, 0, 1), *CORNERS]),
    (r"trans-$\ce{M(CO)4L2}$", "D4h", CORNERS),
    (r"cis-$\ce{M(CO)4L2}$", "C2v", [(1, 0, 0), (-1, 0, 0), (0, 1, 1), (0, -1, 1)]),
    (r"fac-$\ce{M(CO)3L3}$", "C3v", ring3(1, 0.7)), (r"mer-$\ce{M(CO)3L3}$", "C2v", [(0, 0, 1), (0, 1, 0), (0, -1, 0)]),
    (r"\ce{Fe(CO)5}", "D3h", PF5[1:]), (r"\ce{Ni(CO)4}", "Td", METHANE[1:]),
]


def stretches_table():
    rows = []
    for name, g, places in STRETCHES:
        found = fall(g, STAY(places))
        red, raman, _, _ = lights(g, found)
        rows.append([named(name), m(group(g)), total(found), str(red), str(raman)])
    assert [r[3:] for r in rows] == [["1", "1"], ["2", "2"], ["1", "2"], ["3", "4"], ["1", "2"], ["4", "4"], ["2", "2"], ["3", "3"], ["2", "3"], ["1", "2"]]
    return grid(["Bonds", "Group", "Rows", "Infrared", "Raman"], rows, [":------------------", ":------", ":----------------", "---------:", "--------:"])


# ------------------------------------------------------------------------------------------------------------------ the orbitals


def F(a):
    """The seven f orbitals: 2 cos 3t + 2 cos 2t + 2 cos t + 1 for a turn by t, and the other sign for a move that changes the hand."""
    s = round(det(a))
    t = math.acos(max(-1.0, min(1.0, (s * trace(a) - 1) / 2)))
    return s * (1 + 2 * sum(math.cos(k * t) for k in (1, 2, 3)))


def sides(g, places):
    """Two clouds on each ligand, across the bond: all three arrows without the one along the bond."""
    stay = chars(g, STAY(places))
    return fall(g, [a * b - a for a, b in zip(stay, chars(g, XYZ))])


def upright(g, places):
    """One p cloud on each atom of a flat ring, along z."""
    z = [next(v for v in (act(c[0], (0, 0, 1))[2],)) for c in CLASS[g]]
    return fall(g, [a * b for a, b in zip(chars(g, STAY(places)), z)])


def orbitals_table():
    ring6, square = BENZENE[:6], CORNERS
    sets = [("s of the middle atom", "Oh", fall("Oh", lambda a: 1)), ("p", "Oh", fall("Oh", XYZ)), ("d", "Oh", fall("Oh", D)), ("f", "Oh", fall("Oh", F))]
    sets += [("d", g, fall(g, D)) for g in ("Td", "D4h", "D3h", "D3", "C2v")]
    sets += [("six ligands, along the bonds", "Oh", fall("Oh", STAY(OCTAHEDRON[1:]))), ("six ligands, twelve side clouds", "Oh", sides("Oh", OCTAHEDRON[1:])),
             ("four ligands, along the bonds", "Td", fall("Td", STAY(METHANE[1:]))), ("four ligands, eight side clouds", "Td", sides("Td", METHANE[1:])),
             (r"1s of the hydrogen atoms in $\ce{H2O}$", "C2v", fall("C2v", STAY(WATER[1:]))),
             (r"1s of the hydrogen atoms in $\ce{NH3}$", "C3v", fall("C3v", STAY(AMMONIA[1:]))),
             (r"1s of the hydrogen atoms in $\ce{CH4}$", "Td", fall("Td", STAY(METHANE[1:]))),
             (r"upright p of the fluorine atoms in $\ce{BF3}$", "D3h", upright("D3h", FLAT3[1:])),
             ("upright p of a square, atoms on $x$ and $y$", "D4h", upright("D4h", square)), ("upright p of benzene", "D6h", upright("D6h", ring6))]
    assert sets[3][2] == {"A2u": 1, "T1u": 1, "T2u": 1} and sets[-1][2] == {"B2g": 1, "E1g": 1, "A2u": 1, "E2u": 1}
    return grid(["Orbitals", "Group", "Rows"], [[a, m(group(g)), total(f, True)] for a, g, f in sets], [":--------------------------", ":-----", ":----------------------"])


# --------------------------------------------------------------------------------------------------------- an octahedron loses moves

TO_D3 = {"E": "E", "C3": "C3", "C2": "C2'"}                                  # the axes C2 of D3 are the axes between two ligands


def lower(r, g):
    """The numbers of a row of Oh for the moves that are left in g, taken apart in the table of g."""
    value = dict(zip((n for _, n in HEAD["Oh"]), ROWS["Oh"][r]))
    if g == "D3":
        return fall(g, [value[TO_D3[n]] for _, n in HEAD[g]])
    place = {tuple(round(v, 3) + 0.0 for line_ in a for v in line_): n for (_, n), c in zip(HEAD["Oh"], CLASS["Oh"]) for a in c}
    return fall(g, [value[place[tuple(round(v, 3) + 0.0 for line_ in c[0] for v in line_)]] for c in CLASS[g]])


def octahedron_table():
    groups = ("O", "Td", "D4h", "C4v", "D3")
    rows = [[m(row(r))] + [total(lower(r, g)) for g in groups] for r in ROWS["Oh"]]
    assert lower("Eg", "D4h") == {"A1g": 1, "B1g": 1} and lower("T2g", "D3") == {"A1": 1, "E": 1} and lower("T1u", "Td") == {"T2": 1}
    return grid([m(group("Oh"))] + [m(group(g)) for g in groups], rows, [":--"] * 6)


# ----------------------------------------------------------------------------------------------------------------- the plane groups


def plane_table():
    with open(ROOT / "data" / "F7" / "patterns" / "extract" / "groups.csv", encoding="utf-8") as f:
        found = list(csv.DictReader(f))
    assert len(found) == 17
    yes = {"yes": "yes", "no": "no"}
    answers = set()
    rows = []
    for r in sorted(found, key=lambda r: int(r["largest_turn"])):
        mirror = yes[r["mirror"]]
        ways = r["mirror_ways"] if r["mirror"] == "yes" else ""
        on = yes[r["centres_on_mirrors"]] if r["mirror"] == "yes" and int(r["largest_turn"]) > 1 else ""
        answers.add((r["largest_turn"], mirror, ways, on, r["glide"]))
        old = "" if r["old_name"] == r["name"] else r["old_name"]
        rows.append([r["name"], old, r["lattice"], r["largest_turn"], mirror, ways, on, yes[r["glide"]]])
    assert len(answers) == 17                                                    # no two of them give the same answers
    return grid(["Name", "Short name", "Lattice", "Largest turn", "A mirror", "Directions of mirrors", "Each centre on a mirror", "A glide that is no mirror"],
                rows, [":------", ":-------", ":-----------", "--------:", ":-------", "-----------:", ":----------", ":-----------"])


# ------------------------------------------------------------------------------------------------------------------------ the page

TEXT = """---
title: Tables
---

A program printed this page from the moves of the groups, and the figures of the volume take their numbers from the same program. So a chapter and this page cannot differ. Look at the axes first and at the numbers after that.

## How the groups stand {{#sec:f7-axes}}

::: figure fig:f7-axes-of-the-groups {{fig=f7-99-axes-of-the-groups width=1}}
How the fifteen groups stand in this volume. The axis $z$ points up, $y$ to the right and $x$ toward you. Each small picture has one body with the moves of its group, and the number counts the moves. The propellers and the cube with its wheels are drawn bodies, and the others are molecules.
:::

**A warning before you compare two books.** Many books put the molecule of water into the plane $xz$. Then $\\mathrm{{B_1}}$ and $\\mathrm{{B_2}}$ change places. The same happens to the rows B of $\\mathrm{{D_{{2h}}}}$, and to $\\mathrm{{B_1}}$ and $\\mathrm{{B_2}}$ of $\\mathrm{{D_{{4h}}}}$ when the axes $C_2'$ go between the atoms. Nothing in the molecule changes. So compare the axes before the names (@prop:chr-axes-first).

## The fifteen character tables {{#sec:f7-fifteen-tables}}

The first number in the head of a column says how many moves the class has. A row with a pair or a set of three has 2 or 3 in the column of $E$. The last two columns say what belongs to a row: a step along an axis, $x$, $y$ or $z$, a turn about an axis, $R_x$, $R_y$ or $R_z$, and the products of two steps. Brackets hold functions that no table can take apart. Under a wide table the functions stand in two lines.

{characters}

What do you do with a molecule on a line? Its groups $\\mathrm{{C_{{\\infty v}}}}$ and $\\mathrm{{D_{{\\infty h}}}}$ have moves without an end, and no mean can be taken by adding them up. Count in $\\mathrm{{C_{{2v}}}}$ or $\\mathrm{{D_{{2h}}}}$, and remember that two rows found there may be one pair (@sec:chr-d2h).

## How to test a table {{#sec:f7-test-a-table}}

If you find a table in another book or on a page of the network, these four tests take five minutes. A table that fails one of them has a misprint.

1. The numbers of moves in the head add up to the order $h$ of the group.
2. There are as many rows as columns. *This is stated in the volume, and checked for the fifteen tables.*
3. The squares of the numbers under $E$ add up to $h$. *This is stated and checked in the same way.*
4. Take two rows. Multiply the two numbers of each column with each other and with the number of moves, and add up. For two different rows the sum is zero, and for a row with itself it is $h$ (@prop:chr-right-angles).

## What the count says for a molecule {{#sec:f7-vibrations}}

The table counts *places* in a spectrum. A pair or a set of three has one place, so it counts once. A place that is allowed may still be too weak to see, and two places may lie too close to be told apart (@sec:wig-close-pair).

{vibrations}

Carbon dioxide is counted in $\\mathrm{{D_{{2h}}}}$. The rows $\\mathrm{{B_{{2u}}}}$ and $\\mathrm{{B_{{3u}}}}$ are one bend, seen from two sides, and it counts once. The atom M stands in the middle of a flat complex, and A lies on the axis $x$ in the trans form.

Often you look at one kind of bond only. Then you count the stretches, and nothing has to be taken away.

{stretches}

In mer-$\\ce{{M(CO)3L3}}$ the three groups CO lie in the plane $yz$. If you put them into the plane $xz$, the row is $\\mathrm{{B_1}}$.

## Orbitals {{#sec:f7-orbitals}}

A small letter stands for orbitals. Only sets with a common row can mix, and symmetry does not say by how much (@prop:cmb-same-row).

{orbitals}

If the square of four atoms stands between the axes, $\\mathrm{{b_{{2u}}}}$ becomes $\\mathrm{{b_{{1u}}}}$.

## When an octahedron loses moves {{#sec:f7-descent}}

Read a line from the left. In the group of a column, the row of $\\mathrm{{O_h}}$ becomes what stands there. Chapter 12 shows how to make such a line yourself (@prop:brk-cross-out-and-take-apart).

{octahedron}

The axis $z$ of $\\mathrm{{D_{{4h}}}}$ and $\\mathrm{{C_{{4v}}}}$ is one of the axes $C_4$ of the octahedron. The main axis of $\\mathrm{{D_3}}$ goes through the middles of two faces.

## The key to the point groups {{#sec:f7-key-point-groups}}

Ask in this order, and stop as soon as you have a name (@prop:knd-questions).

| Question | Answer | Group |
| :--------------------------- | :-------------------------- | :------------- |
| Do all atoms lie on one line? | yes, with two like ends | $\\mathrm{{D_{{\\infty h}}}}$ |
| | yes, with two different ends | $\\mathrm{{C_{{\\infty v}}}}$ |
| Are there two or more axes of order three or higher? | yes, as in a tetrahedron with four like corners | $\\mathrm{{T_d}}$ |
| | yes, as in an octahedron or a cube | $\\mathrm{{O_h}}$ |
| | yes, as in the ball $\\ce{{C60}}$ | $\\mathrm{{I_h}}$ |
| Is there no axis at all? | one mirror | $\\mathrm{{C_s}}$ |
| | one centre | $\\mathrm{{C_i}}$ |
| | neither | $\\mathrm{{C_1}}$ |
| The main axis has the order $n$. Are there half-turn axes across it? | yes, and a mirror across | $\\mathrm{{D}}_{{n\\mathrm h}}$ |
| | yes, no mirror across, but mirrors along | $\\mathrm{{D}}_{{n\\mathrm d}}$ |
| | yes, and no mirror | $\\mathrm{{D}}_n$ |
| No axis across. Which mirrors are there? | one across | $\\mathrm{{C}}_{{n\\mathrm h}}$ |
| | none across, but mirrors along | $\\mathrm{{C}}_{{n\\mathrm v}}$ |
| | none, and an improper axis of order $2n$ | $\\mathrm{{S}}_{{2n}}$ |
| | none | $\\mathrm{{C}}_n$ |

The key leaves out four groups with several axes of order three: $\\mathrm{{T}}$, $\\mathrm{{T_h}}$, $\\mathrm{{O}}$ and $\\mathrm{{I}}$. A thing with one of these four has fewer moves than the tetrahedron, the octahedron or the ball that it looks like.

## The key to the plane groups {{#sec:f7-key-plane-groups}}

Look first for the largest turn, then for mirrors, then for a glide that is no mirror (@sec:wlp-key). Every line has its own set of answers. That there are no more than 17 is *stated* in this volume and not shown.

{plane}

An empty field means that the question makes no sense there.
"""


def printed():
    return TEXT.format(characters=characters(), vibrations=vibrations_table(), stretches=stretches_table(), orbitals=orbitals_table(),
                       octahedron=octahedron_table(), plane=plane_table())


def same():
    """Stops when the page on the disk is not the one that this program prints."""
    assert PAGE.read_text(encoding="utf-8") == printed(), "write the page anew: python figs/F7/_f7_99.py write"
    return True


if __name__ == "__main__":
    if sys.argv[1:] == ["write"]:
        PAGE.parent.mkdir(parents=True, exist_ok=True)
        PAGE.write_text(printed(), encoding="utf-8")
    print("the page of tables: the same as printed" if same() else "")
