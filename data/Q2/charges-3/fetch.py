#!/usr/bin/env python3
"""Charges by five rules, dipole moments, levels and clouds of the small molecules of Chapter 11 of volume Q2.

usage:
  python fetch.py --check     check the tables. Only the standard library, no network
  python fetch.py --make [N]  compute the tables of extract/ again with PySCF, on one thread; at most N runs, and a stopped one goes on where it was
"""

import csv
import math
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
BOHR = 52.9177210903  # pm
SHAPE = ("B3LYP", "6-31g*")
# places in angstrom from which the walk downhill starts
START = {
    "water": "O 0 0 0; H 0 0.76 0.59; H 0 -0.76 0.59",
    "methanol": "C 0 0 0; O 1.42 0 0; H 1.74 0.90 0; H -0.36 -1.03 0; H -0.36 0.51 0.89; H -0.36 0.51 -0.89",
    "formaldehyde": "C 0 0 0; O 1.21 0 0; H -0.58 0.94 0; H -0.58 -0.94 0",
    "ammonia": "N 0 0 0; H 0.94 0 -0.38; H -0.47 0.814 -0.38; H -0.47 -0.814 -0.38",
    "dimethyl-ether": "O 0 0 0; C 1.17 0.79 0; C -1.17 0.79 0; H 2.03 0.13 0; H 1.21 1.42 0.89; H 1.21 1.42 -0.89; H -2.03 0.13 0; H -1.21 1.42 0.89; H -1.21 1.42 -0.89",
    "acetone": "C 0 0 0; O 0 1.22 0; C 1.29 -0.80 0; C -1.29 -0.80 0; H 2.15 -0.13 0; H 1.33 -1.45 0.88; H 1.33 -1.45 -0.88; H -2.15 -0.13 0; H -1.33 -1.45 0.88; H -1.33 -1.45 -0.88",
    "propane": "C 0 0 0; C 1.28 -0.85 0; C -1.28 -0.85 0; H 0 0.66 0.88; H 0 0.66 -0.88; H 2.17 -0.22 0; H 1.32 -1.50 0.88; H 1.32 -1.50 -0.88; H -2.17 -0.22 0; H -1.32 -1.50 0.88; H -1.32 -1.50 -0.88",
    "butane": "C 0.60 0.49 0; C -0.60 -0.49 0; C 1.93 -0.27 0; C -1.93 0.27 0; H 0.54 1.15 0.88; H 0.54 1.15 -0.88; H -0.54 -1.15 0.88; H -0.54 -1.15 -0.88; "
    "H 2.78 0.42 0; H 2.02 -0.91 0.88; H 2.02 -0.91 -0.88; H -2.78 -0.42 0; H -2.02 0.91 0.88; H -2.02 0.91 -0.88",
    "hydrogen": "H 0 0 0; H 0 0 0.74",
    "nitrogen": "N 0 0 0; N 0 0 1.10",
    "carbon-monoxide": "C 0 0 0; O 0 0 1.13",
    "carbon-dioxide": "C 0 0 0; O 0 0 1.16; O 0 0 -1.16",
    "methane": "C 0 0 0; H 0.63 0.63 0.63; H 0.63 -0.63 -0.63; H -0.63 0.63 -0.63; H -0.63 -0.63 0.63",
    "ethyne": "C 0 0 0.60; C 0 0 -0.60; H 0 0 1.67; H 0 0 -1.67",
    "ethene": "C 0 0 0.665; C 0 0 -0.665; H 0 0.92 1.24; H 0 -0.92 1.24; H 0 0.92 -1.24; H 0 -0.92 -1.24",
}
THREE = ["water", "methanol", "formaldehyde"]
TEN = ["hydrogen", "nitrogen", "carbon-monoxide", "carbon-dioxide", "water", "ammonia", "methane", "ethyne", "ethene", "formaldehyde"]
LARGE = "def2-tzvp"
JOBS = [("charges", b, s) for s in THREE for b in ("sto-3g", "6-31g*", LARGE)]
JOBS += [("charges", LARGE, s) for s in ("ammonia", "dimethyl-ether", "acetone", "propane", "butane")]
JOBS += [("levels", LARGE, s) for s in TEN]
JOBS += [("clouds", LARGE, "all")]
JOBS += [("charges", "aug-cc-pvtz", s) for s in THREE]
JOBS += [("orbitals", "sto-3g", "water")]
RULES = ["Mulliken", "Loewdin", "intrinsic", "Hirshfeld", "field"]
RADIUS = {"H": 1.2, "C": 1.7, "N": 1.55, "O": 1.52}  # angstrom, for the points of the rule "field"
HEAD = {
    "places": ["structure", "atom", "symbol", "x_pm", "y_pm", "z_pm"],
    "charges": ["set", "structure", "atom", "symbol", *RULES],
    "dipoles": ["set", "structure", "functions", "energy_Eh", "x_D", "y_D", "z_D"],
    "fit": ["set", "structure", "atom", "points", "misfit_kJ_per_mol_e", "misfit_when_moved_by_0.1_e"],
    "levels": ["set", "structure", "method", "level", "filled", "energy_eV"],
    "absorption": ["set", "structure", "number", "energy_eV", "strength"],
    "free-atoms": ["set", "symbol", "r_pm", "density_au"],
    "plane": ["set", "structure", "height_pm", "x_pm", "y_pm", "density_au"],
    "bond": ["set", "structure", "x_pm", "density_au"],
    "walls": ["set", "structure", "density_au", "theta_deg", "phi_deg", "r_pm", "potential_kJ_per_mol_e"],
    "functions": ["set", "structure", "function", "atom", "kind", "exponent", "factor"],
    "orbitals": ["set", "structure", "picture", "orbital", "energy_eV", "function", "coefficient"],
}


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def there(name):
    """A table, or no rows if its run is still to come."""
    return table(name) if os.path.exists(os.path.join(HERE, "extract", name + ".csv")) else []


