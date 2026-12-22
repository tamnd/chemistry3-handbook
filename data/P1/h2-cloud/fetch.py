"""Calculate the data set h2-cloud and check its numbers.

Nobody measures the cloud of a molecule less the clouds of its atoms, so there is no source to fetch. The program solves
the equations of the two electrons of a hydrogen molecule with the free program PySCF.

usage:
  python3 -I fetch.py DIR       calculate the table again with PySCF, write it to DIR, and compare
  python3 -I fetch.py --check   check the numbers only, without PySCF and without the network

The checks: the cloud of the molecule holds two electrons, the change of the cloud adds up to zero over all space, and the
change is the same on both sides of the molecule.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOHR = 52.9177210544                  # pm
LENGTH = 74.144                       # pm, the bond length of H2 from spectra (Huber and Herzberg, NIST WebBook)
STEP, HALF_Z, HALF_X = 5, 300, 260    # pm, the grid of the cut
FROM_BOHR = (1000 / BOHR) ** 3        # electrons in a cubic bohr, to electrons in a cubic nanometre
BASIS = "aug-cc-pvtz"

faults = []


def table(folder):
    with open(os.path.join(folder, "h2-cloud.csv"), encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def check(folder):
    rows = table(folder)
    at = {(r["z_pm"], r["x_pm"]): r["change_e_per_nm3"] for r in rows}
    held = total = plus = 0.0
    for r in rows:                                               # rings around the line through the nuclei
        x = r["x_pm"]
        ring = math.pi * ((x + STEP / 2) ** 2 - max(x - STEP / 2, 0) ** 2) * STEP * 1e-9      # nm3
        held += ring * r["molecule_e_per_nm3"]
        total += ring * r["change_e_per_nm3"]
        plus += ring * max(r["change_e_per_nm3"], 0)
        near(f"the two sides at {r['z_pm']:g}, {x:g} pm", r["change_e_per_nm3"], at[-r["z_pm"], x], 0.02)
    near("the electrons of the molecule", held, 2, 0.02)
    near("the sum of the change", total, 0, 0.01)
    print(f"{len(rows)} points; the molecule holds {held:.3f} electrons, and {plus:.2f} of them moved when the bond formed")


def calculate(out):
    import numpy as np
    from pyscf import cc, gto, scf

    half = LENGTH / 2 / BOHR
    mol = gto.M(atom=[["H", (0, 0, -half)], ["H", (0, 0, half)]], unit="Bohr", basis=BASIS, verbose=0)
    # for two electrons CCSD has all arrangements of the electrons in the basis
    pair = cc.CCSD(scf.RHF(mol).run()).run()
    one = gto.M(atom="H", spin=1, basis=BASIS, verbose=0)
    atom = scf.UHF(one).run()
    print(f"energy of the bond: {(2 * atom.e_tot - pair.e_tot) * 2625.4996395:.1f} kJ/mol", flush=True)
    grid = [(z, x) for x in range(0, HALF_X + 1, STEP) for z in range(-HALF_Z, HALF_Z + 1, STEP)]
    points = np.array([(x / BOHR, 0, z / BOHR) for z, x in grid])

    def density(m, matrix, shift=0.0):
        waves = m.eval_gto("GTOval_sph", points + [0, 0, shift])
        return ((waves @ matrix) * waves).sum(axis=1) * FROM_BOHR

    molecule = density(mol, pair.make_rdm1(ao_repr=True))
    single = sum(atom.make_rdm1())
    free = density(one, single, half) + density(one, single, -half)
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "h2-cloud.csv"), "w", encoding="utf-8") as f:
        f.write("z_pm,x_pm,molecule_e_per_nm3,change_e_per_nm3\n")
        for (z, x), a, b in zip(grid, molecule, free):
            f.write(f"{z},{x},{a:.2f},{a - b:.2f}\n")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    here = os.path.join(HERE, "extract")
    if args[0] != "--check":
        calculate(args[0])
        check(args[0])
        if os.path.exists(here):
            for new, old in zip(table(args[0]), table(here), strict=True):
                near(f"the change at {old['z_pm']:g}, {old['x_pm']:g} pm", new["change_e_per_nm3"], old["change_e_per_nm3"], 0.05)
    if os.path.exists(here):
        check(here)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
