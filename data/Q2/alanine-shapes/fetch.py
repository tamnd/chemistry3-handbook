#!/usr/bin/env python3
"""The shapes of the neutral molecule alanine: a search by rule and one by chance, then better and better methods. For Chapters 7 and 13 of volume Q2.

usage:
  python fetch.py --check        check the tables. Only the standard library, no network
  python fetch.py --cheap XTB    the search with MMFF94 (RDKit) and GFN2-xTB (the program XTB), some minutes
  python fetch.py --make         B3LYP-D4 and MP2 with PySCF for the shapes that GFN2-xTB left. A stopped run goes on where it ended
"""

import csv
import math
import os
import random
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.4996                                    # kJ/mol for one hartree
CAL = 4.184
MASS = {"H": 1.00782503, "C": 12.0, "N": 14.0030740, "O": 15.9949146}
TURN = 505379.0                                   # MHz u angstrom^2: h / (8 pi^2)
# The molecule by hand: the atoms and who is bound to whom. 0 N, 1 C with the methyl group 2, 3 C of the acid, 4 O with a double bond, 5 O with a hydrogen
ATOMS = ["N", "C", "C", "C", "O", "O", "H", "H", "H", "H", "H", "H", "H"]
BONDS = [(0, 1, 1), (1, 2, 1), (1, 3, 1), (3, 4, 2), (3, 5, 1), (0, 6, 1), (0, 7, 1), (1, 8, 1), (2, 9, 1), (2, 10, 1), (2, 11, 1), (5, 12, 1)]
TURNS = ((6, 0, 1, 3), (0, 1, 3, 4), (4, 3, 5, 12))     # the three angles that make the shapes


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


def places(level, shape):
    return [tuple(float(r[a + "_angstrom"]) for a in "xyz") for r in table("shapes") if (r["level"], r["shape"]) == (level, str(shape))]


def keep(level, shape, x):
    rows = [list(r.values()) for r in table("shapes") if (r["level"], r["shape"]) != (level, str(shape))]
    write("shapes", ["level", "shape", "atom", "x_angstrom", "y_angstrom", "z_angstrom"], rows + [[level, shape, a] + [f"{v:.5f}" for v in p] for a, p in zip(ATOMS, x)])


def angle(x, four):
    a, b, c, d = (x[i] for i in four)
    u, v, w = ([q - p for p, q in zip(s, t)] for s, t in ((a, b), (b, c), (c, d)))
    def cross(p, q):
        return [p[1] * q[2] - p[2] * q[1], p[2] * q[0] - p[0] * q[2], p[0] * q[1] - p[1] * q[0]]
    def dot(p, q):
        return sum(i * j for i, j in zip(p, q))
    n, m = cross(u, v), cross(v, w)
    return math.degrees(math.atan2(math.sqrt(dot(v, v)) * dot(u, m), dot(n, m)))


def constants(x):
    """The three rotational constants in MHz, from the moments of inertia."""
    mass = [MASS[a] for a in ATOMS]
    mid = [sum(m * p[k] for m, p in zip(mass, x)) / sum(mass) for k in range(3)]
    y = [[p[k] - mid[k] for k in range(3)] for p in x]
    t = [[sum(m * ((sum(v * v for v in p) if i == j else 0) - p[i] * p[j]) for m, p in zip(mass, y)) for j in range(3)] for i in range(3)]
    q = (t[0][0] + t[1][1] + t[2][2]) / 3                                       # the three roots of a symmetric table, with a cosine
    p = math.sqrt((sum((t[i][i] - q) ** 2 for i in range(3)) + 2 * (t[0][1] ** 2 + t[0][2] ** 2 + t[1][2] ** 2)) / 6)
    b = [[(t[i][j] - (q if i == j else 0)) / p for j in range(3)] for i in range(3)]
    d = (b[0][0] * (b[1][1] * b[2][2] - b[1][2] * b[2][1]) - b[0][1] * (b[1][0] * b[2][2] - b[1][2] * b[2][0]) + b[0][2] * (b[1][0] * b[2][1] - b[1][1] * b[2][0])) / 2
    phi = math.acos(max(-1.0, min(1.0, d))) / 3
    return sorted((TURN / (q + 2 * p * math.cos(phi + 2 * math.pi * k / 3)) for k in range(3)), reverse=True)


def molecule():
    from rdkit import Chem

    m = Chem.RWMol()
    for a in ATOMS:
        m.AddAtom(Chem.Atom(a))
    for i, j, k in BONDS:
        m.AddBond(i, j, {1: Chem.BondType.SINGLE, 2: Chem.BondType.DOUBLE}[k])
    for a in m.GetAtoms():
        a.SetNoImplicit(True)
    m = m.GetMol()
    Chem.SanitizeMol(m)
    for tag in (Chem.ChiralType.CHI_TETRAHEDRAL_CW, Chem.ChiralType.CHI_TETRAHEDRAL_CCW):
        m.GetAtomWithIdx(1).SetChiralTag(tag)
        Chem.AssignStereochemistry(m, cleanIt=True, force=True)
        if m.GetAtomWithIdx(1).GetProp("_CIPCode") == "S":                        # the form that is in proteins
            return m