def check():
    q, n = {}, {s: len(p.split(";")) for s, p in START.items()}
    for r in table("charges"):
        q.setdefault((r["set"], r["structure"]), []).append([float(r[k]) for k in RULES])
    wanted = {j[1:] for j in JOBS if j[0] == "charges"}
    assert set(q) <= wanted, "a run that is not in the list"
    for k, rows in q.items():
        assert len(rows) == n[k[1]], (k, "atoms")
        for i, rule in enumerate(RULES):
            total = sum(r[i] for r in rows)
            assert abs(total) < 0.012, (k, rule, "the charges do not add up to zero", total)
    assert {(r["set"], r["structure"]) for r in table("dipoles")} == set(q)
    levels = {(r["structure"], r["method"]) for r in there("levels")}
    assert levels <= {(s, m) for s in TEN for m in ("HF", "B3LYP")}
    walls = {r["structure"] for r in there("walls")}
    assert walls <= set(THREE)
    turned = {}
    for r in table("orbitals"):
        turned.setdefault(r["picture"], {}).setdefault(r["orbital"], []).append(float(r["coefficient"]))
    for picture in ("levels", "pairs"):  # both pictures give the same table P
        c = list(turned[picture].values())
        turned[picture] = [[sum(2 * o[i] * o[j] for o in c) for j in range(7)] for i in range(7)]
    assert all(abs(turned["levels"][i][j] - turned["pairs"][i][j]) < 2e-4 for i in range(7) for j in range(7)), "the two pictures differ"
    print(len(q), "runs with charges, each with the sum zero;", len(levels) // 2, "molecules with levels; two pictures of water with one cloud")
    print("still to come:", len(wanted - set(q)), "runs with charges,", len(TEN) - len(levels) // 2, "with levels,", 0 if walls else 1, "with walls and clouds")


def make():
    import warnings

    import numpy as np
    from pyscf import df, dft, gto, lib, lo, scf
    from pyscf.geomopt.geometric_solver import optimize
    from pyscf.scf import atom_hf
    from scipy.linalg import sqrtm

    warnings.filterwarnings("ignore")
    lib.num_threads(int(os.environ.get("OMP_NUM_THREADS", "1")))
    kjmol = 2625.4996
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    tables = {n: [list(r.values()) for r in table(n)] if os.path.exists(os.path.join(HERE, "extract", n + ".csv")) else [] for n in HEAD}

    def add(name, rows):
        wide = 1 if name == "places" else 2
        old = {tuple(r[:wide]) for r in rows}
        tables[name] = [r for r in tables[name] if tuple(r[:wide]) not in old] + rows
        with open(os.path.join(HERE, "extract", name + ".csv"), "w", encoding="utf-8", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(HEAD[name])
            w.writerows(tables[name])

    def method(name, mol):
        f = scf.RHF(mol) if name == "HF" else dft.RKS(mol, xc="b3lyp")
        f.conv_tol = 1e-10
        return f

    def frame(name, p):
        """Methanol, formaldehyde: atom 1 at zero, atom 2 on x, atom 3 in the plane. Water: the oxygen atom at zero, the mirror plane of the two halves is x z."""
        if name == "water":
            up = (p[1] + p[2]) / 2 - p[0]
            up, side = up / np.linalg.norm(up), p[1] - p[2]
            side = side / np.linalg.norm(side)
            axes = np.array([np.cross(side, up), side, up])
        elif len(p) > 2 and name in THREE:
            x = (p[1] - p[0]) / np.linalg.norm(p[1] - p[0])
            y = p[2] - p[0] - x * ((p[2] - p[0]) @ x)
            y = y / np.linalg.norm(y)
            axes = np.array([x, y, np.cross(x, y)])
        else:
            return p
        return (p - p[0]) @ axes.T

    def shape(name, basis):
        have = [r for r in tables["places"] if r[0] == name]
        if not have:
            mol = gto.M(atom=START[name], basis=SHAPE[1], verbose=0)
            mol = optimize(method("B3LYP", mol).density_fit(), maxsteps=100, convergence_energy=1e-7, convergence_grms=6e-5, convergence_gmax=9e-5, convergence_drms=2.4e-4, convergence_dmax=3.6e-4)
            p = frame(name, mol.atom_coords())
            have = [[name, i + 1, mol.atom_symbol(i), *("%.3f" % (BOHR * c + 0.0) for c in q)] for i, q in enumerate(p)]
            add("places", have)
        return gto.M(atom=[(r[2], [float(c) / BOHR for c in r[3:6]]) for r in have], unit="Bohr", basis=basis, verbose=0)

    def density(mol, dm, at):
        out = []
        for i in range(0, len(at), 20000):
            ao = mol.eval_gto("GTOval", at[i : i + 20000])
            out.append(np.einsum("gi,ij,gj->g", ao, dm, ao, optimize=True))
        return np.concatenate(out)

    def potential(mol, dm, at):
        v = sum(mol.atom_charge(a) / np.linalg.norm(at - mol.atom_coord(a), axis=1) for a in range(mol.natm))
        for i in range(0, len(at), 400):
            v[i : i + 400] -= np.einsum("ijp,ij->p", df.incore.aux_e2(mol, gto.fakemol_for_charges(at[i : i + 400]), intor="int3c2e"), dm)
        return v

    def free(symbol, basis):
        """The table P of a free atom by Hartree-Fock, with its electrons spread evenly over all directions."""
        a = gto.M(atom=[[symbol, (0, 0, 0)]], basis=basis, spin={"H": 1, "C": 2, "N": 3, "O": 2}[symbol], verbose=0)
        _, _, c, o = atom_hf.get_atm_nrhf(a)[symbol]
        return a, (c * o) @ c.T

    def free_density(symbol, basis, r):
        a, d = free(symbol, basis)
        return density(a, d, np.c_[np.zeros(len(r)), np.zeros(len(r)), r])

    def charges(basis, name):
        mol = shape(name, basis)
        f = method("B3LYP", mol)
        f.kernel()
        assert f.converged
        dm, s = f.make_rdm1(), mol.intor("int1e_ovlp")
        z = mol.atom_charges()
        by_atom = lambda m, x: np.array([x[a[2] : a[3]].sum() for a in m.aoslice_by_atom()])  # noqa: E731
        q = {"Mulliken": z - by_atom(mol, np.diag(dm @ s))}
        root = np.real(sqrtm(s))
        q["Loewdin"] = z - by_atom(mol, np.diag(root @ dm @ root))
        c = lo.iao.iao(mol, f.mo_coeff[:, f.mo_occ > 0])
        c = lo.vec_lowdin(c, s)
        q["intrinsic"] = z - by_atom(lo.iao.reference_mol(mol), np.diag(c.T @ s @ dm @ s @ c))
        g = dft.gen_grid.Grids(mol)
        g.level = 5
        g.build()
        rho = density(mol, dm, g.coords)
        parts = {x: free(x, basis) for x in {mol.atom_symbol(i) for i in range(mol.natm)}}
        w = np.array([density(*parts[mol.atom_symbol(i)], g.coords - mol.atom_coord(i)) for i in range(mol.natm)])
        w = w / (w.sum(axis=0) + 1e-40)
        got = (w * rho * g.weights).sum(axis=1)
        q["Hirshfeld"] = z - got * z.sum() / got.sum()
        # the points of the rule "field": four walls around the balls of the atoms, 200 points for each ball
        k = np.arange(200) + 0.5
        up, turn = 1 - k / 100, math.pi * (1 + 5**0.5) * k
        ball = np.c_[np.cos(turn) * np.sqrt(1 - up**2), np.sin(turn) * np.sqrt(1 - up**2), up]
        at = []
        for wide in (1.4, 1.6, 1.8, 2.0):
            size = np.array([RADIUS[mol.atom_symbol(i)] * wide * 100 / BOHR for i in range(mol.natm)])
            for i in range(mol.natm):
                p = mol.atom_coord(i) + ball * size[i]
                at.append(p[np.all([np.linalg.norm(p - mol.atom_coord(j), axis=1) >= size[j] - 1e-6 for j in range(mol.natm)], axis=0)])
        at = np.concatenate(at)
        v = potential(mol, dm, at)
        a = np.array([1 / np.linalg.norm(at - mol.atom_coord(i), axis=1) for i in range(mol.natm)]).T
        n = mol.natm
        m = np.ones((n + 1, n + 1))
        m[:n, :n], m[n, n] = a.T @ a, 0
        back = np.linalg.inv(m)
        q["field"] = (back @ np.r_[a.T @ v, 0])[:n]
        left = ((a @ q["field"] - v) ** 2).sum()
        d = f.dip_moment(verbose=0)
        add("fit", [[basis, name, i + 1, len(at), "%.2f" % (kjmol * math.sqrt(left / len(at))), "%.2f" % (kjmol * math.sqrt((left + 0.01 / back[i, i]) / len(at)))] for i in range(n)])
        add("dipoles", [[basis, name, mol.nao, "%.8f" % f.e_tot, *("%.4f" % (x + 0.0) for x in d)]])
        add("charges", [[basis, name, i + 1, mol.atom_symbol(i), *("%.4f" % (q[r][i] + 0.0) for r in RULES)] for i in range(n)])
        return {r: round(float(q[r][[mol.atom_symbol(i) for i in range(n)].index("O") if "O" in [mol.atom_symbol(i) for i in range(n)] else 0]), 2) for r in RULES}

    def levels(basis, name):
        rows, first = [], []
        for m in ("HF", "B3LYP"):
            mol = shape(name, basis)
            f = method(m, mol)
            f.kernel()
            full = int((f.mo_occ > 0).sum())
            rows += [[basis, name, m, i + 1, int(i < full), "%.3f" % (27.2114 * f.mo_energy[i])] for i in range(full + 1)]
            first.append(round(27.2114 * float(f.mo_energy[full - 1]), 2))
            if m == "B3LYP" and name in ("water", "ethene", "formaldehyde"):
                t = f.TDDFT()
                t.nstates = 4
                t.kernel()
                add("absorption", [[basis, name, i + 1, "%.3f" % (27.2114 * e), "%.4f" % s] for i, (e, s) in enumerate(zip(t.e, t.oscillator_strength()))])
        add("levels", rows)
        return first

    def clouds(basis, _):
        r = np.arange(0, 501, 5.0)
        add("free-atoms", [[basis, x, "%d" % a, "%.4e" % b] for x in "HCNO" for a, b in zip(r, free_density(x, basis, r / BOHR))])
        rows = []
        for name in THREE:
            mol = shape(name, basis)
            f = method("B3LYP", mol)
            f.kernel()
            dm = f.make_rdm1()
            if name == "methanol":
                x, y = np.arange(-240, 361, 10.0), np.arange(-240, 241, 10.0)
                plane = []
                for h in (0, 40, 80, 120, 160):
                    at = np.array([(a, b, h) for b in y for a in x]) / BOHR
                    plane += [[basis, name, h, "%d" % (p[0] * BOHR + 0.5 * np.sign(p[0])), "%d" % (p[1] * BOHR + 0.5 * np.sign(p[1])), "%.3e" % v] for p, v in zip(at, density(mol, dm, at))]
                add("plane", plane)
                line = np.arange(-150, 301, 2.0)
                add("bond", [[basis, name, "%d" % a, "%.4e" % b] for a, b in zip(line, density(mol, dm, np.c_[line, 0 * line, 0 * line] / BOHR))])
            centre = mol.atom_coords()[[i for i in range(mol.natm) if mol.atom_symbol(i) != "H"]].mean(axis=0)
            for wall in (0.001, 0.002) if name == "water" else (0.001,):
                where = [(t, p) for t in range(3, 180, 6) for p in range(0, 360, 6)]
                u = np.array([(math.sin(math.radians(t)) * math.cos(math.radians(p)), math.sin(math.radians(t)) * math.sin(math.radians(p)), math.cos(math.radians(t))) for t, p in where])
                far, near = np.full(len(u), 9.0), np.zeros(len(u))
                step = np.arange(9.0, 0.5, -0.25)  # from outside inward to the first place inside the wall
                found = np.zeros(len(u), bool)
                for s in step:
                    inside = density(mol, dm, centre + s * u) >= wall
                    new = inside & ~found
                    near[new], far[new] = s, s + 0.25
                    found |= inside
                assert found.all()
                for _ in range(18):
                    mid = (near + far) / 2
                    inside = density(mol, dm, centre + mid[:, None] * u) >= wall
                    near, far = np.where(inside, mid, near), np.where(inside, far, mid)
                v = kjmol * potential(mol, dm, centre + near[:, None] * u)
                rows += [[basis, name, wall, *w, "%.1f" % (BOHR * a), "%.1f" % b] for w, a, b in zip(where, near, v)]
        add("walls", rows)
        return len(rows), "places on the walls"

    def orbitals(basis, name):
        mol = shape(name, basis)
        f = method("HF", mol)
        f.kernel()
        k, rows = 0, []
        for sh in range(mol.nbas):  # function = sum of factor * exp(-exponent * r^2), for x, y, z times this coordinate
            kinds, ball = (("s",), 0.28209479177) if mol.bas_angular(sh) == 0 else (("x", "y", "z"), 0.48860251190)
            for kind in kinds:
                k += 1
                rows += [[basis, name, k, mol.bas_atom(sh) + 1, kind, "%.7f" % e, "%.7f" % (ball * x)] for e, x in zip(mol.bas_exp(sh), mol._libcint_ctr_coeff(sh)[:, 0])]
        r = np.array([0.3, 0.7, 0.4])
        for j, v in enumerate(mol.eval_gto("GTOval", r[None])[0]):
            mine = [x for x in rows if x[2] == j + 1]
            d = r - mol.atom_coord(mine[0][3] - 1)
            assert abs(v - sum(float(x[6]) * math.exp(-float(x[5]) * (d @ d)) for x in mine) * (1 if mine[0][4] == "s" else d["xyz".index(mine[0][4])])) < 1e-6
        add("functions", rows)
        c = f.mo_coeff[:, :5]
        r, t = mol.intor("int1e_r"), np.arange(1.0, 17.0).reshape(4, 4)
        p = c[:, 1:] @ np.linalg.qr(np.sin(t))[0]  # a crooked start: a start with a mirror plane stops at a saddle
        for _ in range(200):  # the rule of Boys: turn two at a time until the sum of the squares of the mean places is largest
            most = 0.0
            for i, j in ((1, 0), (2, 0), (2, 1), (3, 0), (3, 1), (3, 2)):
                m = np.einsum("pi,xpq,qj->xij", p[:, [i, j]], r, p[:, [i, j]])
                d, k = (m[:, 0, 0] - m[:, 1, 1]) / 2, m[:, 0, 1]
                t = math.atan2(2 * (d @ k), d @ d - k @ k) / 4
                p[:, [i, j]] = p[:, [i, j]] @ np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
                most = max(most, abs(t))
            if most < 1e-10:
                break
        else:
            raise AssertionError("the turn does not come to rest")
        pairs = np.c_[c[:, 0], p]
        out = [[basis, name, "levels", i + 1, "%.3f" % (27.2114 * f.mo_energy[i]), j + 1, "%.6f" % (c[j, i] + 0.0)] for i in range(5) for j in range(7)]
        out += [[basis, name, "pairs", i + 1, "", j + 1, "%.6f" % (pairs[j, i] + 0.0)] for i in range(5) for j in range(7)]
        add("orbitals", out)
        return round(float(f.e_tot), 6)

    done = {"charges": "charges", "levels": "levels", "clouds": "walls", "orbitals": "orbitals"}
    most = int(sys.argv[2]) if len(sys.argv) > 2 else len(JOBS)
    for kind, basis, name in JOBS:
        if any(r[0] == basis and (name == "all" or r[1] == name) for r in tables[done[kind]]):
            continue
        if not most:
            sys.exit("stopped after the wanted number of runs")
        most -= 1
        t, p = time.time(), time.process_time()
        got = {"charges": charges, "levels": levels, "clouds": clouds, "orbitals": orbitals}[kind](basis, name)
        print(kind, basis, name, got, "%.0f s, processor %.0f s" % (time.time() - t, time.process_time() - p), flush=True)
    check()


if __name__ == "__main__":
    if sys.argv[1:] == ["--check"]:
        check()
    elif sys.argv[1:2] == ["--make"]:
        make()
    else:
        sys.exit(__doc__)
