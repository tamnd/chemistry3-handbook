#!/usr/bin/env python3
"""Walks of small molecules to their shape of lowest energy, for Chapter 4 of volume Q2.

usage:
  python fetch.py --check     check the numbers that the chapter prints. Only the standard library, no network
  python fetch.py --make      compute the tables of extract/ again with PySCF, geomeTRIC, RDKit and SciPy, about an hour
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOHR, KJ = 0.529177210903, 2625.4996
STARTS = {"bent": (1.2, 1.2, 90), "straight": (0.95, 0.95, 180), "nearly-straight": (0.95, 0.95, 179), "uneven": (0.8, 1.4, 130)}
BONDS = {"H2": 0.74, "N2": 1.10, "O2": 1.21, "CO": 1.13, "HCl": 1.27, "CO2": 1.16, "CH4": 1.09, "H2O": 0.96, "NH3": 1.01}      # first guesses in angstrom


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def water(a, b, angle):
    t = math.radians(angle)
    return [("O", (0.0, 0.0, 0.0)), ("H", (a, 0.0, 0.0)), ("H", (b * math.cos(t), b * math.sin(t), 0.0))]


def shape(xyz):
    """The first two bond lengths in pm and the angle between them in degrees, from three places in pm."""
    u, v = ([p - q for p, q in zip(xyz[k], xyz[0])] for k in (1, 2))
    a, b = math.hypot(*u), math.hypot(*v)
    return a, b, math.degrees(math.acos(max(-1, min(1, sum(p * q for p, q in zip(u, v)) / a / b))))


def places(walk):
    out = {}
    for r in table("places"):
        if r["walk"] == walk:
            out.setdefault(int(r["call"]), []).append([float(r[k]) for k in ("x_pm", "y_pm", "z_pm")])
    return out


def check():
    steps = {}
    for r in table("steps"):
        steps.setdefault(r["walk"], []).append(float(r["energy_Eh"]))
    waves = {}
    for r in table("waves"):
        waves.setdefault(r["shape"], []).append(float(r["wave_per_cm"]))
    ends = {w: shape(list(places(w).values())[-1]) for w in ("water-" + s for s in STARTS)}
    for w in ("water-bent", "water-nearly-straight", "water-uneven"):
        assert abs(steps[w][-1] - steps["water-bent"][-1]) < 2e-6 and abs(ends[w][2] - ends["water-bent"][2]) < 0.2 and min(waves[w]) > 0, w
    assert abs(ends["water-straight"][2] - 180) < 0.01 and sum(x < 0 for x in waves["water-straight"]) == 2
    assert steps["water-straight"][-1] > steps["water-bent"][-1] + 0.03 and sum(x < 0 for x in waves["ammonia-flat"]) == 1
    # The slopes of a molecule add to nothing
    total = {}
    for r in table("places"):
        s = total.setdefault((r["walk"], r["call"]), [0.0, 0.0, 0.0])
        for k, name in enumerate(("gx", "gy", "gz")):
            s[k] += float(r[name])
    assert max(abs(x) for s in total.values() for x in s) < 2e-4
    # The slope of one bond against differences of the energy
    b = [(float(r["length_pm"]), float(r["energy_Eh"]), float(r["slope_Eh_per_bohr"])) for r in table("one-bond")]
    assert all(abs((q[1] - p[1]) / (q[0] - p[0]) * BOHR * 100 - m[2]) < 0.004 for p, m, q in zip(b, b[1:], b[2:]))
    # A twist is much softer than a bend, and a bend softer than a stretch: the bends of the three curves at the middle
    soft = {}
    for r in table("stiff-and-soft"):
        soft.setdefault(r["kind"], {})[int(r["path_pm"])] = float(r["energy_kJ_per_mol"])
    k = {name: e[4] + e[-4] for name, e in soft.items()}
    assert 6.5 < k["stretch"] / k["bend"] < 7.5 and 18.5 < k["bend"] / k["twist"] < 19.5 and k["stretch"] / k["twist"] > 130
    # All slopes together cost about as much as a few energies
    assert all(float(r["slopes_cpu_s"]) < 3 * float(r["energy_cpu_s"]) for r in table("prices"))
    # The number of calls in three languages, and what the looser rule leaves over, in kJ/mol
    for name, calls, rest in (("ethanol", (12, 37, 24), 0.08), ("butane", (13, 54, 38), 0.18)):
        ways = [steps[name + "-" + w] for w in ("inner", "plain", "learned-from-nothing")]
        assert tuple(map(len, ways)) == calls and abs((ways[2][-1] - ways[0][-1]) * KJ - rest) < 0.006, name
    # The lengths against measured ones (NIST Standard Reference Database 69 and CCCBDB, Release 22), in pm
    known = {"H2": 74.144, "N2": 109.77, "O2": 120.75, "CO": 112.83, "HCl": 127.46, "CO2": 116.2, "CH4": 108.7, "H2O": 95.8, "NH3": 101.2}
    found = {r["molecule"]: (float(r["hf_pm"]), float(r["b3lyp_pm"])) for r in table("lengths")}
    assert set(found) == set(known) and all(hf < known[m] and abs(b3 - known[m]) < 0.8 for m, (hf, b3) in found.items())
    eight = [m for m in known if m != "NH3"]
    assert abs(sum(found[m][0] - known[m] for m in eight) / 8 + 2.19) < 0.01 and abs(sum(found[m][1] - known[m] for m in eight) / 8) < 0.02
    for w, e in sorted(steps.items()):
        print("%-28s %3d calls, end %.6f" % (w, len(e), e[-1]))


def make():
    import time

    import numpy as np
    from pyscf import gto, lib, scf
    from pyscf.geomopt.geometric_solver import kernel
    from pyscf.hessian import thermo
    from rdkit import Chem
    from rdkit.Chem import AllChem, rdMolTransforms
    from scipy.optimize import minimize

    lib.num_threads(2)
    steps, spots, waves, moves, bends, prices = [], [], [], [], [], []

    def note(walk, k, symbols, xyz, energy, slopes):
        steps.append([walk, k, "%.8f" % energy, "%.7f" % np.sqrt((slopes**2).sum(1).mean()), "%.7f" % np.sqrt((slopes**2).sum(1).max())])
        spots.extend([walk, k, i + 1, s, *("%.3f" % (x * 100) for x in p), *("%.7f" % x for x in g)] for i, (s, p, g) in enumerate(zip(symbols, xyz, slopes)))

    def save():
        write("steps", ["walk", "call", "energy_Eh", "slope_rms_Eh_per_bohr", "slope_max_Eh_per_bohr"], steps)
        write("places", ["walk", "call", "atom", "symbol", "x_pm", "y_pm", "z_pm", "gx", "gy", "gz"], spots)
        write("waves", ["shape", "number", "wave_per_cm"], waves)
        write("motions", ["shape", "wave", "atom", "x", "y", "z"], moves)
        write("bends", ["shape", "row", "column", "value_Eh_per_bohr2"], bends)
        write("prices", ["molecule", "functions", "energy_cpu_s", "slopes_cpu_s"], prices)

    def look(name, mol):
        f = scf.RHF(mol).run(conv_tol=1e-11)
        h = f.Hessian().kernel()
        r = thermo.harmonic_analysis(mol, h, exclude_trans=True, exclude_rot=True, imaginary_freq=False)
        for i, w in enumerate(r["freq_wavenumber"]):
            waves.append([name, i + 1, "%.1f" % w])
            moves.extend([name, i + 1, a + 1, *("%.4f" % x for x in p)] for a, p in enumerate(r["norm_mode"][i]))
        n = mol.natm
        square = h.transpose(0, 2, 1, 3).reshape(3 * n, 3 * n)
        bends.extend([name, a + 1, b + 1, "%.6f" % square[a, b]] for a in range(3 * n) for b in range(3 * n))

    def walk(name, atoms, basis, end=True, **more):
        m = gto.M(atom=atoms, basis=basis, verbose=0)
        k = [0]

        def seen(e):
            note(name, k[0], [m.atom_symbol(i) for i in range(m.natm)], e["mol"].atom_coords() * BOHR, e["energy"], np.asarray(e["gradients"]))
            k[0] += 1

        ok, last = kernel(scf.RHF(m), callback=seen, maxsteps=150, **more)
        print(name, k[0], "settled" if ok else "NOT SETTLED", steps[-1][2], flush=True)
        if end:
            look(name, last)
        save()
        return last

    for name, start in STARTS.items():
        walk("water-" + name, water(*start), "cc-pvdz")
    # One bond of water is pulled, the other and the angle stay: height and slope along the way
    rows = []
    for d in range(80, 131, 2):
        f = scf.RHF(gto.M(atom=water(d / 100, 0.96, 104.5), basis="cc-pvdz", verbose=0)).run(conv_tol=1e-12)
        rows.append([d, "%.8f" % f.e_tot, "%.7f" % f.nuc_grad_method().kernel()[1][0]])
    write("one-bond", ["length_pm", "energy_Eh", "slope_Eh_per_bohr"], rows)
    walk("ammonia-flat", [("N", (0, 0, 0)), ("H", (1, 0, 0)), ("H", (-0.5, 0.75**0.5, 0)), ("H", (-0.5, -(0.75**0.5), 0))], "cc-pvdz")
    ethanol = None
    for name, line in (("ethanol", "CCO"), ("butane", "CCCC")):
        q = Chem.AddHs(Chem.MolFromSmiles(line))
        AllChem.EmbedMolecule(q, randomSeed=3)
        symbols, x = [a.GetSymbol() for a in q.GetAtoms()], q.GetConformer().GetPositions()
        atoms = [(s, tuple(p)) for s, p in zip(symbols, x)]
        last = walk(name + "-inner", atoms, "sto-3g")
        ethanol = ethanol or (q, last)
        walk(name + "-plain", atoms, "sto-3g", end=False, coordsys="cart")
        for basis in ("sto-3g", "cc-pvdz"):
            m = gto.M(atom=atoms, basis=basis, verbose=0)
            best = [1e9, 1e9]
            for _ in range(3):              # time of the processor, the least of three, because other work runs on the machine
                f, t = scf.RHF(m), time.process_time()
                f.kernel()
                t1 = time.process_time()
                f.nuc_grad_method().kernel()
                best = [min(best[0], t1 - t), min(best[1], time.process_time() - t1)]
            prices.append([name + " " + basis, m.nao, "%.2f" % best[0], "%.2f" % best[1]])
        k = [0]

        def height(v):
            f = scf.RHF(gto.M(atom=[(s, tuple(p)) for s, p in zip(symbols, v.reshape(-1, 3))], basis="sto-3g", verbose=0)).run()
            g = f.nuc_grad_method().kernel()
            note(name + "-learned-from-nothing", k[0], symbols, v.reshape(-1, 3), f.e_tot, g)
            k[0] += 1
            return f.e_tot, g.ravel() / BOHR

        minimize(height, x.ravel(), jac=True, method="BFGS", options=dict(gtol=8.5e-4, maxiter=300))
        print(name, "learned from nothing", k[0], steps[-1][2], flush=True)
        save()

    # How much a stretch, a bend and a twist of ethanol cost: only the hydrogen of the OH group moves
    q, last = ethanol
    c = q.GetConformer()
    for i, p in enumerate(last.atom_coords() * BOHR):
        c.SetAtomPosition(i, p.tolist())
    h = next(a.GetIdx() for a in q.GetAtomWithIdx(2).GetNeighbors() if a.GetSymbol() == "H")
    set_get = {"stretch": (rdMolTransforms.SetBondLength, rdMolTransforms.GetBondLength, (2, h)), "bend": (rdMolTransforms.SetAngleRad, rdMolTransforms.GetAngleRad, (1, 2, h)),
               "twist": (rdMolTransforms.SetDihedralRad, rdMolTransforms.GetDihedralRad, (0, 1, 2, h))}
    old = c.GetPositions()
    r = np.linalg.norm(old[h] - old[2])
    axis = (old[2] - old[1]) / np.linalg.norm(old[2] - old[1])
    ring = np.linalg.norm(np.cross(old[h] - old[2], axis))
    rows, base = [], None
    for kind, (put, get, who) in set_get.items():
        at = get(c, *who)
        for d in range(-20, 21, 4):
            q2 = Chem.Mol(q)
            put(q2.GetConformer(), *who, at + d / 100 / {"stretch": 1, "bend": r, "twist": ring}[kind])
            e = scf.RHF(gto.M(atom=[(a.GetSymbol(), tuple(p)) for a, p in zip(q2.GetAtoms(), q2.GetConformer().GetPositions())], basis="sto-3g", verbose=0)).run(conv_tol=1e-11).e_tot
            rows.append([kind, d, e])
            base = e if d == 0 and base is None else base
    write("stiff-and-soft", ["kind", "path_pm", "energy_kJ_per_mol"], [[a, b, "%.3f" % ((e - base) * KJ)] for a, b, e in rows])
    lengths()


def lengths():
    """Nine bonds with Hartree-Fock and B3LYP. A molecule that is in the table already is not computed again."""
    from pyscf import dft, gto, lib, scf
    from pyscf.geomopt.geometric_solver import kernel
    from scipy.optimize import minimize_scalar

    lib.num_threads(2)

    def stretched(name, d):
        """A molecule in which all bonds have the length d. The angles are given by the symmetry, and for water and ammonia by a walk."""
        if name == "CO2":
            return [("C", (0, 0, 0)), ("O", (0, 0, d)), ("O", (0, 0, -d))]
        if name == "CH4":
            return [("C", (0, 0, 0))] + [("H", tuple(d / 3**0.5 * x for x in p)) for p in ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))]
        if name == "H2O":
            return water(d, d, 104.5)
        if name == "NH3":
            return [("N", (0, 0, 0))] + [("H", (0.94 * d * math.cos(t), 0.94 * d * math.sin(t), 0.34 * d)) for t in (0, 2 * math.pi / 3, 4 * math.pi / 3)]
        a, b = {"H2": "HH", "N2": "NN", "O2": "OO", "CO": "CO"}.get(name, ("H", "Cl"))
        return [(a, (0, 0, 0)), (b, (0, 0, d))]

    rows = [list(r.values()) for r in table("lengths")] if os.path.exists(os.path.join(HERE, "extract", "lengths.csv")) else []
    for name, guess in BONDS.items():
        if name in [r[0] for r in rows]:
            continue
        out = [name]
        for method in ("HF", "B3LYP"):

            def field(d):
                spin = 2 if name == "O2" else 0
                m = gto.M(atom=stretched(name, d), basis="def2-tzvp", spin=spin, verbose=0)
                if method == "HF":
                    f = scf.ROHF(m) if spin else scf.RHF(m)
                else:
                    f = dft.UKS(m) if spin else dft.RKS(m)
                    f.xc, f.grids.level = "b3lyp", 5
                f.conv_tol = 1e-11
                return f

            if name in ("H2O", "NH3"):
                last = kernel(field(guess), maxsteps=60, convergence_gmax=1e-5, convergence_grms=7e-6)[1]
                long, _, angle = shape([[x * BOHR * 100 for x in p] for p in last.atom_coords()])
                print("angle", name, method, "%.2f" % angle)
            else:
                long = 100 * minimize_scalar(lambda d: field(d).kernel(), bounds=(guess - 0.12, guess + 0.12), method="bounded", options=dict(xatol=1e-5)).x
            out.append("%.2f" % long)
        rows.append(out)
        print(*out, flush=True)
    write("lengths", ["molecule", "hf_pm", "b3lyp_pm"], rows)


if __name__ == "__main__":
    if "--make" in sys.argv:
        make()
    check()