def cheap(program):
    from rdkit.Chem import AllChem
    from rdkit.Chem import rdForceFieldHelpers as F
    from rdkit.Chem import rdMolTransforms as T

    m = molecule()
    p = F.MMFFGetMoleculeProperties(m)
    chance = list(AllChem.EmbedMultipleConfs(m, 100, randomSeed=5))
    ends = []
    for i in chance:
        first = m.GetConformer(i).GetPositions()
        ends.append(["chance"] + [angle(first, t) for t in TURNS] + [i])
    for a in (60, 180, 300):
        for b in (0, 60, 120, 180, 240, 300):
            for c in (0, 180):
                i = m.AddConformer(m.GetConformer(chance[0]), assignId=True)
                for t, v in zip(TURNS, (a, b, c)):
                    T.SetDihedralDeg(m.GetConformer(i), *t, float(v))
                ends.append(["rule", a, b, c, i])
    seen, rows = [], []
    for kind, a, b, c, i in ends:
        f = F.MMFFGetMoleculeForceField(m, p, confId=i)
        f.Minimize(maxIts=20000, forceTol=1e-6, energyTol=1e-9)
        x = [tuple(q) for q in m.GetConformer(i).GetPositions()]
        e, turn = f.CalcEnergy() * CAL, constants(x)
        same = next((s for s in seen if abs(s[0] - e) < 0.02 and max(abs(u / v - 1) for u, v in zip(s[1], turn)) < 0.002), None)
        if same is None:
            seen.append(same := [e, turn, x])
        rows.append([kind, a, b, c, same])
    order = sorted(seen, key=lambda s: s[0])
    count = {}
    out = []
    for kind, a, b, c, s in rows:
        count[kind] = count.get(kind, 0) + 1
        out.append([kind, count[kind]] + ["%.0f" % (v if v <= 180 else v - 360) for v in (a, b, c)] + [1 + order.index(s), f"{s[0] - order[0][0]:.2f}"])
    write("starts", ["kind", "start", "turn_N_deg", "turn_C_deg", "turn_O_deg", "end", "MMFF94_kJ_mol"], out)
    levels = []
    for n, s in enumerate(order, 1):
        keep("MMFF94", n, s[2])
        e, g, x = xtb(program, s[2], ["--ohess", "tight"])
        keep("GFN2-xTB", n, x)
        levels.append([n, f"{s[0] - order[0][0]:.2f}", f"{e:.6f}", f"{g:.6f}"])
        print(*levels[-1], [round(v) for v in constants(x)], [round(angle(x, t)) for t in TURNS], flush=True)
    write("cheap", ["shape", "MMFF94_kJ_mol", "GFN2_Eh", "GFN2_G298_Eh"], levels)
    # The curve of the turn about the bond between C and the acid group, in both directions, with the other parts free
    curve = []
    for hydroxyl in (0, 180):
        x = min((places("GFN2-xTB", n) for n in range(1, len(order) + 1) if abs(abs(angle(places("GFN2-xTB", n), TURNS[2])) - hydroxyl) < 40),
                key=lambda y: xtb(program, y, [])[0])
        begin = round(angle(x, TURNS[1]) / 15) * 15
        for direction in (1, -1):
            y = x
            for step in range(25):
                v = begin + direction * 15 * step
                y = xtb(program, y, ["--opt", "tight"], (TURNS[1], v))[2]
                curve.append([hydroxyl, direction, (v + 180) % 360 - 180, f"{xtb(program, y, [])[0]:.6f}"])
    write("turn", ["turn_O_deg", "direction", "turn_C_deg", "GFN2_Eh"], curve)


def xtb(program, x, args, hold=None):
    """Energy, Gibbs energy at 298.15 K and 1 bar (None without --ohess), and the places after the run."""
    with tempfile.TemporaryDirectory() as d:
        with open(os.path.join(d, "a.xyz"), "w", encoding="utf-8") as f:
            f.write(f"{len(x)}\n\n" + "".join("{} {:.8f} {:.8f} {:.8f}\n".format(a, *p) for a, p in zip(ATOMS, x)))
        if hold:
            with open(os.path.join(d, "hold.inp"), "w", encoding="utf-8") as f:
                f.write("$constrain\n  force constant=1.0\n  dihedral: {}, {:.3f}\n$end\n".format(", ".join(str(i + 1) for i in hold[0]), hold[1]))
            args = args + ["--input", "hold.inp"]
        r = subprocess.run([program, "a.xyz", "--gfn", "2"] + args, cwd=d, capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS="1"), check=False).stdout
        def last(words):
            v = [float(line.split()[-3]) for line in r.split("\n") if words in line]
            return v[-1] if v else None
        end = os.path.join(d, "xtbopt.xyz")
        if os.path.exists(end):
            with open(end, encoding="utf-8") as f:
                x = [tuple(float(v) for v in line.split()[1:4]) for line in f.read().split("\n")[2:2 + len(x)]]
        return last("TOTAL ENERGY"), last("TOTAL FREE ENERGY"), x


