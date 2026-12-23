"""Calculate the data set polarity-maps and check its numbers.

A map of a molecule needs its charge at each place around it, and nobody has measured that for a single molecule in the gas.
So there is no source to fetch. The program solves the equations of the electrons with the free program PySCF, at the measured
places of the nuclei. It does this with two methods. The dipole moments that follow are compared with the measured ones.

usage:
  python3 -I fetch.py DIR       calculate the tables again with PySCF, write them to DIR, and compare
  python3 -I fetch.py --check   check the numbers only, without PySCF and without the network
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOHR = 0.529177210544                 # angstrom
VOLT = 27.211386246                   # one atomic unit of the potential in volt
EDGE = 0.002                          # the surface: electrons in a cubic bohr
STEP, HALF = 0.08, 3.6                # angstrom, the grid of the view
BASIS = "aug-cc-pvtz"
METHODS = ("b3lyp", "pbe")            # the tables are from the first one

# Places in angstrom. H2: NIST Chemistry WebBook. The others: CCCBDB, as in the folder structures/ of this repository.
PLACES = {
    "h2": [("H", 0.3707, 0, 0), ("H", -0.3707, 0, 0)],
    "hcl": [("H", -0.9560, 0, 0), ("Cl", 0.3186, 0, 0)],
    "co2": [("C", 0, 0, 0), ("O", 1.162, 0, 0), ("O", -1.162, 0, 0)],
    "h2o": [("O", 0, 0.1173, 0), ("H", -0.7572, -0.4692, 0), ("H", 0.7572, -0.4692, 0)],
    "nh3": [("N", 0, 0, 0), ("H", -0.9377, -0.3816, 0), ("H", 0.4689, -0.3816, 0.8121), ("H", 0.4689, -0.3816, -0.8121)],
    "ccl4": [("C", 0, 0, 0), ("Cl", 1.0202, 1.0202, 1.0202), ("Cl", -1.0202, 1.0202, -1.0202), ("Cl", 1.0202, -1.0202, -1.0202),
             ("Cl", -1.0202, -1.0202, 1.0202)],
    "so2": [("S", 0, 0, 0), ("O", 1.2371, 0.7215, 0), ("O", -1.2371, 0.7215, 0)],
    "bf3": [("B", 0, 0, 0), ("F", 0, 1.307, 0), ("F", 1.1319, -0.6535, 0), ("F", -1.1319, -0.6535, 0)],
    "ch3cl": [("C", 0, -1.1282, 0), ("Cl", 0, 0.6572, 0), ("H", 1.0357, -1.4679, 0), ("H", -0.5179, -1.4679, 0.8969),
              ("H", -0.5179, -1.4679, -0.8969)],
}
# How the molecule is turned for the view: about the upright axis, then about the axis to the right, in degrees.
TURN = {"nh3": (20, 15), "ccl4": (20, 0), "ch3cl": (20, 10), "bf3": (0, 0)}
MEASURED = {"h2": 0, "hcl": 1.08, "co2": 0, "h2o": 1.85, "nh3": 1.47, "ccl4": 0, "so2": 1.63, "bf3": 0, "ch3cl": 1.87}   # debye, refs/nelson1967

faults = []


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def turned(name):
    """The atoms in the axes of the view: u to the right, v up, w to the eye."""
    a, b = (math.radians(t) for t in TURN.get(name, (0, 0)))
    out = []
    for sym, x, y, z in PLACES[name]:
        if name == "ccl4":            # one Cl up
            n = 1 / math.sqrt(3)
            up, e1 = n * (x + y + z), (x - z) / math.sqrt(2)
            x, y, z = e1, up, (x + z - 2 * y) / math.sqrt(6)
        u, w = x * math.cos(a) + z * math.sin(a), -x * math.sin(a) + z * math.cos(a)
        v, w = y * math.cos(b) - w * math.sin(b), y * math.sin(b) + w * math.cos(b)
        out.append((sym, u, v, w))
    return out


def rows(folder, name):
    with open(os.path.join(folder, name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check(folder):
    totals = {r["molecule"]: r for r in rows(folder, "totals")}
    nuclei = rows(folder, "nuclei")
    for name, atoms in PLACES.items():
        t = totals[name]
        near(f"the electrons of {name}", float(t["electrons"]), sum({"H": 1, "B": 5, "C": 6, "N": 7, "O": 8, "F": 9, "S": 16, "Cl": 17}[a[0]] for a in atoms), 0.002)
        for k in ("dipole_debye", "dipole_pbe"):
            near(f"the {k} of {name} against the measured one", float(t[k]), MEASURED[name], 0.005 if MEASURED[name] == 0 else 0.12)
        mine = [r for r in nuclei if r["molecule"] == name]
        for (sym, u, v, w), r in zip(turned(name), mine, strict=True):
            for k, x in (("u_pm", u), ("v_pm", v), ("w_pm", w)):
                near(f"{name}: {sym} {k}", float(r[k]), 100 * x, 0.06)
        points = {(float(r["u_pm"]), float(r["v_pm"])): float(r["potential_V"]) for r in rows(folder, name + "-map")}
        low, high = min(points.values()), max(points.values())
        if name in ("h2", "co2", "h2o", "so2", "bf3", "hcl"):       # seen from the front, left and right or up and down are equal
            for (u, v), p in points.items():
                other = points.get((u, -v) if name == "hcl" else (-u, v))
                if other is not None:
                    near(f"the two halves of {name} at {u:g}, {v:g}", other, p, 0.03)
        near(f"the lowest potential of {name}", low, float(t["low_V"]), 0.35)
        near(f"the highest potential of {name}", high, float(t["high_V"]), 0.35)
        print(f"{name}: {len(points)} points, {low:+.2f} to {high:+.2f} V in the view, dipole {t['dipole_debye']} D "
              f"({t['dipole_pbe']} with the second method, measured {MEASURED[name]})")


def calculate(out, only=None):
    import numpy as np
    from pyscf import dft, gto

    os.makedirs(out, exist_ok=True)
    totals, nuclei = [], []
    for name in only or PLACES:
        atoms = turned(name)
        nuclei += [(name, s, *(100 * x for x in p)) for s, *p in atoms]
        mol = gto.M(atom=[[s, p] for s, *p in atoms], unit="Angstrom", basis=BASIS, verbose=0)
        charge, place = mol.atom_charges(), mol.atom_coords()
        row = [name]
        for method in METHODS:
            field = dft.RKS(mol)
            field.xc = method
            field.kernel()
            assert field.converged
            dipole = float(np.linalg.norm(field.dip_moment(unit="Debye", verbose=0)))
            if method != METHODS[0]:
                row.append(dipole)
                continue
            matrix = field.make_rdm1()

            def density(points, matrix=matrix, mol=mol):
                waves = mol.eval_gto("GTOval_sph", points)
                return ((waves @ matrix) * waves).sum(axis=1)

            def potential(points, matrix=matrix, mol=mol, charge=charge, place=place):
                v = np.zeros(len(points))
                for k in range(0, len(points), 200):
                    p = points[k:k + 200]
                    v[k:k + 200] = -np.einsum("gij,ij->g", mol.intor("int1e_grids", grids=p), matrix, optimize=True)
                    v[k:k + 200] += (charge / np.linalg.norm(p[:, None, :] - place[None], axis=2)).sum(axis=1)
                return v * VOLT

            n = round(HALF / STEP)
            views = np.array([(i * STEP, j * STEP) for j in range(-n, n + 1) for i in range(-n, n + 1)]) / BOHR
            depth = np.full(len(views), np.nan)
            for w in np.arange(HALF, -HALF, -0.05) / BOHR:       # go from the eye to the molecule until the cloud is met
                left = np.where(np.isnan(depth))[0]
                rho = density(np.column_stack([views[left], np.full(len(left), w)]))
                depth[left[rho >= EDGE]] = w
            hit = np.where(~np.isnan(depth))[0]
            low, high = depth[hit], depth[hit] + 0.05 / BOHR
            for _ in range(18):
                mid = (low + high) / 2
                inside = density(np.column_stack([views[hit], mid])) >= EDGE
                low, high = np.where(inside, mid, low), np.where(inside, high, mid)
            points = np.column_stack([views[hit], low])
            value = potential(points)
            with open(os.path.join(out, name + "-map.csv"), "w", encoding="utf-8") as f:
                f.write("u_pm,v_pm,w_pm,potential_V\n")
                for (u, v, w), p in zip(points * BOHR * 100, value, strict=True):
                    f.write(f"{u:.0f},{v:.0f},{w:.1f},{p:.3f}\n")
            total = float((density(field.grids.coords) * field.grids.weights).sum())
            row += [total, dipole, float(value.min()), float(value.max())]
        totals.append(row)
        print(row, flush=True)
    with open(os.path.join(out, "totals.csv"), "w", encoding="utf-8") as f:
        f.write("molecule,electrons,dipole_debye,dipole_pbe,low_V,high_V\n")
        for name, electrons, first, low, high, second in totals:
            f.write(f"{name},{electrons:.4f},{first:.3f},{second:.3f},{low:.2f},{high:.2f}\n")
    with open(os.path.join(out, "nuclei.csv"), "w", encoding="utf-8") as f:
        f.write("molecule,atom,u_pm,v_pm,w_pm\n")
        for name, sym, u, v, w in nuclei:
            f.write(f"{name},{sym},{u:.1f},{v:.1f},{w:.1f}\n")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    here = os.path.join(HERE, "extract")
    if args[0] != "--check":
        calculate(args[0])
        check(args[0])
        if os.path.exists(os.path.join(here, "totals.csv")):
            for name in PLACES:
                old = {(r["u_pm"], r["v_pm"]): float(r["potential_V"]) for r in rows(here, name + "-map")}
                new = {(r["u_pm"], r["v_pm"]): float(r["potential_V"]) for r in rows(args[0], name + "-map")}
                for k in old.keys() & new.keys():
                    near(f"{name} at {k}", new[k], old[k], 0.02)
    if os.path.exists(os.path.join(here, "totals.csv")):
        check(here)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
