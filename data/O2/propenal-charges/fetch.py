"""Calculate the data set propenal-charges and check its numbers: one charge for each atom of propenal, for the charge maps of
O2. The program is that of data/O1/charges-o1, with one molecule more, so that propenal and propene can stand side by side.

An atom in a molecule has no charge that somebody could measure: the electrons belong to the whole molecule. What a charge
near the molecule would feel is a real quantity, the electrostatic potential. The program calculates it with the free program
PySCF at some thousand points round the molecule. Then it looks for the point charges at the nuclei that give the same
potential as well as they can (least squares, with the right sum).

usage:
  python3 -I fetch.py DIR            calculate the tables again with PySCF, write them to DIR, and compare
  python3 -I fetch.py DIR name ...   the same for some molecules only
  python3 -I fetch.py --check        check the numbers only, without PySCF and without the network

extract/places.csv holds the places of the atoms, which are measured (NIST CCCBDB, release 22). The other names of the table SMILES
are molecules of O1. They are here only because this is the same program.

The checks: the charges have the right sum, and they give the potential of the calculation. The misfit is a part of the size of
the potential. It may be large (0.75) where the potential is weak (dipole moment below 1 debye), as round methane, borane and
hydrogen bromide, and at most 0.45 elsewhere. For the molecules without a charge the dipole moment of the point charges lies
within 0.30 debye of the calculated one. It is not the same, because a point at the nucleus cannot stand for a lone pair beside
it. The calculated one is close to the measured.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOHR = 0.529177210544                 # angstrom
DEBYE = 4.803204713                   # one elementary charge times one angstrom, in debye
METHOD, BASIS = "b3lyp", "def2-tzvpd"
SMALL = "def2-svpd"                    # the smaller set of functions, for the search of the places
RADIUS = {"H": 1.10, "B": 1.92, "C": 1.70, "N": 1.55, "O": 1.52, "Cl": 1.75, "Br": 1.85, "I": 1.98}     # angstrom
SHELLS = (1.2, 1.4, 1.6, 1.8, 2.0)    # times the radius; the first is the skin that the maps show
POINTS = 6                            # for each square angstrom
SMILES = {
    "propenal": "C=CC=O",
    "water": "O", "ammonia": "N", "methane": "C", "chloromethane": "CCl", "bromomethane": "CBr", "iodomethane": "CI",
    "methanol": "CO", "ethanol": "CCO", "dimethyl-ether": "COC", "methylamine": "CN", "acetone": "CC(C)=O",
    "acetic-acid": "CC(=O)O", "ethanoate": "CC(=O)[O-]", "trichloroethanoic-acid": "C(Cl)(Cl)(Cl)C(=O)O",
    "trichloroethanoate": "C(Cl)(Cl)(Cl)C(=O)[O-]", "ethoxide": "CC[O-]", "phenol": "Oc1ccccc1", "phenoxide": "[O-]c1ccccc1",
    "ethene": "C=C", "propene": "CC=C", "ethyne": "C#C", "borane": "B", "oxirane": "C1CO1", "hydrogen-bromide": "Br",
    "4-bromobutan-1-ol": "OCCCCBr", "oxonium": "[OH3+]",
}
STRETCHED = {"4-bromobutan-1-ol"}      # the bonds of the chain are turned to 180 degrees before the search
# Measured in the gas, in debye: data/P1/dipoles-1967 (`nelson1967`), and for propenal NIST CCCBDB, release 22 (`cccbdbpropenal2022`).
MEASURED = {"propenal": 3.117, "water": 1.85, "ammonia": 1.47, "methane": 0, "chloromethane": 1.87, "methanol": 1.70, "ethanol": 1.69,
            "dimethyl-ether": 1.30, "hydrogen-bromide": 0.82}

faults = []


def table(folder, name):
    with open(os.path.join(folder, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def check(folder):
    atoms, totals = table(folder, "charges.csv"), table(folder, "molecules.csv")
    for row in totals:
        name = row["molecule"]
        mine = [r for r in atoms if r["molecule"] == name]
        near(f"the numbers of the atoms of {name}", [int(r["atom"]) for r in mine] == list(range(1, len(mine) + 1)), True, 0)
        near(f"the sum of the charges of {name}", sum(float(r["charge_e"]) for r in mine), int(row["charge"]), 0.0011)
        near(f"the misfit of {name}", float(row["misfit"]), 0, 0.45 if int(row["charge"]) or float(row["dipole_debye"]) >= 1 else 0.75)
        if int(row["charge"]):
            continue
        d = math.sqrt(sum(sum(float(r["charge_e"]) * float(r[k]) for r in mine) ** 2 for k in "xyz")) * DEBYE
        near(f"the dipole moment of the charges of {name}", d, float(row["dipole_debye"]), 0.30)
        if name in MEASURED:
            near(f"the dipole moment of {name}", float(row["dipole_debye"]), MEASURED[name], 0.05 + 0.10 * MEASURED[name])
        print(f"{name}: {len(mine)} atoms, dipole moment of the charges {d:.2f} D, of the calculation {float(row['dipole_debye']):.2f} D, "
              f"measured {MEASURED.get(name, 'not in the table')}")


def start(smiles, stretched=False):
    """The atoms and first places from RDKit, with the hydrogens after the atoms of the SMILES."""
    from rdkit import Chem
    from rdkit.Chem import AllChem, rdMolTransforms

    m = Chem.AddHs(Chem.MolFromSmiles(smiles))
    AllChem.EmbedMolecule(m, randomSeed=1)
    if AllChem.MMFFHasAllMoleculeParams(m):
        AllChem.MMFFOptimizeMolecule(m)
    if stretched:
        for k in range(m.GetNumHeavyAtoms() - 3):
            rdMolTransforms.SetDihedralDeg(m.GetConformer(), k, k + 1, k + 2, k + 3, 180.0)
    return [a.GetSymbol() for a in m.GetAtoms()], m.GetConformer().GetPositions()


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


def calculate(out, names):
    import numpy as np
    from pyscf import dft, gto
    from pyscf.geomopt.geometric_solver import optimize

    def solve(mol):
        field = dft.RKS(mol).density_fit()
        field.xc = METHOD
        field.grids.level = 4
        field.conv_tol = 1e-10
        return field

    def build(symbols, places, basis, charge):
        return gto.M(atom=list(zip(symbols, places)), basis=basis, ecp=basis if "I" in symbols else {}, charge=charge, verbose=0)

    os.makedirs(out, exist_ok=True)
    known = table(os.path.join(HERE, "extract"), "places.csv")
    atoms_out, totals = [], []
    for name in names:
        smiles = SMILES[name]
        charge = -1 if "-]" in smiles else 1 if "+]" in smiles else 0
        given = [r for r in known if r["molecule"] == name]
        if given:
            symbols, places = [r["symbol"] for r in given], np.array([[float(r[k]) for k in "xyz"] for r in given])
        else:
            symbols, places = start(smiles, name in STRETCHED)
        if not given:
            mol = optimize(solve(build(symbols, places, SMALL, charge)), maxsteps=80)
            places = np.round(mol.atom_coords() * BOHR, 4)
            places = places - places[0]
        mol = build(symbols, places, BASIS, charge)
        field = solve(mol)
        field.kernel()
        assert field.converged, name
        matrix = field.make_rdm1()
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
        q = np.linalg.solve(left, np.append(away.T @ potential, charge))[:n]
        q = np.round(q, 3)
        q[np.argmax(abs(q))] += charge - q.sum()
        misfit = math.sqrt(np.mean((away @ q - potential) ** 2) / np.mean(potential ** 2))
        totals.append((name, charge, "given" if given else "calculated", len(pts), misfit, np.linalg.norm(moment) * BOHR * DEBYE))
        print(*totals[-1], *(f"{s}{v:+.3f}" for s, v in zip(symbols, q)), flush=True)
        atoms_out += [(name, i + 1, s, *p, v) for i, (s, p, v) in enumerate(zip(symbols, places, q))]
        with open(os.path.join(out, "charges.csv"), "w", encoding="utf-8") as f:
            f.write("molecule,atom,symbol,x,y,z,charge_e\n")
            f.writelines(f"{a},{i},{s},{x:.4f},{y:.4f},{z:.4f},{v:.3f}\n" for a, i, s, x, y, z, v in atoms_out)
        with open(os.path.join(out, "molecules.csv"), "w", encoding="utf-8") as f:
            f.write("molecule,charge,places,points,misfit,dipole_debye\n")
            f.writelines(f"{a},{c},{g},{k},{m:.3f},{d:.3f}\n" for a, c, g, k, m, d in totals)


def main(args):
    if not args:
        print(__doc__)
        return 2
    here = os.path.join(HERE, "extract")
    if args[0] != "--check":
        calculate(args[0], args[1:] or ["propenal"])
        check(args[0])
        if os.path.exists(os.path.join(here, "charges.csv")):
            old = {(r["molecule"], r["atom"]): r for r in table(here, "charges.csv")}
            for r in table(args[0], "charges.csv"):
                if (r["molecule"], r["atom"]) in old:
                    near(f"atom {r['atom']} of {r['molecule']}", float(r["charge_e"]), float(old[r["molecule"], r["atom"]]["charge_e"]), 0.02)
    else:
        check(here)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