def different():
    """The shapes that GFN2-xTB left: the number of a shape that fell into an earlier one stands beside it."""
    out, same = [], {}
    for r in table("cheap"):
        e, c = float(r["GFN2_Eh"]) * KJ, constants(places("GFN2-xTB", r["shape"]))
        old = next((s for s in out if abs(s[1] - e) < 0.02 and max(abs(u / v - 1) for u, v in zip(s[2], c)) < 0.005), None)
        same[r["shape"]] = old[0] if old else r["shape"]
        if not old:
            out.append((r["shape"], e, c))
    return same


def make():
    from pyscf import dft, gto, lib, mp, scf
    from pyscf.geomopt.geometric_solver import kernel

    lib.num_threads(int(os.environ.get("OMP_NUM_THREADS", "1")))

    def functional(m):
        k = dft.RKS(m).density_fit()
        k.xc, k.disp, k.conv_tol = "b3lyp", "d4", 1e-10
        k.grids.level = 4
        return k

    head = ["shape", "dipole_D", "B3LYP_D4_def2_SVP_Eh", "B3LYP_D4_def2_TZVP_Eh", "MP2_def2_TZVP_Eh"]
    rows = [list(r.values()) for r in table("energies")]
    for n in sorted(set(different().values()), key=int):
        if n in {r[0] for r in rows}:
            continue
        m = gto.M(atom=list(zip(ATOMS, places("GFN2-xTB", n))), basis="def2-svp", verbose=0)
        ok, m = kernel(functional(m), maxsteps=100)
        small = functional(m).run()
        x = [tuple(p) for p in m.atom_coords(unit="Angstrom").tolist()]
        m = gto.M(atom=list(zip(ATOMS, x)), basis="def2-tzvp", verbose=0)
        k = functional(m).run()
        f = scf.RHF(m).density_fit().run(conv_tol=1e-10)
        e = mp.MP2(f, frozen=6).run().e_tot                # the six inner pairs stay where they are
        keep("B3LYP-D4", n, x)
        rows.append([n, f"{math.dist((0, 0, 0), k.dip_moment(verbose=0)):.3f}", f"{small.e_tot:.7f}", f"{k.e_tot:.7f}", f"{e:.7f}"])
        print(ok, *rows[-1], [round(v) for v in constants(x)], [round(angle(x, t)) for t in TURNS], flush=True)
        write("energies", head, rows)


def check():
    starts, few = table("starts"), table("cheap")
    assert [sum(r["kind"] == k for r in starts) for k in ("chance", "rule")] == [100, 36]
    assert {r["end"] for r in starts} == {r["shape"] for r in few}
    same = different()
    e = {r["shape"]: r for r in table("energies")}
    assert not e or set(e) == set(same.values())                                # B3LYP-D4 and MP2 are still to come
    for level in ("MMFF94", "GFN2-xTB", "B3LYP-D4"):
        for r in few:
            x = places(level, r["shape"])
            if x:
                assert all(0.9 < math.dist(x[i], x[j]) < 1.6 for i, j, _ in BONDS), (level, r["shape"])
    low = {k: min(float(r[k]) for r in e.values()) for k in ("B3LYP_D4_def2_SVP_Eh", "B3LYP_D4_def2_TZVP_Eh", "MP2_def2_TZVP_Eh") if e}
    first = min(float(r["GFN2_Eh"]) for r in few)
    print("shape  MMFF94  GFN2  B3LYP-D4/SVP  /TZVP  MP2/TZVP  dipole  constants in MHz")
    for r in few:
        n = r["shape"]
        t = [float(r["MMFF94_kJ_mol"]), (float(r["GFN2_Eh"]) - first) * KJ] + ([(float(e[n][k]) - low[k]) * KJ for k in low] if n in e else [])
        x = places("B3LYP-D4", n) or places("GFN2-xTB", n)
        last = (e[n]["dipole_D"] + " D " if n in e else "") + " ".join(f"{v:.0f}" for v in constants(x)) if x else "falls into " + same[n]
        print(n, *(f"{v:.1f}" for v in t), last)
    r = random.Random(1)                                                        # the moments do not change when the molecule is turned
    x, a = places("GFN2-xTB", 1), r.random()
    y = [(p[0] * math.cos(a) - p[1] * math.sin(a), p[0] * math.sin(a) + p[1] * math.cos(a), p[2] + 3) for p in x]
    assert all(abs(u - v) < 1e-6 * u for u, v in zip(constants(x), constants(y)))
    print(f"alanine-shapes: {len(starts)} starts, {len(few)} valleys, {len(e)} with PySCF, all right")


if __name__ == "__main__":
    if "--cheap" in sys.argv:
        cheap(sys.argv[sys.argv.index("--cheap") + 1])
    else:
        if "--make" in sys.argv:
            make()
        check()
