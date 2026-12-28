#!/usr/bin/env python3
"""Fifty complexes of metals, counted in two ways: with neutral pieces (covalent count) and with ions (ionic count).

usage:
  python3 -I fetch.py            count in both ways and compare with extract/ (--check does the same)
  python3 -I fetch.py --write    the same, and write the files of extract/

First way: the group number of the metal, plus what each neighbour gives when each bond is cut into equal halves, plus one for each bond to
another metal, minus the charge.
Second way: the neighbours go away with their charges. What is left is the oxidation number of the metal. Its d electrons are the group
number minus the oxidation number. Then each neighbour brings its pairs, and each bond to another metal brings one electron.
The program needs no network and no other package.
"""

import csv
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# neighbour: electrons as a neutral piece, charge as an ion, electrons as an ion, places round the metal
GIVES = {
    "CO": (2, 0, 2, 1), "CO bridge": (1, 0, 1, 1), "phosphine": (2, 0, 2, 1), "NH3": (2, 0, 2, 1), "H2O": (2, 0, 2, 1), "ether": (2, 0, 2, 1),
    "ring N": (2, 0, 2, 1), "N-heterocyclic carbene": (2, 0, 2, 1), "H2": (2, 0, 2, 1), "ethene": (2, 0, 2, 1), "benzene": (6, 0, 6, 3),
    "Fischer carbene": (2, 0, 2, 1), "benzylidene": (2, 0, 2, 1), "Schrock carbene": (2, -2, 4, 1),
    "H": (1, -1, 2, 1), "F": (1, -1, 2, 1), "Cl": (1, -1, 2, 1), "I": (1, -1, 2, 1), "CH3": (1, -1, 2, 1), "eta1-Cp": (1, -1, 2, 1),
    "Cp": (5, -1, 6, 3), "corrin": (7, -1, 8, 4),
}
GROUP = {"Ti": 4, "Zr": 4, "V": 5, "Ta": 5, "Cr": 6, "Mo": 6, "W": 6, "Mn": 7, "Re": 7, "Fe": 8, "Ru": 8, "Os": 8, "Co": 9, "Rh": 9, "Ir": 9, "Ni": 10, "Pd": 10,
         "Pt": 10, "Cu": 11}
# number, where the reader meets it first, formula, metal, neighbours of one metal, bonds to other metals, charge, reason if it is not 18
LIST = """
1|row|V(CO)6|V|6 CO|0|0|crowded
2|row|Cr(CO)6|Cr|6 CO|0|0|
3|row|Mn2(CO)10|Mn|5 CO|1|0|
4|row|Fe(CO)5|Fe|5 CO|0|0|
5|row|Co2(CO)8|Co|3 CO, 2 CO bridge|1|0|
6|row|Ni(CO)4|Ni|4 CO|0|0|
7|text|CpMn(CO)3|Mn|1 Cp, 3 CO|0|0|
8|text|[Cp2Co]+|Co|2 Cp|0|1|
9|text|IrCl(CO)(PPh3)2|Ir|1 Cl, 1 CO, 2 phosphine|0|0|square
10|text|Os3(CO)12|Os|4 CO|2|0|
11|forty|[Ti(CO)6]2-|Ti|6 CO|0|-2|
12|forty|[V(CO)6]-|V|6 CO|0|-1|
13|forty|[Mn(CO)6]+|Mn|6 CO|0|1|
14|forty|[Fe(CO)6]2+|Fe|6 CO|0|2|
15|forty|[Fe(CO)4]2-|Fe|4 CO|0|-2|
16|forty|[Co(CO)4]-|Co|4 CO|0|-1|
17|forty|HMn(CO)5|Mn|1 H, 5 CO|0|0|
18|forty|CH3Mn(CO)5|Mn|1 CH3, 5 CO|0|0|
19|forty|Cp2Fe|Fe|2 Cp|0|0|
20|forty|Cp2Ru|Ru|2 Cp|0|0|
21|forty|(C6H6)2Cr|Cr|2 benzene|0|0|
22|forty|(C6H6)Cr(CO)3|Cr|1 benzene, 3 CO|0|0|
23|forty|CpMo(CO)3CH3|Mo|1 Cp, 3 CO, 1 CH3|0|0|
24|forty|(eta5-Cp)(eta1-Cp)Fe(CO)2|Fe|1 Cp, 1 eta1-Cp, 2 CO|0|0|
25|forty|IrH2Cl(CO)(PPh3)2|Ir|2 H, 1 Cl, 1 CO, 2 phosphine|0|0|
26|forty|[ReH9]2-|Re|9 H|0|-2|
27|forty|(CO)5Cr=C(OCH3)C6H5|Cr|5 CO, 1 Fischer carbene|0|0|
28|forty|Cp2Ta(CH3)(CH2)|Ta|2 Cp, 1 CH3, 1 Schrock carbene|0|0|
29|forty|W(CO)3(P(C3H7)3)2(H2)|W|3 CO, 2 phosphine, 1 H2|0|0|
30|forty|HRh(CO)(PPh3)3|Rh|1 H, 1 CO, 3 phosphine|0|0|
31|forty|centre of methylcobalamin, 1+|Co|1 corrin, 1 ring N, 1 CH3|0|1|
32|forty|[Co(NH3)6]3+|Co|6 NH3|0|3|
33|forty|[CoF6]3-|Co|6 F|0|-3|
34|forty|[PtCl3(C2H4)]-|Pt|3 Cl, 1 ethene|0|-1|square
35|forty|RhCl(PPh3)3|Rh|1 Cl, 3 phosphine|0|0|square
36|forty|[Rh(CO)2I2]-|Rh|2 CO, 2 I|0|-1|square
37|forty|W(CO)3(P(C6H11)3)2|W|3 CO, 2 phosphine|0|0|crowded
38|forty|Cp2ZrCl2|Zr|2 Cp, 2 Cl|0|0|few d electrons
39|forty|RuCl2(CHC6H5)(P(C6H11)3)2|Ru|2 Cl, 1 benzylidene, 2 phosphine|0|0|crowded
40|forty|RuCl2(CHC6H5)(NHC)(P(C6H11)3)|Ru|2 Cl, 1 benzylidene, 1 N-heterocyclic carbene, 1 phosphine|0|0|crowded
41|forty|[Cp2Fe]+|Fe|2 Cp|0|1|one electron gone
42|forty|Cp2Co|Co|2 Cp|0|0|weak
43|forty|Cp2Ni|Ni|2 Cp|0|0|weak
44|forty|[Ni(H2O)6]2+|Ni|6 H2O|0|2|weak
45|forty|[Cr(NH3)6]3+|Cr|6 NH3|0|3|weak
46|forty|[Cu(H2O)6]2+|Cu|6 H2O|0|2|weak
47|forty|[TiF6]2-|Ti|6 F|0|-2|few d electrons
48|forty|Pd(P(C4H9)3)2|Pd|2 phosphine|0|0|crowded
49|forty|[Cp2ZrCH3]+|Zr|2 Cp, 1 CH3|0|1|few d electrons
50|forty|W(CH3)6|W|6 CH3|0|0|few d electrons
"""
# molecules with more than one metal: electrons without the bonds between metals
CLUSTERS = [("Mn2(CO)10", "Mn", 2, 10, 1), ("Fe2(CO)9", "Fe", 2, 9, 1), ("Co2(CO)8", "Co", 2, 8, 1), ("Os3(CO)12", "Os", 3, 12, 3),
            ("Rh4(CO)12", "Rh", 4, 12, 6), ("Rh6(CO)16", "Rh", 6, 16, 12)]


