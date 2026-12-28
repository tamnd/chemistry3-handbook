#!/usr/bin/env python3
"""The errors of eleven methods for fifteen reactions of small molecules. For Chapters 2 and 12 of volume Q2.

usage:
  python fetch.py --check        check the tables. Only the standard library, no network
  python fetch.py --cut FOLDER   take the shapes and the reference energies of the molecules from the folder W4-11 of GMTKN55
  python fetch.py --make         compute the energies with PySCF, some hours on two threads; an ended line is not computed again
"""

import csv
import os
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.4996                                    # kJ/mol for one hartree
REACTIONS = {
    "ammonia": "N2 + 3 H2 -> 2 NH3", "shift": "CO + H2O -> CO2 + H2", "methane": "CO + 3 H2 -> CH4 + H2O", "methanol": "CO + 2 H2 -> CH3OH",
    "ethane": "C2H4 + H2 -> C2H6", "ethene": "C2H2 + H2 -> C2H4", "ethanol": "C2H4 + H2O -> C2H5OH", "ring-open": "C2H4O -> CH3CHO",
    "burning": "CH4 + 2 O2 -> CO2 + 2 H2O", "formaldehyde": "CH2O + H2 -> CH3OH", "split": "C2H6 + H2 -> 2 CH4", "ring-to-ethanol": "C2H4O + H2 -> C2H5OH",
    "propane": "C3H6 + H2 -> C3H8", "allene": "CH2CCH2 -> CH3CCH", "water": "2 H2 + O2 -> 2 H2O",
}
# The formula in a reaction and the name of the molecule in the set W4-11
NAMES = {"N2": "n2", "H2": "h2", "NH3": "nh3", "CO": "co", "H2O": "h2o", "CO2": "co2", "CH4": "ch4", "CH3OH": "methanol", "C2H4": "c2h4", "C2H6": "c2h6",
         "C2H2": "c2h2", "C2H5OH": "ethanol", "C2H4O": "oxirane", "CH3CHO": "acetaldehyde", "O2": "o2", "CH2O": "h2co", "C3H6": "propene",
         "C3H8": "propane", "CH2CCH2": "allene", "CH3CCH": "propyne"}
METHODS = [("HF", "sto-3g"), ("HF", "def2-tzvp"), ("LDA", "def2-tzvp"), ("PBE", "def2-tzvp"), ("B3LYP", "6-31g*"), ("B3LYP", "def2-tzvp"),
           ("B3LYP-D4", "def2-tzvp"), ("PBE0", "def2-tzvp"), ("wB97X-V", "def2-tzvp"), ("MP2", "cc-pvtz"), ("CCSD(T)", "cc-pvtz")]


def table(name):
    path = os.path.join(HERE, "extract", name + ".csv")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def sides(text):
    """The molecules of a reaction with their numbers: minus on the left side, plus on the right side."""
    n = {}
    for sign, side in zip((-1, 1), text.split(" -> ")):
        for part in side.split(" + "):
            m = re.fullmatch(r"(?:(\d) )?(\w+)", part)
            n[NAMES[m[2]]] = n.get(NAMES[m[2]], 0) + sign * int(m[1] or 1)
    return n


