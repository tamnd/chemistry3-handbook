"""Calculate the data set bond-clouds and check its numbers.

Nobody has measured the whole cloud of a single molecule in the gas at this detail, so there is no source to fetch. The
program solves the equations of the electrons with the free program PySCF, and it compares the dipole moments with the
measured ones.

usage:
  python3 -I fetch.py DIR       calculate the tables again with PySCF, write them to DIR, and compare
  python3 -I fetch.py --check   check the numbers only, without PySCF and without the network

The checks: each cloud holds 18 or 28 electrons, and the dipole moment that follows from the cloud is close to the one
measured in the gas.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOHR = 52.9177210544                  # pm
STEP, HALF_Z, HALF_X = 5, 400, 300    # pm, the grid of the cut
FROM_BOHR = (1000 / BOHR) ** 3        # electrons in a cubic bohr, to electrons in a cubic nanometre
DEBYE = 2.541746473                   # one elementary charge times one bohr, in debye
METHOD = "b3lyp"
# the two elements, their charges, the measured distance in pm (NIST WebBook), the bases, and the measured dipole moment
MOLECULES = {"hcl": ("H", "Cl", 1, 17, 127.4552, "aug-cc-pvtz", "aug-cc-pvtz", 1.08),
             "nacl": ("Na", "Cl", 11, 17, 236.0795, "cc-pvtz", "aug-cc-pvtz", 9.00)}

faults = []


def table(folder, name):
    with open(os.path.join(folder, f"{name}-cloud.csv"), encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def check(folder):
    for name, (a, b, za, zb, d, _, _, dipole) in MOLECULES.items():
        rows = table(folder, name)
        near(f"the points of {name}", len(rows), (2 * HALF_Z // STEP + 1) * (HALF_X // STEP + 1), 0)
        # The cloud is steep at the nuclei, so the sum over the grid leaves out the balls of 40 pm around them. A ball that
        # is 1 pm larger holds 0.1 (hcl) or 0.24 (nacl) electrons more, and neither grid is finer than that: 0.3 is allowed.
        held = 0.0
        for r in rows:
            x, z = r["x_pm"], r["z_pm"]
            ring = math.pi * ((x + STEP / 2) ** 2 - max(x - STEP / 2, 0) ** 2) * STEP * 1e-9      # nm3
            if min(math.hypot(x, z + d / 2), math.hypot(x, z - d / 2)) > 40:
                held += ring * r["cloud_e_per_nm3"]
        with open(os.path.join(folder, "totals.csv"), encoding="utf-8") as f:
            total = next(r for r in csv.DictReader(f) if r["molecule"] == name)
        near(f"the electrons of {name}", float(total["electrons"]), za + zb, 0.001)
        near(f"the electrons of {name} outside the balls", held, float(total["outside_40_pm"]), 0.3)
        near(f"the dipole moment of {name}", float(total["dipole_debye"]), dipole, 0.12 * dipole)
        print(f"{name}: {len(rows)} points, {held:.2f} electrons farther than 40 pm from both nuclei, "
              f"dipole moment {float(total['dipole_debye']):.2f} D (measured {dipole:.2f} D)")


def calculate(out):
    import numpy as np
    from pyscf import dft, gto

    os.makedirs(out, exist_ok=True)
    totals = []
    for name, (a, b, za, zb, d, basis_a, basis_b, _) in MOLECULES.items():
        half = d / 2 / BOHR
        mol = gto.M(atom=[[a, (0, 0, -half)], [b, (0, 0, half)]], unit="Bohr", basis={a: basis_a, b: basis_b}, verbose=0)
        field = dft.RKS(mol)
        field.xc = METHOD
        field.kernel()
        assert field.converged
        matrix = field.make_rdm1()
        dipole = np.linalg.norm(mol.atom_charges() @ mol.atom_coords() - np.einsum("xij,ji->x", mol.intor("int1e_r"), matrix))

        def density(points, matrix=matrix, mol=mol):
            waves = mol.eval_gto("GTOval_sph", points)
            return np.maximum(((waves @ matrix) * waves).sum(axis=1), 0)

        grid = [(z, x) for x in range(0, HALF_X + 1, STEP) for z in range(-HALF_Z, HALF_Z + 1, STEP)]
        cloud = density(np.array([(x / BOHR, 0, z / BOHR) for z, x in grid])) * FROM_BOHR
        every = density(field.grids.coords) * field.grids.weights
        far = np.min([np.linalg.norm(field.grids.coords - p, axis=1) for p in mol.atom_coords()], axis=0) * BOHR > 40
        totals.append((name, every.sum(), every[far].sum(), dipole * DEBYE))
        print(totals[-1], flush=True)
        with open(os.path.join(out, f"{name}-cloud.csv"), "w", encoding="utf-8") as f:
            f.write("z_pm,x_pm,cloud_e_per_nm3\n")
            for (z, x), v in zip(grid, cloud):
                f.write(f"{z},{x},{v:.4g}\n")
    with open(os.path.join(out, "totals.csv"), "w", encoding="utf-8") as f:
        f.write("molecule,electrons,outside_40_pm,dipole_debye\n")
        for name, electrons, far, dipole in totals:
            f.write(f"{name},{electrons:.4f},{far:.3f},{dipole:.3f}\n")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    here = os.path.join(HERE, "extract")
    if args[0] != "--check":
        calculate(args[0])
        check(args[0])
        if os.path.exists(here):
            for name in MOLECULES:
                for new, old in zip(table(args[0], name), table(here, name), strict=True):
                    near(f"{name} at {old['z_pm']:g}, {old['x_pm']:g} pm", new["cloud_e_per_nm3"], old["cloud_e_per_nm3"],
                         0.02 + 0.002 * old["cloud_e_per_nm3"])
    if os.path.exists(here):
        check(here)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
