#!/usr/bin/env python3
"""What one determinant leaves out: bonds, atoms, hydrogen at many distances, water with all configurations. For Chapter 14 of volume Q1.

usage:
  python fetch.py --check           check the numbers that the chapter prints. Only the standard library, no network
  python fetch.py --measured        compute extract/measured.csv from heats.csv and vibrations.csv
  python fetch.py --make TABLE ...  compute tables of extract/ with PySCF. All of them take some hours. The names are the names of the functions
                                    below: hydrogen, smallest, helium, decide, ions, ethene, bonds, fluorine, dipole, water, beryllium, atoms, molecules, reactions, configurations
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EV, BOHR, DEBYE = 27.211386245981, 0.529177210544, 2.541746
CM, KJ = 0.0119626566, 96.48533                                  # kJ/mol in one 1/cm, kJ/mol in one eV
ATOMS = {"H2": "H H", "O2": "O O", "N2": "N N", "CO": "C O", "HF": "F H", "HCl": "Cl H", "F2": "F F", "Cl2": "Cl Cl"}
SPIN = {"H": 1, "He": 0, "Li": 1, "Be": 0, "B": 1, "C": 2, "N": 3, "O": 2, "F": 1, "Ne": 0, "Cl": 1}
CORE = {"H": 0, "He": 0, "Li": 1, "Be": 1, "B": 1, "C": 1, "N": 1, "O": 1, "F": 1, "Ne": 1, "Cl": 5}
DISTANCES = (1, 1.2, 1.4, 1.6, 1.8, 2, 2.25, 2.5, 2.75, 3, 3.25, 3.5, 3.75, 4, 4.5, 5, 5.5, 6, 7, 8, 9, 10)

# What the table of the data lab prints: new pairs, strength computed and measured, length computed and measured, missing strength, error of the length, the same in percent
LAB = {
    "H2": (1, 3.63, 4.75, 73.4, 74.1, 1.12, -0.7, -0.9),
    "HF": (1, 4.15, 6.13, 89.8, 91.7, 1.98, -1.9, -2.1),
    "HCl": (1, 3.31, 4.62, 126.7, 127.5, 1.31, -0.8, -0.6),
    "Cl2": (1, 0.76, 2.51, 198.4, 198.8, 1.75, -0.4, -0.2),
    "O2": (1, 1.41, 5.21, 115.9, 120.8, 3.80, -4.9, -4.1),
    "F2": (1, -1.61, 1.66, 132.9, 141.2, 3.27, -8.3, -5.9),
    "CO": (2, 7.54, 11.24, 110.4, 112.8, 3.70, -2.4, -2.1),
    "N2": (3, 4.96, 9.90, 106.7, 109.8, 4.94, -3.1, -2.8)}


def read(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return [{k: float(v) if v and v.lstrip("-")[:1].isdigit() else v for k, v in r.items()} for r in csv.DictReader(f)]


def write(name, head, rows):
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    with open(os.path.join(HERE, "extract", name + ".csv"), "w", newline="", encoding="utf-8") as f:
        csv.writer(f, lineterminator="\n").writerows([head.split(), *rows])
    print(name, len(rows), flush=True)


def depths():
    """The depth of the valley from the heats at 25 degrees: to 0 K, then with the lowest vibration."""
    heat = {r["species"]: r for r in read("heats")}
    rows = []
    for v in read("vibrations"):
        m, pair = v["molecule"], ATOMS[v["molecule"]].split()
        cold = sum(heat[a]["heat_of_formation_kj"] - heat[a]["warming_kj"] for a in pair) - heat[m]["heat_of_formation_kj"] + heat[m]["warming_kj"]
        lowest = (v["we"] / 2 - v["wexe"] / 4 + v["weye"] / 8) * CM
        rows.append((m, f"{v['length_pm']:.3f}", f"{(cold + lowest) / KJ:.3f}"))
    return rows


def make(names):
    import numpy as np
    from pyscf import ao2mo, cc, fci, gto, lo, mcscf, scf

    def pair(atoms, r, basis, spin=0, charge=0):
        a, b = atoms.split()
        return gto.M(atom=[(a, (0, 0, 0)), (b, (0, 0, r))], basis=basis, spin=spin, charge=charge, verbose=0)

    def closed(m):
        f = scf.RHF(m)
        f.conv_tol, f.max_cycle = 1e-11, 200
        f.kernel()
        return f

    def two_sets(m):
        """Orbitals that may differ for the two spins, followed down until the solution is stable."""
        f = scf.UHF(m)
        f.conv_tol, f.max_cycle = 1e-11, 200
        f.kernel()
        for _ in range(3):
            before = f.e_tot
            f.kernel(f.make_rdm1(f.stability()[0], f.mo_occ))
            if abs(before - f.e_tot) < 1e-9:
                break
        return f

    def clusters(f, core):
        c = cc.CCSD(f) if isinstance(f, scf.hf.RHF) else cc.UCCSD(f)
        c.frozen = core or None
        c.conv_tol, c.max_cycle = 1e-9, 200
        c.kernel()
        return c.e_tot + c.ccsd_t() if sum(f.mol.nelec) - 2 * core > 2 else c.e_tot

    def atom(s, basis, core):
        f = two_sets(gto.M(atom=s, basis=basis, spin=SPIN[s], verbose=0))
        return (f.e_tot, f.e_tot) if s == "H" else (f.e_tot, clusters(f, core))

    def everything(m, f, triplet=False):
        """All configurations of two electrons: the energy and the table of the coefficients."""
        c = f.mo_coeff
        n = c.shape[1]
        one, two = c.T @ (m.intor("int1e_kin") + m.intor("int1e_nuc")) @ c, ao2mo.kernel(m, c, compact=False).reshape(n, n, n, n)
        solver = fci.direct_spin1.FCI() if triplet else fci.direct_spin0.FCI()
        solver.conv_tol, solver.max_cycle = 1e-11, 200
        e, x = solver.kernel(one, two, n, (2, 0) if triplet else (1, 1))
        return e + m.energy_nuc(), x

    def shares(x):
        return np.sort(np.linalg.eigvalsh(x @ x.T))[::-1]

    def lowest_place(energy, r, h=0.02):
        for _ in range(12):
            y = [energy(t) for t in (r - h, r, r + h)]
            step = max(-0.06, min(0.06, -(y[2] - y[0]) * h / 2 / (y[0] - 2 * y[1] + y[2])))
            r += step
            if abs(step) < 2e-5:
                break
            h = max(0.004, min(h, abs(step)))
        return r

    def bent(r, half):
        return r * math.sin(half), r * math.cos(half)

    WATER = [("O", (0, 0, 0))] + [("H", (0, s * bent(0.9578, math.radians(52.24))[0], bent(0.9578, math.radians(52.24))[1])) for s in (1, -1)]

    def hydrogen():
        basis, rows, kinds = "aug-cc-pVTZ", [], []
        for r in DISTANCES:
            m = pair("H H", r * BOHR, basis)
            f = closed(m)
            e, x = everything(m, f)
            natural = f.mo_coeff @ np.linalg.eigh(x @ x.T)[1][:, ::-1]
            best = None
            for start in (natural, f.mo_coeff):                 # the singlet only, from two starts, and the lower result counts
                q = mcscf.CASSCF(f, 2, 2)
                q.fcisolver = fci.direct_spin0.FCI(m)
                q.conv_tol, q.max_cycle_macro = 1e-10, 200
                q.kernel(start)
                best = q if best is None or q.e_tot < best.e_tot - 1e-9 else best
            two = np.linalg.svd(best.ci)[1] ** 2
            rows.append((r, *(f"{v:.6f}" for v in (f.e_tot, best.e_tot, e)), *(f"{v:.5f}" for v in (*two, *shares(x)[:3]))))
            t = pair("H H", r * BOHR, basis, 2)
            h = pair("He H", r * BOHR, basis, 0, 1)
            fh = closed(h)
            kinds.append((r, *(f"{v:.6f}" for v in (f.e_tot, e, two_sets(t).e_tot, everything(t, scf.ROHF(t).run(), True)[0], fh.e_tot, everything(h, fh)[0]))))
        write("h2-curve", "R_bohr E_one E_two E_all share1_two share2_two share1_all share2_all share3_all", rows)
        write("kinds", "R_bohr H2_one H2_all H2triplet_one H2triplet_all HeH_one HeH_all", kinds)

    def smallest():
        rows = []
        for r in (1.0, 1.2, 1.4, 1.6, 1.8, 2, 2.5, 3, 3.5, 4, 5, 6, 8, 10):
            m = pair("H H", r * BOHR, "sto-3g")
            s, h, g, f = m.intor("int1e_ovlp"), m.intor("int1e_kin") + m.intor("int1e_nuc"), m.intor("int2e"), closed(m)
            rows.append((r, *(f"{v:.6f}" for v in (s[0, 1], h[0, 0], h[0, 1], g[0, 0, 0, 0], g[0, 0, 1, 1], g[0, 0, 0, 1], g[0, 1, 0, 1], f.e_tot, fci.FCI(f).kernel()[0]))))
        write("h2-small", "R_bohr S H11 H12 J1111 J1122 J1112 J1212 E_one E_all", rows)

    def helium():
        r, angles, energies = 0.5, range(-180, 181, 4), []
        rows = [[a] for a in angles]
        t = np.radians(np.array(angles))
        first, second = np.array([[0, 0, r]]), np.stack([r * np.sin(t), 0 * t, r * np.cos(t)], 1)
        for top in range(5):
            m = gto.M(atom="He", basis={"He": [b for b in gto.basis.load("cc-pV5Z", "He") if b[0] <= top]}, verbose=0)
            f = closed(m)
            c = f.mo_coeff
            e, x = everything(m, f)
            a, b = m.eval_gto("GTOval", first) @ c, m.eval_gto("GTOval", second) @ c
            psi = (a @ x @ b.T)[0]
            psi = psi if psi.sum() > 0 else -psi
            for row, v in zip(rows, psi):
                row.append(f"{v:.6f}")
            energies.append((top, c.shape[1], f"{f.e_tot:.7f}", f"{e:.7f}"))
        for row, v in zip(rows, np.abs(a[:, 0] * b[:, 0])):
            row.append(f"{v:.6f}")
        write("cusp", "angle L0 L1 L2 L3 L4 one", rows)
        write("cusp-energy", "L functions E_one E_all", energies)
        write("dodge", "z_bohr one all", look(m, c, x, 0.6, np.arange(-3, 3.001, 0.05)))

    def look(m, c, x, at, z):
        """The chance for electron 2 on the axis when electron 1 is found at the height `at`."""
        a, b = m.eval_gto("GTOval", np.array([[0, 0, at]])) @ c, m.eval_gto("GTOval", np.stack([0 * z, 0 * z, z], 1)) @ c
        both = (a @ x @ b.T)[0] ** 2 / (a @ x @ x.T @ a.T)[0, 0]
        return [(f"{p:.2f}", f"{q:.6f}", f"{s:.6f}") for p, q, s in zip(z, b[:, 0] ** 2, both)]

    def decide():
        rows = []
        for r in (1.4, 6.0):
            m = pair("H H", r * BOHR, "aug-cc-pVTZ")
            f = closed(m)
            rows += [(r, *q) for q in look(m, f.mo_coeff, everything(m, f)[1], 0.0, np.arange(-4, r + 4.001, 0.05))]
        write("decide", "R_bohr z_bohr one all", rows)

    def ions():
        """The set of helium, made narrower or wider with the square of the size of the cloud."""
        rows, base = [], gto.basis.load("aug-cc-pV5Z", "He")
        for z, s in enumerate(("H", "He", "Li", "Be", "B", "C"), 1):
            k = ((z - 5 / 16) / (2 - 5 / 16)) ** 2
            m = gto.M(atom=s, basis={s: [[q[0]] + [[p[0] * k, *p[1:]] for p in q[1:]] for q in base]}, charge=z - 2, verbose=0)
            f = closed(m)
            e, x = everything(m, f)
            rows.append((z, m.nao, f"{f.e_tot:.6f}", f"{e:.6f}", f"{shares(x)[0]:.5f}"))
        write("two-electron-ions", "Z functions E_one E_all share1", rows)

    def configurations():
        """Fluorine with two configurations in the pair of its bond, and beryllium with 2s2 and the three 2p2. The best orbitals for each mixture."""
        open_atom = scf.ROHF(gto.M(atom="F", basis="cc-pVTZ", spin=1, verbose=0)).run(conv_tol=1e-11)
        f, best = closed(pair("F F", 1.41193, "cc-pVTZ")), None
        for i in range(4, 9):                                   # which filled orbital is the bond: try each of the upper ones
            order = [k for k in range(f.mo_coeff.shape[1]) if k != i]
            order.insert(8, i)
            q = mcscf.CASSCF(f, 2, 2)
            q.fcisolver = fci.direct_spin0.FCI(f.mol)
            q.conv_tol, q.max_cycle_macro = 1e-9, 200
            q.kernel(f.mo_coeff[:, order])
            best = q if best is None or q.e_tot < best.e_tot - 1e-9 else best
        two = np.linalg.svd(best.ci)[1] ** 2
        g = closed(gto.M(atom="Be", basis="cc-pVTZ", verbose=0))
        q = mcscf.CASSCF(g, 4, 2)
        q.fcisolver = fci.direct_spin0.FCI(g.mol)
        q.conv_tol = 1e-10
        q.kernel()
        s = shares(q.ci)
        write("two-configurations", "molecule E_one E_two E_atoms share1 share2", [
            ("F2", *(f"{v:.7f}" for v in (f.e_tot, best.e_tot, 2 * open_atom.e_tot)), *(f"{v:.5f}" for v in two)),
            ("Be", f"{g.e_tot:.7f}", f"{q.e_tot:.7f}", "", f"{s[0]:.5f}", f"{s[1:].sum():.5f}")])

    def ethene():
        half, y, x = 1.339 / 2, *bent(1.086, math.radians(180 - 121.2))
        m = gto.M(atom=[("C", (s * half, 0, 0)) for s in (1, -1)] + [("H", (s * (half + x), t * y, 0)) for s in (1, -1) for t in (1, -1)], basis="cc-pVTZ", verbose=0)
        c = lo.Boys(m, closed(m).mo_coeff[:, 2:8]).kernel()
        middle = np.einsum("pi,pq,qi->i", c, m.intor("int1e_r")[0], c) * BOHR
        c = c[:, abs(middle) < 0.05]
        assert c.shape[1] == 2
        line = np.arange(-1.8, 1.801, 0.06)
        v = m.eval_gto("GTOval", np.array([(p, 0, q) for q in line for p in line]) / BOHR) @ c
        v = v * np.sign(v[np.abs(v).argmax(0), (0, 1)])
        write("ethene", "x_angstrom z_angstrom bent1 bent2", [(f"{p:.2f}", f"{q:.2f}", *(f"{u:.5f}" for u in w)) for (p, q), w in zip(((p, q) for q in line for p in line), v)])

    def bonds():
        basis = "cc-pVTZ"
        free = {s: atom(s, basis, CORE[s]) for s in ("H", "C", "N", "O", "F", "Cl")}
        write("atoms-vtz", "atom E_one E_cc", [(s, *(f"{v:.8f}" for v in e)) for s, e in free.items()])
        rows = []
        for v in read("vibrations"):
            name, r = v["molecule"], v["length_pm"] / 100
            a, b = ATOMS[name].split()

            def at(x):
                return two_sets(pair(ATOMS[name], x, basis, 2)) if name == "O2" else closed(pair(ATOMS[name], x, basis))

            f = at(r)
            e = f.e_tot, clusters(f, CORE[a] + CORE[b])
            place = lowest_place(lambda x: at(x).e_tot, r), lowest_place(lambda x: clusters(at(x), CORE[a] + CORE[b]), r)
            rows.append((name, f"{r:.6f}", *(f"{x:.8f}" for x in e), *(f"{(free[a][i] + free[b][i] - e[i]) * EV:.4f}" for i in (0, 1)), *(f"{100 * x:.3f}" for x in place), f.mol.nao))
        write("bonds", "molecule R_angstrom E_one E_cc D_one_eV D_cc_eV R_one_pm R_cc_pm functions", rows)

    def fluorine():
        basis, rows = "cc-pVTZ", []
        free = atom("F", basis, 1)
        for r in np.r_[1.1:1.7:0.05, 1.7:2.5:0.1, 2.5:4.01:0.25]:
            m = pair("F F", r, basis)
            f = closed(m)
            o, n, best = f.mo_coeff, 9, f.e_tot
            for i in range(n - 4, n):                           # turn each of the last filled orbitals a little into the lowest empty one
                up, down = o[:, :n].copy(), o[:, :n].copy()
                up[:, i], down[:, i] = (math.cos(0.7) * o[:, i] + s * math.sin(0.7) * o[:, n] for s in (1, -1))
                u = scf.UHF(m)
                u.conv_tol, u.max_cycle = 1e-10, 300
                u.kernel(np.array([up @ up.T, down @ down.T]))
                best = min(best, u.e_tot)
            rows.append((f"{r:.4f}", *(f"{x * EV:.5f}" for x in (f.e_tot - 2 * free[0], best - 2 * free[0], clusters(f, 2) - 2 * free[1]))))
        write("f2-curve", "R_angstrom one_eV one_two_sets_eV cc_eV", rows)

    def dipole():
        """The slope of the energy in a small electric field. Plus means: the minus end is at the carbon."""
        rows, step = [], 0.002
        for r in (0.95, 1.0, 1.05, 1.1, 1.128323, 1.15, 1.2, 1.25, 1.3, 1.4):
            m = pair("C O", r, "aug-cc-pVTZ")
            z, h = m.intor("int1e_r")[2], m.intor("int1e_kin") + m.intor("int1e_nuc")

            def energy(field):
                f = scf.RHF(m)
                f.get_hcore = lambda *_: h + field * z
                f.conv_tol = 1e-12
                f.kernel()
                return f.e_tot, clusters(f, 2)

            nuclei = sum(q * p[2] for q, p in zip(m.atom_charges(), m.atom_coords()))
            rows.append((r, *(f"{(nuclei - (a - b) / (2 * step)) * DEBYE:.4f}" for a, b in zip(energy(step), energy(-step)))))
        write("co-dipole", "R_angstrom one_debye cc_debye", rows)

    def water():
        m = gto.M(atom=WATER, basis="6-31G", verbose=0)
        f = closed(m)
        c = f.mo_coeff
        s = fci.direct_spin1.FCI()
        s.conv_tol, s.max_cycle = 1e-9, 200
        e, x = s.kernel(c.T @ f.get_hcore() @ c, ao2mo.kernel(m, c), 13, (5, 5))
        v = np.sort((x**2).ravel())[::-1]
        total = np.cumsum(v)
        places = sorted({round(10**t) for t in np.arange(0, math.log10(len(v)), 0.05)} | {len(v)})
        write("water-weights", "rank weight sum", [(i, f"{v[i - 1]:.4e}", f"{total[i - 1]:.8f}") for i in places])
        write("water-energy", "functions determinants E_one E_all n_above_1e-3 n_above_1e-4 n_above_1e-6 n_for_99 n_for_999",
              [(13, len(v), f"{f.e_tot:.6f}", f"{e + m.energy_nuc():.6f}", *(int((v > t).sum()) for t in (1e-3, 1e-4, 1e-6)), *(int(np.searchsorted(total, t)) + 1 for t in (0.99, 0.999)))])

    def beryllium():
        """All configurations of the four outer electrons. `cp`: each atom also has the functions of the other one."""
        basis, rows = "cc-pVTZ", []

        def outer(m, core):
            f = closed(m)
            q = mcscf.CASCI(f, m.nao - core, sum(m.nelec) - 2 * core)
            q.fcisolver = fci.direct_spin0.FCI()
            q.fcisolver.conv_tol, q.fcisolver.max_cycle = 1e-9, 200
            return f.e_tot, q.kernel()[0]

        free = outer(gto.M(atom="Be", basis=basis, verbose=0), 1)
        for r in (2.0, 2.2, 2.4, 2.5, 2.6, 2.8, 3.0, 3.25, 3.5, 3.75, 4, 4.5, 5, 6, 8):
            both, ghost = outer(pair("Be Be", r, basis), 2), outer(gto.M(atom=[("Be", (0, 0, 0)), ("ghost-Be", (0, 0, r))], basis=basis, verbose=0), 1)
            rows.append((r, *(f"{(both[i] - 2 * a[i]) * EV * 1000:.3f}" for a in (free, ghost) for i in (0, 1))))
        write("be2", "R_angstrom one_meV all_meV one_cp_meV all_cp_meV", rows)

    def atoms():
        """All electrons take part. The rest is laid from the two sets to an endless one, with the third power of 3 and 4."""
        rows = []
        for s in ("He", "Li", "Be", "B", "C", "N", "O", "F", "Ne"):
            e = [atom(s, ("cc-p" if s == "He" else "cc-pC") + size, 0) for size in ("VTZ", "VQZ")]
            rest = [b - a for a, b in e]
            rows.append((s, *(f"{v:.7f}" for q in e for v in q), f"{-(64 * rest[1] - 27 * rest[0]) / 37 * EV:.3f}"))
        write("atoms-rest", "atom one_T cc_T one_Q cc_Q rest_eV", rows)

    def molecules():
        rows = []
        for name in ("H2O", "HF", "N2"):
            place = WATER if name == "H2O" else [(s, (0, 0, k * {"HF": 0.916808, "N2": 1.097685}[name])) for k, s in enumerate(ATOMS[name].split())]
            e = []
            for size in ("VTZ", "VQZ"):
                m = gto.M(atom=place, basis={s: gto.basis.load(("cc-p" if s == "H" else "cc-pC") + size, s) for s in {q[0] for q in place}}, verbose=0)
                f = closed(m)
                e.append((f.e_tot, clusters(f, 0)))
            rest = [b - a for a, b in e]
            rows.append((name, *(f"{v:.7f}" for q in e for v in q), f"{-(64 * rest[1] - 27 * rest[0]) / 37 * EV:.3f}"))
        write("molecules-rest", "molecule one_T cc_T one_Q cc_Q rest_eV", rows)

    def reactions():
        t, third = 1.0870 / math.sqrt(3), 2 * math.pi / 3
        y, z = bent(1.091, math.radians(180 - 110.9))
        places = {
            "CH4": ([("C", (0, 0, 0))] + [("H", (t * a, t * b, t * a * b)) for a in (1, -1) for b in (1, -1)], 0, 1),
            "CH3": ([("C", (0, 0, 0))] + [("H", (1.079 * math.cos(k * third), 1.079 * math.sin(k * third), 0)) for k in range(3)], 1, 1),
            "H2": ([("H", (0, 0, 0)), ("H", (0, 0, 0.74144))], 0, 0),
            "C2H6": ([("C", (0, 0, s * 0.768)) for s in (1, -1)] + [("H", (s * y * math.cos(k * third), s * y * math.sin(k * third), s * (0.768 + z))) for s in (1, -1) for k in range(3)], 0, 2)}
        rows = []
        for name, (place, spin, core) in places.items():
            m = gto.M(atom=place, basis="cc-pVTZ", spin=spin, verbose=0)
            f = two_sets(m) if spin else closed(m)
            rows.append((name, f"{f.e_tot:.7f}", f"{clusters(f, core):.7f}"))
        write("reactions", "molecule E_one E_cc", rows)

    known = {f.__name__: f for f in (hydrogen, smallest, helium, decide, ions, ethene, bonds, fluorine, dipole, water, beryllium, atoms, molecules, reactions, configurations)}
    for name in names or known:
        known[name]()


def check():
    faults = 0

    def near(what, value, printed, digits):
        nonlocal faults
        if abs(value - printed) > 0.51 * 10.0**-digits:
            print(f"fault: {what} is {value:.6f}, and the chapter prints {printed}")
            faults += 1

    def table(name, key):
        return {r[key]: r for r in read(name)}

    measured, found = table("measured", "molecule"), table("bonds", "molecule")
    for (m, length, depth), printed in zip(depths(), (4.7, 5.2, 9.9, 11.2, 6.1, 4.6, 1.7, 2.5)):
        near(f"the length of {m}", measured[m]["length_pm"], float(length), 3)
        near(f"the computed depth of {m}", measured[m]["depth_eV"], float(depth), 3)
        near(f"the depth of {m}", measured[m]["depth_eV"], printed, 1)
    for m, one, cluster in (("N2", 5.0, 9.4), ("CO", 7.5, 10.9), ("HF", 4.2, 5.9), ("F2", -1.6, 1.5)):
        near(f"one determinant for {m}", found[m]["D_one_eV"], one, 1)
        near(f"coupled clusters for {m}", found[m]["D_cc_eV"], cluster, 1)
    sums = [0, 0]
    for m, (pairs, one, true, short, long, gone, less, percent) in LAB.items():
        near(f"{m}: strength, computed", found[m]["D_one_eV"], one, 2)
        near(f"{m}: strength, measured", measured[m]["depth_eV"], true, 2)
        near(f"{m}: length, computed", found[m]["R_one_pm"], short, 1)
        near(f"{m}: length, measured", measured[m]["length_pm"], long, 1)
        near(f"{m}: missing strength", true - one, gone, 2)             # the chapter takes the rounded numbers of its own table
        near(f"{m}: error of the length", short - long, less, 1)
        near(f"{m}: the same in percent", 100 * (short - long) / long, percent, 1)
        if abs(found[m]["R_cc_pm"] - long) > 1 and m != "Cl2":
            print(f"fault: the chapter says that coupled clusters give the length of {m} within one picometre")
            faults += 1
        sums = [sums[0] + pairs * pairs, sums[1] + pairs * gone]
    near("coupled clusters make Cl2 too long, in pm", found["Cl2"]["R_cc_pm"] - measured["Cl2"]["length_pm"], 3, 0)
    near("the slope of the line", sums[1] / sums[0], 1.9, 1)
    curve = table("co-dipole", "R_angstrom")[1.128323]
    near("the dipole of CO, by one determinant and by coupled clusters", curve["cc_debye"] - curve["one_debye"], 0.4, 1)
    if not curve["one_debye"] < 0 < curve["cc_debye"]:
        print("fault: the chapter says that one determinant turns the dipole of CO round")
        faults += 1
    near("the lowest place of F2, in pm", found["F2"]["R_one_pm"], 133, 0)
    if min(r["one_eV"] for r in read("f2-curve")) < 0:
        print("fault: the chapter says that the whole valley of F2 lies above two atoms")
        faults += 1
    water, weights = read("water-energy")[0], table("water-weights", "rank")
    near("the determinants of water in 6-31G", water["determinants"], math.comb(13, 5) ** 2, 0)
    near("the first weight of water in percent", 100 * weights[1]["weight"], 95.5, 1)
    near("the second weight of water in percent", 100 * weights[2]["weight"], 0.3, 1)
    near("the weights for 99 percent", water["n_for_99"], 106, 0)
    near("the weights for 99.9 percent", water["n_for_999"], 463, 0)
    for r, printed in zip(read("two-electron-ions"), (1.08, 1.13, 1.17, 1.19, 1.20, 1.21)):
        near(f"the rest of two electrons at the charge {r['Z']:.0f}", (r["E_one"] - r["E_all"]) * EV, printed, 2)
    # DATA
    curve = table("h2-curve", "R_bohr")
    for r, one, two in ((10, -0.7676, -0.9996),):
        near(f"H2 at {r} bohr, one determinant", curve[r]["E_one"], one, 4)
        near(f"H2 at {r} bohr, two configurations", curve[r]["E_two"], two, 4)
    near("the gap at 1.4 bohr", (curve[1.4]["E_one"] - curve[1.4]["E_all"]) * EV, 1.1, 1)
    near("what two configurations bring at 1.4 bohr", (curve[1.4]["E_one"] - curve[1.4]["E_two"]) * EV, 0.5, 1)
    near("the gap at 3 bohr", (curve[3]["E_one"] - curve[3]["E_all"]) * EV, 1.8, 1)
    near("the share at 1.4 bohr in percent", 100 * curve[1.4]["share2_two"], 1, 0)
    near("the share at 3 bohr in percent", 100 * curve[3]["share2_two"], 11, 0)
    near("the share at 10 bohr", curve[10]["share2_two"], 0.5, 2)
    small = table("h2-small", "R_bohr")
    for r, printed in ((1.4, (-1.1167, 0.4606, 0.1813, 0.013, 3)), (2, None), (4, (-0.7611, -0.5590, 0.2651, 0.32, 2)), (10, (-0.5960, -0.5958, 0.3373, 0.4998, 4))):
        q = small[r]
        s, up, push = q["S"], (q["H11"] - q["H12"]) / (1 - q["S"]), q["J1111"] + q["J1122"] - 4 * q["J1112"] + 2 * q["J1212"]
        first, second, tie = q["E_one"], 2 * up + push / (2 * (1 - s) ** 2) + 1 / r, (q["J1111"] - q["J1122"]) / (2 * (1 - s * s))
        d = (second - first) / 2
        near(f"the two by two table at {r} bohr", (first + second) / 2 - math.hypot(d, tie), q["E_all"], 5)
        if printed:
            for what, value, p in zip(("E1", "E2", "K12"), (first, second, tie), printed):
                near(f"{what} at {r} bohr", value, p, 4)
            near(f"the share at {r} bohr in the smallest set", (1 - d / math.hypot(d, tie)) / 2, printed[3], printed[4])
    near("the second configuration at 1.4 bohr", small[1.4]["E_one"] - small[1.4]["E_all"], 0.0206, 4)
    near("the second configuration at 2 bohr", small[2]["E_one"] - small[2]["E_all"], 0.0393, 4)
    rest, rule = table("atoms-rest", "atom"), []
    for n, (a, printed) in enumerate(zip(("He", "Li", "Be", "B", "C", "N", "O", "F", "Ne"), (1.15, 1.23, 2.58, 3.30, 4.14, 5.06, 6.79, 8.69, 10.68)), 2):
        q = rest[a]
        near(f"the rest of {a} from its two sets", -(64 * (q["cc_Q"] - q["one_Q"]) - 27 * (q["cc_T"] - q["one_T"])) / 37 * EV, q["rest_eV"], 3)
        near(f"the rest of {a}", q["rest_eV"], printed, 2)
        singles = 3 - abs(3 - (n - 4)) if n > 4 else n % 2      # electrons without a partner
        rule.append(1.15 * (n - singles) / 2 + 0.85 * max(n - 4, 0) - q["rest_eV"])
    if max(map(abs, rule)) > 0.3:
        print("fault: the solution says that the rule is wrong by no more than 0.3 eV")
        faults += 1
    near("the jump from lithium to beryllium", rest["Be"]["rest_eV"] - rest["Li"]["rest_eV"], 1.35, 2)
    pair_of = table("two-configurations", "molecule")
    near("the strength of F2 with two configurations", (pair_of["F2"]["E_atoms"] - pair_of["F2"]["E_two"]) * EV, 0.7, 1)
    near("the first weight of beryllium", pair_of["Be"]["share1"], 0.9, 1)
    near("the other weights of beryllium", pair_of["Be"]["share2"], 0.1, 1)
    pair = read("be2")
    if min(r["one_cp_meV"] for r in pair) < 0:
        print("fault: the solution says that one determinant has no valley for two beryllium atoms")
        faults += 1
    best = min(pair, key=lambda r: r["all_cp_meV"])
    near("the place of the valley of two beryllium atoms, in pm", 100 * best["R_angstrom"], 250, 0)
    near("its depth, in eV", -best["all_cp_meV"] / 1000, 0.08, 2)
    hold = table("molecules-rest", "molecule")
    for m, printed in (("H2O", 10.1), ("HF", 10.6), ("N2", 15)):
        q = hold[m]
        near(f"the rest of {m} from its two sets", -(64 * (q["cc_Q"] - q["one_Q"]) - 27 * (q["cc_T"] - q["one_T"])) / 37 * EV, q["rest_eV"], 3)
        near(f"the rest of {m}", q["rest_eV"], printed, 0 if printed == 15 else 1)
    go = table("reactions", "molecule")
    lost = {m: (q["E_one"] - q["E_cc"]) * EV for m, q in go.items()}
    if not 1 < lost["C2H6"] - 2 * lost["CH3"] < 2:
        print("fault: the chapter says that a broken pair of ethane costs 1 to 2 eV")
        faults += 1
    if not 0.15 < abs(2 * lost["CH4"] - lost["C2H6"] - lost["H2"]) < 0.8:
        print("fault: the chapter says some tenths of an electronvolt for ethane and hydrogen")
        faults += 1
    dodge = table("dodge", "z_bohr")
    near("the second electron on the far side, in percent", 100 * (dodge[-0.6]["all"] / dodge[-0.6]["one"] - 1), 14, 0)
    if dodge[0.6]["all"] / dodge[0.6]["one"] > 2 / 3:
        print("fault: the chapter says that more than a third is gone at the mark")
        faults += 1
    for (m, n), printed in {(24, 5): 1.8e9, (48, 10): 4.3e19, (72, 15): 1.3e30, (114, 21): 1.85e45}.items():
        near(f"the determinants for {n} pairs in {m} orbitals", math.log10(math.comb(m, n) ** 2 / printed), 0, 1.6)
    print("faults:", faults)
    return faults


def main(args):
    if args == ["--measured"]:
        write("measured", "molecule length_pm depth_eV", depths())
    elif args[:1] == ["--make"]:
        make(args[1:])
    elif args != ["--check"]:
        print(__doc__)
        return 2
    return 1 if check() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
