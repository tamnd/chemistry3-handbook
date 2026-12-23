"""Calculate the data set calculated-gri and check its numbers: the calculated numbers behind four figures of O2, Chapter 4.

Three small calculations stand here together, because one chapter needs them:

  energies   the energy of eleven molecules, for the depths in the figures of water against acetone and of the ylide: r2SCAN-D4 with
             the functions def2-TZVP (PySCF, dftd4). The places with the least energy come from r2SCAN/def2-SVP (geomeTRIC) for the
             reactions with magnesium, and from GFN2-xTB (tblite) for the ylide, because GFN2-xTB bends the straight O-Mg-Br.
  charges    one charge for each atom of bromomethane and of methylmagnesium bromide, for two charge maps. The method is the one of
             data/O1/charges-o1: B3LYP/def2-TZVPD, and the point charges that give the potential round the molecule as well as they can.
  ether      the places of the atoms of methylmagnesium bromide with two molecules of dimethyl ether on the metal, by GFN2-xTB.

usage:
  python3 -I fetch.py --check              check the numbers only, without the programs and without the network
  python3 -I fetch.py DIR energies [NAME]  calculate the energies again and write them to DIR, some hours
  python3 -I fetch.py DIR charges          the same for the charges
  python3 -I fetch.py DIR ether            the same for the places

The checks: each reaction has the same atoms on both sides, the charges have the right sum, and they give the dipole moment of the
calculation. One reaction of the table has measured heats: ethene and water to methanal and methane.
"""

import collections
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOHR = 0.529177210544                 # angstrom
DEBYE = 4.803204713                   # one elementary charge times one angstrom, in debye
HARTREE = 2625.4996                   # kJ/mol
SMILES = {
    "water": "O", "methane": "C", "acetone": "CC(C)=O", "methanal": "C=O", "ethene": "C=C",
    "methylmagnesium-bromide": "C[Mg]Br", "magnesium-hydroxide-bromide": "O[Mg]Br", "tert-butoxy-magnesium-bromide": "CC(C)(C)O[Mg]Br",
    "trimethylphosphine-oxide": "O=P(C)(C)C", "methylidenetrimethylphosphorane": "C=P(C)(C)C", "ring-of-four-methyl": "C1COP1(C)(C)C",
}
REACTIONS = {
    "water": (("methylmagnesium-bromide", "water"), ("methane", "magnesium-hydroxide-bromide")),
    "acetone": (("methylmagnesium-bromide", "acetone"), ("tert-butoxy-magnesium-bromide",)),
    "ring": (("methylidenetrimethylphosphorane", "methanal"), ("ring-of-four-methyl",)),
    "alkene": (("methylidenetrimethylphosphorane", "methanal"), ("trimethylphosphine-oxide", "ethene")),
    "test": (("ethene", "water"), ("methanal", "methane")),
}
DENSITY = ("water", "methane", "acetone", "methylmagnesium-bromide", "magnesium-hydroxide-bromide", "tert-butoxy-magnesium-bromide")
TOLERANCE = 25                        # kJ/mol, for the test reaction; CITATION.md says why it is so wide
# The measured heats of formation in the gas at 298 K, in kJ/mol, from the NIST Chemistry WebBook (book reference linstrom2026), for the test.
HEATS = {"ethene": 52.4, "water": -241.8, "methanal": -108.6, "methane": -74.6}
RADIUS = {"H": 1.10, "C": 1.70, "Mg": 1.73, "Br": 1.85}     # angstrom, for the skin of the charges
SHELLS = (1.2, 1.4, 1.6, 1.8, 2.0)    # times the radius; the first is the skin that the maps show
POINTS = 6                            # for each square angstrom

faults = []


