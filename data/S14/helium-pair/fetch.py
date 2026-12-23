"""Calculate the data set helium-pair and check its numbers.

Nobody measures the energy of two helium atoms point by point, so there is no source to fetch. The program solves the
equations of the four electrons with the free program PySCF, for nuclei that stand still.

usage:
  python3 -I fetch.py DIR       calculate the table again with PySCF, write it to DIR, and compare
  python3 -I fetch.py --check   check the numbers only, without PySCF and without the network

The checks: at the distances that a better calculation has printed (Przybytek and others 2017, Table I, the column of the
energy of the electrons), the numbers are within 5 percent or 0.0005 eV of it, and the energy falls all the way from the
wall to the shallow valley. The limits were set after the comparison; CITATION.md has each difference. The table is made for
the wall, on a scale of electronvolts, and not for the depth of the hollow.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOHR = 52.9177210544                  # pm
EV = 27.211386245981                  # eV in one hartree
KELVIN = 8.617333262e-5               # eV in one kelvin
BASIS = "aug-cc-pvqz"
PLACES = [1.0, 1.25, 1.5, 1.75, 2.0, 2.25, 2.5, 2.75, 3.0, 3.5, 4.0, 4.5, 5.0, 5.6, 6.0, 7.0, 8.0, 9.0]       # bohr
PRINTED = {3.0: 3767.7341, 4.0: 292.58201, 5.0: -0.47114, 5.6: -11.00072, 6.0: -9.68079, 7.0: -4.62260, 9.0: -0.98971}     # K

faults = []


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def check(folder):
    with open(os.path.join(folder, "helium-curve.csv"), encoding="utf-8") as f:
        rows = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]
    at = {r["r_bohr"]: r["E_eV"] for r in rows}
    if sorted(at) != PLACES:
        faults.append("the distances")
    for r, kelvin in PRINTED.items():
        want = kelvin * KELVIN
        near(f"the energy at {r} bohr", at[r], want, max(0.05 * abs(want), 0.0005))
    wall = [at[r] for r in PLACES if r <= 5.6]
    if any(b >= a for a, b in zip(wall, wall[1:], strict=False)):
        faults.append("the wall")
    low = min(rows, key=lambda q: q["E_eV"])
    print(f"{len(rows)} points; at {low['d_pm']:.0f} pm the energy is lowest, {1000 * low['E_eV']:.2f} thousandths of an eV")


def calculate(out):
    from pyscf import cc, gto, scf

    def energy(mol):
        pair = cc.CCSD(scf.RHF(mol).run(conv_tol=1e-12))
        pair.conv_tol, pair.conv_tol_normt = 1e-11, 1e-8
        pair.kernel()
        return pair.e_tot + pair.ccsd_t()

    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "helium-curve.csv"), "w", encoding="utf-8") as f:
        f.write("r_bohr,d_pm,E_eV\n")
        for r in PLACES:
            both = gto.M(atom=[["He", (0, 0, 0)], ["He", (0, 0, r)]], unit="Bohr", basis=BASIS, verbose=0)
            # one atom with the functions of the second one beside it, so that the pair has no advantage
            one = gto.M(atom=[["He", (0, 0, 0)], ["ghost-He", (0, 0, r)]], unit="Bohr", basis=BASIS, verbose=0)
            e = (energy(both) - 2 * energy(one)) * EV
            f.write(f"{r:g},{r * BOHR:.2f},{e:.6f}\n")
            print(f"{r:g} bohr: {e:.6f} eV", flush=True)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        calculate(sys.argv[1])
        check(sys.argv[1])
    check(os.path.join(HERE, "extract"))
    sys.exit(1 if faults else 0)