def cut(folder):
    known = {}
    with open(os.path.join(folder, ".res"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\$tmer \{([^}]*)\}/\$f\s+x\s+(.*?)\s+\$w\s+([-\d.]+)", line)
            if m:
                known[m[1].split(",")[0]] = m[3]
    names = sorted(NAMES.values())
    write("reference", ["molecule", "to_atoms_kcal_mol"], [[n, known[n]] for n in names])
    rows = []
    for n in names:
        with open(os.path.join(folder, n, "struc.xyz"), encoding="utf-8") as f:
            lines = f.read().split("\n")
        rows += [[n] + line.split() for line in lines[2:2 + int(lines[0])]]
    write("shapes", ["molecule", "atom", "x_angstrom", "y_angstrom", "z_angstrom"], rows)


def energy(atoms, spin, method, basis):
    from pyscf import cc, dft, gto, mp, scf

    m = gto.M(atom=atoms, spin=spin, basis=basis, verbose=0)
    if method in ("HF", "MP2", "CCSD(T)"):
        f = (scf.UHF(m) if spin else scf.RHF(m)).run(conv_tol=1e-10)
        core = sum(1 for z in m.atom_charges() if z > 2) or None
        if method == "HF":
            return m.nao, f.e_tot
        if method == "MP2":
            return m.nao, (mp.UMP2 if spin else mp.MP2)(f, frozen=core).run().e_tot
        c = (cc.UCCSD if spin else cc.CCSD)(f, frozen=core).run()
        return m.nao, c.e_tot + c.ccsd_t()
    k = dft.UKS(m) if spin else dft.RKS(m)
    k.xc = {"LDA": "LDA,VWN", "B3LYP-D4": "B3LYP"}.get(method, method)
    k.grids.level = 4
    if method.endswith("-D4"):
        k.disp = "d4"
    return m.nao, k.run(conv_tol=1e-9).e_tot


def make():
    os.environ["OMP_WAIT_POLICY"] = "passive"
    from pyscf import lib

    lib.num_threads(2)
    shapes = {}
    for r in table("shapes"):
        shapes.setdefault(r["molecule"], []).append((r["atom"], tuple(float(r[a + "_angstrom"]) for a in "xyz")))
    head = ["method", "set", "molecule", "functions", "energy_Eh", "processor_s"]
    rows = [[r[h] for h in head] for r in table("energies")]
    done = {tuple(r[:3]) for r in rows}
    for method, basis in METHODS:
        for name in sorted(shapes):
            if (method, basis, name) in done:
                continue
            start = time.process_time()
            k, e = energy(shapes[name], 2 if name == "o2" else 0, method, basis)
            rows.append([method, basis, name, k, "%.8f" % e, "%.2f" % (time.process_time() - start)])
            print(*rows[-1], flush=True)
            write("energies", head, rows)
    write("errors", ["method", "set", "reaction", "reference_kJ_mol", "error_kJ_mol"], errors())


def errors():
    reference = {r["molecule"]: float(r["to_atoms_kcal_mol"]) * 4.184 for r in table("reference")}
    e = {(r["method"], r["set"], r["molecule"]): float(r["energy_Eh"]) for r in table("energies")}
    rows = []
    for method, basis in METHODS:
        for name, text in REACTIONS.items():
            n = sides(text)
            known = -sum(c * reference[s] for s, c in n.items())
            rows.append([method, basis, name, "%.2f" % known, "%.2f" % (sum(c * e[method, basis, s] for s, c in n.items()) * KJ - known)])
    return rows


def check():
    assert len(REACTIONS) == 15 and len(METHODS) == 11 and len(table("reference")) == len(NAMES) == 20
    atoms = {}
    for r in table("shapes"):
        atoms.setdefault(r["molecule"], []).append(r["atom"])
    for name, text in REACTIONS.items():          # each kind of atom stands as often on the left side as on the right side
        assert all(sum(c * atoms[s].count(a) for s, c in sides(text).items()) == 0 for a in "HCNO"), name
    assert len(table("energies")) == 11 * 20
    old = [[r[h] for h in ("method", "set", "reaction", "reference_kJ_mol", "error_kJ_mol")] for r in table("errors")]
    assert old == errors()
    for method, basis in METHODS:
        x = [float(r[4]) for r in old if r[:2] == [method, basis]]
        worst = max(x, key=abs)
        seconds = sum(float(r["processor_s"]) for r in table("energies") if (r["method"], r["set"]) == (method, basis))
        print("%-9s %-10s mean %7.1f  absolute %6.1f  worst %7.1f  %8.0f s" % (method, basis, sum(x) / 15, sum(map(abs, x)) / 15, worst, seconds))
    print("methods-15: 15 reactions, 11 methods, all right")


if __name__ == "__main__":
    if "--cut" in sys.argv:
        cut(sys.argv[sys.argv.index("--cut") + 1])
    else:
        if "--make" in sys.argv:
            make()
        check()
