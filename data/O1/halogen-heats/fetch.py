#!/usr/bin/env python3
"""The heats of the turning steps of a radical chain with a halogen, for O1, Chapter 12.

usage:
  python3 -I fetch.py DIR       write the list of the WebBook pages to DIR, then check. The pages are read in a browser
  python3 -I fetch.py --check   compute the steps again and compare them with extract/, without the network
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KCAL = 4.184
HALOGENS = {"fluorine": ("F", "hydrogen fluoride", "fluoromethane"), "chlorine": ("Cl", "hydrogen chloride", "chloromethane"),
            "bromine": ("Br", "hydrogen bromide", "bromomethane"), "iodine": ("I", "hydrogen iodide", "iodomethane")}
ETHYL = {"hydrogen chloride": ("Cl", "chloroethane"), "hydrogen bromide": ("Br", "bromoethane"), "hydrogen iodide": ("I", "iodoethane")}
faults = []


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def same(name, got, want):
    if got != want:
        faults.append(name)
        print(f"fault: {name}: computed {got}, in the table {want}")
    else:
        print(name, *got)


def check():
    heat = {r["gas"]: float(r["heat_kj_per_mol"]) for r in table("heats")}
    bond = {r["bond"]: float(r["energy_kj_per_mol"]) for r in table("bonds")}
    bond = {k: v if k.startswith("H-") else round(v) for k, v in bond.items()}
    hydrogen = KCAL * float(table("atoms")[0]["heat_kcal_per_mol"])
    for r in table("bonds"):
        same("bond " + r["bond"], [round(KCAL * float(r["energy_kcal_per_mol"]), 1)], [float(r["energy_kj_per_mol"])])
    for r in table("steps"):
        x, acid, methyl = HALOGENS[r["halogen"]]
        whole = heat[methyl] + heat[acid] - heat["methane"] - heat[r["halogen"]]
        one, pair = bond["CH3-H"] - bond["H-" + x], 2 * (bond["H-" + x] + heat[acid] - hydrogen) - heat[r["halogen"]]
        want = [int(r[k]) for k in ("first_step_kj", "second_step_kj", "whole_kj", "bond_x_x_kj", "bond_c_x_kj")]
        same(r["halogen"], [round(v) for v in (one, whole - one, whole, pair, pair - (whole - one))], want)
    for r in table("additions"):
        x, ethyl = ETHYL[r["partner"]]
        whole, two = heat[ethyl] - heat["ethene"] - heat[r["partner"]], bond["H-" + x] - bond["CH3CH2-H"]
        same(r["partner"], [round(v) for v in (whole - two, two, whole)], [int(r[k]) for k in ("first_step_kj", "second_step_kj", "whole_kj")])


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        os.makedirs(args[0], exist_ok=True)
        with open(os.path.join(args[0], "pages.txt"), "w", encoding="utf-8") as f:
            f.writelines(f"https://webbook.nist.gov/cgi/cbook.cgi?ID={r['webbook_id']}&Units=SI&Mask=1\n" for r in table("heats") if r["webbook_id"])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
