#!/usr/bin/env python3
"""Waves with infrared strengths, motions and shieldings of the small molecules of Chapter 10 of volume Q2.

usage:
  python fetch.py --check     check the tables. Only the standard library, no network
  python fetch.py --make [N]  compute the tables of extract/ again with PySCF, on one thread; at most N runs, and a stopped one goes on where it was
"""

import csv
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BOHR = 0.529177210903
# name: SMILES, and for ethanol the angle of the start
START = {
    "formaldehyde": ("C=O", None),
    "dimethyl-ether": ("COC", None),
    "ethanol-anti": ("CCO", 180),
    "ethanol-gauche": ("CCO", 60),
    "methanol": ("CO", None),
    "acetone": ("CC(=O)C", None),
    "propene": ("CC=C", None),
    "ethane": ("CC", None),
    "acetaldehyde": ("CC=O", None),
    "water": ("O", None),
    "tetramethylsilane": ("C[Si](C)(C)C", None),
    "acetic-acid": ("CC(=O)O", None),
    "propane": ("CCC", None),
    "hydrogen-chloride": ("Cl", None),
}
WAVES = list(START)[:10]
KNOWN = ["tetramethylsilane", "ethanol-anti", "ethanol-gauche", "dimethyl-ether", "acetone", "acetic-acid", "methanol", "propene", "ethane", "propane"]
FEW = ["tetramethylsilane", "acetone"]
# the order in which the chapter needs them; those with the largest set stand last
JOBS = [("waves", "B3LYP", "6-31g*", s) for s in WAVES[:4]]
JOBS += [("shieldings", "B3LYP", "6-31g*", s) for s in KNOWN]
JOBS += [("waves", "HF", "6-31g*", "formaldehyde"), ("waves", "PBE", "6-31g*", "formaldehyde")]
JOBS += [("waves", m, "6-31g*", "hydrogen-chloride") for m in ("HF", "B3LYP")]
JOBS += [("waves", "B3LYP", "6-31g*", s) for s in WAVES[4:]]
JOBS += [("shieldings", m, b, s) for m, b in (("HF", "6-31g*"), ("B3LYP", "6-311g**")) for s in FEW]
ATOMS = {"formaldehyde": 4, "dimethyl-ether": 9, "ethanol-anti": 9, "ethanol-gauche": 9, "methanol": 6, "acetone": 10, "propene": 9, "ethane": 8, "acetaldehyde": 7, "water": 3, "tetramethylsilane": 17, "acetic-acid": 8, "propane": 11, "hydrogen-chloride": 2}
HEAD = {
    "energies": ["method", "set", "functions", "structure", "energy_Eh", "dipole_D"],
    "places": ["method", "set", "structure", "atom", "symbol", "x_pm", "y_pm", "z_pm"],
    "waves": ["method", "set", "structure", "number", "wave_per_cm", "strength_km_per_mol"],
    "motions": ["method", "set", "structure", "number", "atom", "dx", "dy", "dz"],
    "heavy": ["method", "set", "structure", "number", "wave_per_cm"],
    "shieldings": ["method", "set", "structure", "atom", "symbol", "sigma_ppm"],
}


def table(name):
    path = os.path.join(HERE, "extract", name + ".csv")
    if not os.path.exists(path):                             # its runs are still to come
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def check():
    waves, sigma = {}, {}
    for r in table("waves"):
        waves.setdefault((r["method"], r["set"], r["structure"]), []).append((float(r["wave_per_cm"]), float(r["strength_km_per_mol"])))
    for r in table("shieldings"):
        sigma.setdefault((r["method"], r["set"], r["structure"]), []).append(r["symbol"])
    want = {k: {j[1:] for j in JOBS if j[0] == k} for k in ("waves", "shieldings")}
    assert waves and set(waves) <= want["waves"] and set(sigma) <= want["shieldings"], "a run that nobody asked for"
    todo = len(want["waves"]) + len(want["shieldings"]) - len(waves) - len(sigma)
    for k, w in waves.items():
        assert len(w) == max(1, 3 * ATOMS[k[2]] - 6) and all(x > 0 and s >= 0 for x, s in w), (k, "waves")
    for k, s in sigma.items():
        assert len(s) == ATOMS[k[2]], (k, "atoms")
    shapes = {(r["method"], r["set"], r["structure"]) for r in table("places")}
    assert {("B3LYP", "6-31g*", k[2]) for k in sigma} | set(waves) <= shapes, "a shape is missing"
    print(len(waves), "runs with waves, no imaginary one, and", len(sigma), "runs with shieldings;", todo, "runs are still to come")