def table(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def check():
    energy = {r["molecule"]: float(r["energy_hartree"]) for r in table("energies.csv")}
    atoms = collections.defaultdict(collections.Counter)
    for r in table("places.csv"):
        atoms[r["molecule"]][r["symbol"]] += 1
    for name, (left, right) in REACTIONS.items():
        if not all(m in energy for m in left + right):
            print(f"{name}: not calculated")
            continue
        near(f"the atoms of the reaction {name}", sum((atoms[m] for m in left), collections.Counter()) == sum((atoms[m] for m in right), collections.Counter()), True, 0)
        change = HARTREE * (sum(energy[m] for m in right) - sum(energy[m] for m in left))
        print(f"{name}: {' + '.join(left)} -> {' + '.join(right)}: {change:+.1f} kJ/mol")
        if name == "test":
            near("the test reaction against the measured heats", change, sum(HEATS[m] for m in right) - sum(HEATS[m] for m in left), TOLERANCE)
    charges = table("charges.csv")
    for row in table("molecules.csv"):
        mine = [r for r in charges if r["molecule"] == row["molecule"]]
        near(f"the sum of the charges of {row['molecule']}", sum(float(r["charge_e"]) for r in mine), 0, 0.0011)
        near(f"the misfit of {row['molecule']}", float(row["misfit"]), 0, 0.45)
        d = math.sqrt(sum(sum(float(r["charge_e"]) * float(r[k]) for r in mine) ** 2 for k in "xyz")) * DEBYE
        near(f"the dipole moment of the charges of {row['molecule']}", d, float(row["dipole_debye"]), 0.30)
        print(f"{row['molecule']}: dipole moment of the charges {d:.2f} D, of the calculation {float(row['dipole_debye']):.2f} D")
    ether = table("ether.csv")
    mg = next(r for r in ether if r["symbol"] == "Mg")
    near_mg = sorted((math.dist([float(mg[k]) for k in "xyz"], [float(r[k]) for k in "xyz"]), r["symbol"]) for r in ether if r is not mg)[:4]
    near("the neighbours of the metal", sorted(s for d, s in near_mg) == ["Br", "C", "O", "O"], True, 0)
    print("magnesium in ether:", ", ".join(f"{s} at {d:.2f} angstrom" for d, s in near_mg))


def start(smiles):
    """The atoms and first places from RDKit, with the hydrogens after the atoms of the SMILES."""
    import numpy as np
    from rdkit import Chem
    from rdkit.Chem import AllChem

    m = Chem.AddHs(Chem.MolFromSmiles(smiles))
    if AllChem.EmbedMolecule(m, randomSeed=1) != 0:
        raise ValueError(smiles)
    AllChem.UFFOptimizeMolecule(m, maxIters=2000)
    return [a.GetSymbol() for a in m.GetAtoms()], np.array(m.GetConformer().GetPositions())


def least(symbols, places):
    """The places with the least energy by GFN2-xTB, in angstroms."""
    import numpy as np
    from pyscf.data.elements import charge
    from scipy.optimize import minimize
    from tblite.interface import Calculator

    calc = Calculator("GFN2-xTB", np.array([charge(s) for s in symbols]), np.asarray(places) / BOHR)
    calc.set("verbosity", 0)

    def both(x):
        calc.update(x.reshape(-1, 3))
        r = calc.singlepoint()
        return r.get("energy"), r.get("gradient").ravel()

    r = minimize(both, (np.asarray(places) / BOHR).ravel(), jac=True, method="L-BFGS-B", options={"gtol": 2e-4, "maxiter": 3000, "ftol": 1e-13})
    if abs(r.jac).max() > 1e-3:
        raise ValueError(r.message)
    return np.round(r.x.reshape(-1, 3) * BOHR, 4)


def straight(name):
    """First places for the molecules with magnesium, with the two bonds of the metal in one line."""
    import numpy as np

    if name == "methylmagnesium-bromide":
        return ["C", "Mg", "Br", "H", "H", "H"], np.array([[0, 0, 0], [2.10, 0, 0], [4.45, 0, 0], [-0.4, 1.02, 0], [-0.4, -0.51, 0.883], [-0.4, -0.51, -0.883]])
    if name == "magnesium-hydroxide-bromide":
        return ["O", "Mg", "Br", "H"], np.array([[-1.75, 0, 0], [0, 0, 0], [2.33, 0.05, 0], [-2.70, 0.10, 0.05]])
    along = np.array([1.0, 0, 0])
    symbols, places = ["C", "O", "Mg", "Br"], [np.zeros(3), 1.41 * along, np.array([3.15, 0.05, 0]), np.array([5.48, 0.05, 0.05])]
    for k in range(3):                    # three methyl groups round the first carbon atom
        a = 2 * math.pi * k / 3
        c = -0.51 * along + 1.44 * np.array([0, math.cos(a), math.sin(a)])
        w = c / np.linalg.norm(c)
        v = np.cross(w, along)
        v /= np.linalg.norm(v)
        u = np.cross(w, v)
        symbols += ["C", "H", "H", "H"]
        places += [c] + [c + 0.364 * w + 1.03 * (math.cos(b) * u + math.sin(b) * v) for b in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
    return symbols, np.array(places)


def least_density(symbols, places):
    """The places with the least energy by r2SCAN with the functions def2-SVP, in angstroms."""
    import numpy as np
    from pyscf import dft, gto
    from pyscf.geomopt.geometric_solver import optimize

    field = dft.RKS(gto.M(atom=list(zip(symbols, places)), basis="def2-svp", verbose=0)).density_fit()
    field.xc = "r2scan"
    field.grids.level = 4
    places = np.round(optimize(field, maxsteps=80).atom_coords() * BOHR, 4)
    return places - places[0]


def energies(out, names):
    import numpy as np
    from dftd4.interface import DampingParam, DispersionModel
    from pyscf import dft, gto
    from pyscf.data.elements import charge

    rows, where = [], []
    for name in names or SMILES:
        symbols, places = straight(name) if "magnesium" in name else start(SMILES[name])
        places = least_density(symbols, places) if name in DENSITY else least(symbols, places)
        field = dft.RKS(gto.M(atom=list(zip(symbols, places)), basis="def2-tzvp", verbose=0)).density_fit()
        field.xc = "r2scan"
        field.grids.level = 4
        field.kernel()
        if not field.converged:
            raise ValueError(name)
        model = DispersionModel(np.array([charge(s) for s in symbols]), places / BOHR)
        total = field.e_tot + model.get_dispersion(DampingParam(method="r2scan"), grad=False)["energy"]
        print(name, len(symbols), f"{total:.6f}", flush=True)
        rows.append(f"{name},{len(symbols)},{total:.6f}\n")
        where += [f"{name},{i + 1},{s},{x:.4f},{y:.4f},{z:.4f}\n" for i, (s, (x, y, z)) in enumerate(zip(symbols, places))]
        save(out, "energies.csv", "molecule,atoms,energy_hartree\n", rows)
        save(out, "places.csv", "molecule,atom,symbol,x,y,z\n", where)


def shell(symbols, places):
    """Points on the five skins, spread evenly, without those that lie inside another atom."""
    import numpy as np

    out = []
    for k in SHELLS:
        r = np.array([k * RADIUS[s] for s in symbols])
        for i, p in enumerate(places):
            n = int(4 * math.pi * r[i] ** 2 * POINTS)
            z = 1 - (2 * np.arange(n) + 1) / n
            turn = math.pi * (3 - math.sqrt(5)) * np.arange(n)
            ring = np.sqrt(1 - z ** 2)
            pts = p + r[i] * np.stack([ring * np.cos(turn), ring * np.sin(turn), z], axis=1)
            far = np.linalg.norm(pts[:, None] - places, axis=2) >= r - 1e-6
            out.append(pts[far.all(axis=1)])
    return np.concatenate(out)


def charges(out):
    import numpy as np
    from pyscf import dft, gto
    from pyscf.geomopt.geometric_solver import optimize

    def solve(symbols, places, basis):
        field = dft.RKS(gto.M(atom=list(zip(symbols, places)), basis=basis, verbose=0)).density_fit()
        field.xc = "b3lyp"
        field.grids.level = 4
        field.conv_tol = 1e-10
        return field

    rows, totals = [], []
    for name in ("bromomethane", "methylmagnesium-bromide"):
        symbols, places = start("CBr") if name == "bromomethane" else straight(name)
        mol = optimize(solve(symbols, places, "def2-svpd"), maxsteps=80)
        places = np.round(mol.atom_coords() * BOHR, 4)
        places = places - places[0]
        field = solve(symbols, places, "def2-tzvpd")
        field.kernel()
        if not field.converged:
            raise ValueError(name)
        mol, matrix = field.mol, field.make_rdm1()
        middle = places.mean(axis=0) / BOHR
        moment = mol.atom_charges() @ (mol.atom_coords() - middle)
        with mol.with_common_orig(middle):
            moment = moment - np.einsum("xij,ji->x", mol.intor("int1e_r"), matrix)
        pts = shell(symbols, places) / BOHR
        away = 1 / np.linalg.norm(pts[:, None] - mol.atom_coords(), axis=2)
        potential = away @ mol.atom_charges()
        for i in range(0, len(pts), 100):
            potential[i:i + 100] -= np.einsum("pij,ji->p", mol.intor("int1e_grids", grids=pts[i:i + 100]), matrix)
        n = len(symbols)
        left = np.ones((n + 1, n + 1))
        left[:n, :n], left[n, n] = away.T @ away, 0
        q = np.round(np.linalg.solve(left, np.append(away.T @ potential, 0))[:n], 3)
        q[np.argmax(abs(q))] -= q.sum()
        misfit = math.sqrt(np.mean((away @ q - potential) ** 2) / np.mean(potential ** 2))
        totals.append(f"{name},0,calculated,{len(pts)},{misfit:.3f},{np.linalg.norm(moment) * BOHR * DEBYE:.3f}\n")
        rows += [f"{name},{i + 1},{s},{x:.4f},{y:.4f},{z:.4f},{v:.3f}\n" for i, (s, (x, y, z), v) in enumerate(zip(symbols, places, q))]
        save(out, "charges.csv", "molecule,atom,symbol,x,y,z,charge_e\n", rows)
        save(out, "molecules.csv", "molecule,charge,places,points,misfit,dipole_debye\n", totals)


def ether(out):
    """The start: magnesium in the middle of a tetrahedron with bromine, the methyl group and the oxygen atoms of two ether molecules."""
    import numpy as np

    ways = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)

    def turned(a, b):
        """The turn that brings the direction a to b."""
        v, c = np.cross(a, b), a @ b
        k = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
        return np.eye(3) + k + k @ k / (1 + c)

    def unit(v):
        return v / np.linalg.norm(v)

    symbols, places = ["Mg", "Br"], [np.zeros(3), 2.45 * ways[0]]
    s, p = start("C")
    p = p - p[0]
    r = turned(unit(p[1]), -ways[1])
    symbols += ["C", "H", "H", "H"]
    places += [2.12 * ways[1]] + [2.12 * ways[1] + r @ p[k] for k in (2, 3, 4)]
    for way in ways[2:]:
        s, p = start("COC")
        p = p - p[1]
        r = turned(unit(p[0] + p[2]), way)
        symbols += s
        places += [2.05 * way + r @ x for x in p]
    places = least(symbols, np.array(places))
    save(out, "ether.csv", "symbol,x,y,z\n", [f"{s},{x:.4f},{y:.4f},{z:.4f}\n" for s, (x, y, z) in zip(symbols, places)])


def save(out, name, head, rows):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, name), "w", encoding="utf-8") as f:
        f.write(head)
        f.writelines(rows)


def main(args):
    if args == ["--check"]:
        check()
        return 1 if faults else 0
    if len(args) < 2 or args[1] not in ("energies", "charges", "ether"):
        print(__doc__)
        return 2
    if args[1] == "energies":
        energies(args[0], args[2:])
    else:
        {"charges": charges, "ether": ether}[args[1]](args[0])
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
