"""Calculate the data set clouds-of-three and check its numbers.

Nobody has measured the whole cloud of a single molecule in the gas at this detail, so there is no source to fetch. The
program solves the equations of the electrons with the free program PySCF, at the measured distances of the nuclei. It does
this with two methods, and the difference of the two is written down for the point in the middle of each bond.

usage:
  python3 -I fetch.py DIR       calculate the tables again with PySCF, write them to DIR, and compare
  python3 -I fetch.py --check   check the numbers only, without PySCF and without the network

The checks: each cloud holds 14, 16 or 22 electrons, the two halves of a cloud are equal, and the two methods agree within
5 percent in the middle of the bond.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOHR = 52.9177210544                  # pm
STEP, HALF_Z, HALF_X = 5, 350, 250    # pm, the grid of the cut
FROM_BOHR = (1000 / BOHR) ** 3        # electrons in a cubic bohr, to electrons in a cubic nanometre
BASIS = "aug-cc-pvtz"
METHODS = ("b3lyp", "pbe")            # the tables are from the first one
# the nuclei on the line (symbol, place in pm), the electrons, the single electrons. Distances: data/P1/bond-lengths-18
MOLECULES = {"n2": ([("N", -54.9), ("N", 54.9)], 14, 0),
             "o2": ([("O", -60.4), ("O", 60.4)], 16, 2),
             "co2": ([("O", -116.2), ("C", 0.0), ("O", 116.2)], 22, 0)}

faults = []


def table(folder, name):
    with open(os.path.join(folder, f"{name}-cloud.csv"), encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def check(folder):
    with open(os.path.join(folder, "totals.csv"), encoding="utf-8") as f:
        totals = {r["molecule"]: r for r in csv.DictReader(f)}
    for name, (nuclei, electrons, _) in MOLECULES.items():
        rows, total = table(folder, name), totals[name]
        near(f"the points of {name}", len(rows), (2 * HALF_Z // STEP + 1) * (HALF_X // STEP + 1), 0)
        at = {(r["z_pm"], r["x_pm"]): r["cloud_e_per_nm3"] for r in rows}
        for (z, x), v in at.items():
            near(f"the two halves of {name} at {z:g}, {x:g} pm", v, at[-z, x], 0.01 + 0.002 * v)
        # The cloud is steep at the nuclei, so the sum over the grid leaves out the balls of 40 pm around them.
        held = 0.0
        for (z, x), v in at.items():
            ring = math.pi * ((x + STEP / 2) ** 2 - max(x - STEP / 2, 0) ** 2) * STEP * 1e-9      # nm3
            if min(math.hypot(x, z - p) for _, p in nuclei) > 40:
                held += ring * v
        near(f"the electrons of {name}", float(total["electrons"]), electrons, 0.002)
        near(f"the electrons of {name} outside the balls", held, float(total["outside_40_pm"]), 0.3)
        first, second = float(total["middle_e_per_nm3"]), float(total["middle_pbe"])
        near(f"the middle of the bond in {name} with two methods", second, first, 0.05 * first)
        print(f"{name}: {len(rows)} points, {held:.2f} electrons farther than 40 pm from all nuclei, "
              f"{first:.0f} electrons in a cubic nanometre in the middle of the bond ({second:.0f} with the second method)")


def calculate(out):
    import numpy as np
    from pyscf import dft, gto

    os.makedirs(out, exist_ok=True)
    totals = []
    for name, (nuclei, electrons, single) in MOLECULES.items():
        mol = gto.M(atom=[[a, (0, 0, z / BOHR)] for a, z in nuclei], unit="Bohr", basis=BASIS, spin=single, verbose=0)
        assert mol.nelectron == electrons
        middle = (nuclei[0][1] + nuclei[1][1]) / 2 / BOHR
        row = [name]
        for method in METHODS:
            field = dft.UKS(mol) if single else dft.RKS(mol)
            field.xc = method
            field.kernel()
            assert field.converged
            matrix = field.make_rdm1()
            matrix = matrix[0] + matrix[1] if single else matrix

            def density(points, matrix=matrix, mol=mol):
                waves = mol.eval_gto("GTOval_sph", points)
                return np.maximum(((waves @ matrix) * waves).sum(axis=1), 0)

            between = float(density(np.array([(0, 0, middle)]))[0]) * FROM_BOHR
            if method != METHODS[0]:
                row.append(between)
                continue
            grid = [(z, x) for x in range(0, HALF_X + 1, STEP) for z in range(-HALF_Z, HALF_Z + 1, STEP)]
            cloud = density(np.array([(x / BOHR, 0, z / BOHR) for z, x in grid])) * FROM_BOHR
            every = density(field.grids.coords) * field.grids.weights
            far = np.min([np.linalg.norm(field.grids.coords - p, axis=1) for p in mol.atom_coords()], axis=0) * BOHR > 40
            row += [every.sum(), every[far].sum(), between]
            with open(os.path.join(out, f"{name}-cloud.csv"), "w", encoding="utf-8") as f:
                f.write("z_pm,x_pm,cloud_e_per_nm3\n")
                for (z, x), v in zip(grid, cloud, strict=True):
                    f.write(f"{z},{x},{v:.4g}\n")
        totals.append(row)
        print(row, flush=True)
    with open(os.path.join(out, "totals.csv"), "w", encoding="utf-8") as f:
        f.write("molecule,electrons,outside_40_pm,middle_e_per_nm3,middle_pbe\n")
        for name, electrons, far, first, second in totals:
            f.write(f"{name},{electrons:.4f},{far:.3f},{first:.1f},{second:.1f}\n")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    here = os.path.join(HERE, "extract")
    if args[0] != "--check":
        calculate(args[0])
        check(args[0])
        if os.path.exists(os.path.join(here, "totals.csv")):
            for name in MOLECULES:
                for new, old in zip(table(args[0], name), table(here, name), strict=True):
                    near(f"{name} at {old['z_pm']:g}, {old['x_pm']:g} pm", new["cloud_e_per_nm3"], old["cloud_e_per_nm3"],
                         0.02 + 0.002 * old["cloud_e_per_nm3"])
    if os.path.exists(os.path.join(here, "totals.csv")):
        check(here)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