def make():
    import warnings

    import numpy as np
    from pyscf import dft, gto, lib, scf
    from pyscf.geomopt.geometric_solver import optimize
    from pyscf.hessian import thermo

    warnings.filterwarnings("ignore")
    from pyscf.prop.infrared import rhf as ir_hf
    from pyscf.prop.infrared import rks as ir_ks
    from pyscf.prop.nmr import rhf as nmr_hf
    from pyscf.prop.nmr import rks as nmr_ks
    from rdkit import Chem
    from rdkit.Chem import AllChem, rdMolTransforms

    lib.num_threads(int(os.environ.get("OMP_NUM_THREADS", "1")))
    tables = {n: [list(r.values()) for r in table(n)] if os.path.exists(os.path.join(HERE, "extract", n + ".csv")) else [] for n in HEAD}

    def add(name, rows):
        old = {tuple(r[:3]) if name != "energies" else (r[0], r[1], r[3]) for r in rows}
        tables[name] = [r for r in tables[name] if (tuple(r[:3]) if name != "energies" else (r[0], r[1], r[3])) not in old] + rows
        with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(HEAD[name])
            w.writerows(tables[name])

    def method(name, mol):
        f = scf.RHF(mol) if name == "HF" else dft.RKS(mol, xc=name.lower())
        if name != "HF":
            f.grids.level = 3
        f.conv_tol = 1e-11
        return f

    def start(name):
        smiles, turn = START[name]
        m = Chem.AddHs(Chem.MolFromSmiles(smiles))
        AllChem.EmbedMolecule(m, randomSeed=3)
        if turn is not None:
            heavy = [a.GetIdx() for a in m.GetAtoms() if a.GetAtomicNum() > 1]
            fours = list(zip(heavy, heavy[1:], heavy[2:], heavy[3:])) or [(0, 1, 2, m.GetAtomWithIdx(2).GetNeighbors()[-1].GetIdx())]
            for q in fours:
                rdMolTransforms.SetDihedralDeg(m.GetConformer(), *q, turn)
        else:
            AllChem.UFFOptimizeMolecule(m)
        lines = Chem.MolToXYZBlock(m).split("\n")
        return "\n".join(lines[2 : 2 + int(lines[0])])

    def shape(m, basis, name):
        have = [r for r in tables["places"] if tuple(r[:3]) == (m, basis, name)]
        if have:
            return gto.M(atom=[(r[4], [float(c) / 100 for c in r[5:8]]) for r in have], basis=basis, verbose=0)
        first = [r for r in tables["places"] if tuple(r[:3]) == ("B3LYP", "6-31g*", name)]
        atom = [(r[4], [float(c) / 100 for c in r[5:8]]) for r in first] or start(name)
        mol = gto.M(atom=atom, basis=basis, verbose=0)
        # five times tighter than the usual stop rule; for the walk downhill only, the pairs of electrons are fitted, which is quicker
        mol = optimize(method(m, mol).density_fit(), maxsteps=100, convergence_energy=1e-7, convergence_grms=6e-5, convergence_gmax=9e-5, convergence_drms=2.4e-4, convergence_dmax=3.6e-4)
        f = method(m, mol).run()
        assert f.converged
        add("energies", [[m, basis, mol.nao, name, "%.8f" % f.e_tot, "%.4f" % np.linalg.norm(f.dip_moment(verbose=0))]])
        add("places", [[m, basis, name, i + 1, mol.atom_symbol(i), *("%.6f" % (100 * c) for c in p)] for i, p in enumerate(mol.atom_coords() * BOHR)])
        return mol

    def waves(m, basis, name):
        mol = shape(m, basis, name)
        f = method(m, mol).run()
        w = (ir_hf if m == "HF" else ir_ks).Infrared(f)
        w.verbose = 0
        w.kernel()
        v = [float(z.real) if abs(z.imag) < 1e-6 else -float(z.imag) for z in np.asarray(w.vib_dict["freq_wavenumber"]).astype(complex)]
        order = sorted(range(len(v)), key=lambda i: v[i])
        strength = np.asarray(w.ir_inten)
        modes = np.asarray(w.vib_dict["norm_mode"])
        motions = []
        for n, i in enumerate(order):
            d = modes[i] / np.linalg.norm(modes[i])
            motions += [[m, basis, name, n + 1, a + 1, *("%.4f" % c for c in d[a])] for a in range(mol.natm)]
        add("motions", motions)
        if name == "water":
            hessian = np.asarray(w.mf_hess.de)
            for label, heavy in (("water-one-heavy", [1]), ("water-both-heavy", [1, 2])):
                masses = mol.atom_mass_list(isotope_avg=True)
                for a in heavy:
                    masses[a] = 2.01410178
                r = thermo.harmonic_analysis(mol, hessian, mass=masses)
                add("heavy", [[m, basis, label, k + 1, "%.1f" % x] for k, x in enumerate(sorted(np.real(r["freq_wavenumber"])))])
        add("waves", [[m, basis, name, n + 1, "%.1f" % v[i], "%.1f" % strength[i]] for n, i in enumerate(order)])
        return [round(v[i]) for i in order]

    def shieldings(m, basis, name):
        shape("B3LYP", "6-31g*", name)
        place = [r for r in tables["places"] if tuple(r[:3]) == ("B3LYP", "6-31g*", name)]
        mol = gto.M(atom=[(r[4], [float(c) / 100 for c in r[5:8]]) for r in place], basis=basis, verbose=0)
        f = method(m, mol).run()
        w = (nmr_hf if m == "HF" else nmr_ks).NMR(f)
        w.verbose = 0
        sigma = [float(np.trace(t)) / 3 for t in w.kernel()]
        add("shieldings", [[m, basis, name, i + 1, mol.atom_symbol(i), "%.2f" % s] for i, s in enumerate(sigma)])
        return ["%s %.1f" % (mol.atom_symbol(i), s) for i, s in enumerate(sigma)]

    most = int(sys.argv[2]) if len(sys.argv) > 2 else len(JOBS)
    for job in JOBS:
        kind, m, basis, name = job
        if any(tuple(r[:3]) == (m, basis, name) for r in tables[kind]):
            continue
        if not most:
            sys.exit("stopped after the wanted number of runs")
        most -= 1
        while os.getloadavg()[0] > 20:
            time.sleep(60)
        t, p = time.time(), time.process_time()
        got = (waves if kind == "waves" else shieldings)(m, basis, name)
        print(*job, got, "%.0f s, processor %.0f s" % (time.time() - t, time.process_time() - p), flush=True)
    check()


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    elif sys.argv[1:2] == ["--make"]:
        make()
    else:
        sys.exit(__doc__)