def count(line):
    number, where, formula, metal, neighbours, bonds, charge, why = line.split("|")
    bonds, charge, group = int(bonds), int(charge), GROUP[metal]
    near = [(int(p.split(" ", 1)[0]), GIVES[p.split(" ", 1)[1]]) for p in neighbours.split(", ")]
    pieces = sum(n * g[0] for n, g in near)
    first = group + pieces + bonds - charge
    oxidation = charge - sum(n * g[1] for n, g in near)
    d = group - oxidation
    pairs = sum(n * g[2] for n, g in near)
    second = d + pairs + bonds
    if first != second:
        raise SystemExit(f"{formula}: {first} and {second}")
    if (first == 18) != (why == ""):
        raise SystemExit(f"{formula}: the reason does not fit the total {first}")
    return [number, where, formula, metal, group, neighbours, pieces, bonds, charge, first, oxidation, d, pairs, second, why]


def tables():
    head = ["number", "place", "formula", "metal", "group", "neighbours_of_one_metal", "given_as_neutral_pieces", "bonds_to_metals", "charge",
            "total_covalent", "oxidation_number", "d_electrons", "given_as_ions", "total_ionic", "why_not_18"]
    rows = [count(x) for x in LIST.strip().splitlines()]
    clusters = []
    for formula, metal, n, co, seen in CLUSTERS:
        e = n * GROUP[metal] + 2 * co
        clusters.append([formula, n, e, 18 * n, (18 * n - e) // 2, seen])
    return {"complexes.csv": [head] + rows, "clusters.csv": [["formula", "metals", "electrons_without_metal_bonds", "eighteen_times_metals", "bonds_by_the_sum",
                                                               "edges_of_the_shape"]] + clusters}


def main():
    bad = 0
    for name, rows in tables().items():
        text = io.StringIO()
        csv.writer(text, lineterminator="\n").writerows(rows)
        path = os.path.join(HERE, "extract", name)
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text.getvalue())
        with open(path, encoding="utf-8") as f:
            if f.read() != text.getvalue():
                print(f"{name}: not the same as the count")
                bad = 1
    rows = tables()["complexes.csv"][1:]
    totals = sorted({r[9] for r in rows})
    print(len(rows), "complexes:", ", ".join(f"{t} electrons {sum(r[9] == t for r in rows)}" for t in totals))
    return bad


if __name__ == "__main__":
    sys.exit(main())
