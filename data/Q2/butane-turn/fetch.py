#!/usr/bin/env python3
"""Butane, turned about its middle bond: the energy by a force field, GFN2-xTB, HF, B3LYP with and without D4, and MP2. For Chapter 7 of volume Q2.

usage:
  python fetch.py --check        check the tables. Only the standard library, no network
  python fetch.py --cheap XTB    the curves by MMFF94 (RDKit) and GFN2-xTB (the program XTB), every 15 degrees, some minutes
  python fetch.py --cut FOLDER   take the shapes of butane, pentane and hexane and their fifteen gaps from the folder ACONF of GMTKN55
  python fetch.py --chains XTB   the same gaps by MMFF94 and GFN2-xTB, and the curve of MMFF94 without its term for the turn, one minute
  python fetch.py --make         six angles with PySCF. A stopped run goes on where it ended
"""

import csv
import math
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
KJ = 2625.4996                                    # kJ/mol for one hartree
CAL = 4.184
CC, CH = 1.53, 1.09                               # the lengths of the first guess, in angstrom
ANGLES = (180, 120, 90, 65, 30, 0)                # 180 and 65 are free to move to their valley, the others are held
METHODS = ("HF", "B3LYP", "B3LYP_D4", "MP2")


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


def chain(turn):
    """The places of the 14 atoms: carbon 0 to 3, then ten hydrogens. `turn` is the angle of the middle bond in degrees."""
    half = math.acos(-1 / 3) / 2
    c, s = math.cos(half), math.sin(half)
    carbon = [(i * CC * s, (i % 2) * CC * c, 0.0) for i in range(4)]
    atoms, hydrogen = [("C", p) for p in carbon], []
    for i, (x, y, z) in enumerate(carbon):
        up = 1 if i % 2 else -1
        hydrogen += [(i, (x, y + up * CH * c, z + side * CH * s)) for side in (1, -1)]
        if i in (0, 3):
            hydrogen.append((i, (x + (-1 if i == 0 else 1) * CH * s, y - up * CH * c, z)))
    # the second half is turned about the line from carbon 1 to carbon 2
    a, b = carbon[1], carbon[2]
    axis = [(q - p) / CC for p, q in zip(a, b)]
    t = math.radians(turn - 180)

    def moved(p):
        v = [i - j for i, j in zip(p, b)]
        along = sum(i * j for i, j in zip(v, axis))
        side = (axis[1] * v[2] - axis[2] * v[1], axis[2] * v[0] - axis[0] * v[2], axis[0] * v[1] - axis[1] * v[0])
        return tuple(b[k] + v[k] * math.cos(t) + side[k] * math.sin(t) + axis[k] * along * (1 - math.cos(t)) for k in range(3))
    return [(e, moved(p) if i == 3 else p) for i, (e, p) in enumerate(atoms)] + [("H", moved(p) if i > 1 else p) for i, p in hydrogen]


BONDS = [(0, 1), (1, 2), (2, 3), (0, 4), (0, 5), (0, 6), (1, 7), (1, 8), (2, 9), (2, 10), (3, 11), (3, 12), (3, 13)]


def angle(x):
    a, b, c, d = x[:4]
    u, v, w = ([q - p for p, q in zip(s, t)] for s, t in ((a, b), (b, c), (c, d)))
    n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
    m = (v[1] * w[2] - v[2] * w[1], v[2] * w[0] - v[0] * w[2], v[0] * w[1] - v[1] * w[0])
    dot = [sum(i * j for i, j in zip(p, q)) for p, q in ((v, v), (u, m), (n, m))]
    return abs(math.degrees(math.atan2(math.sqrt(dot[0]) * dot[1], dot[2])))


def molecule(kinds, bonds):
    from rdkit import Chem

    q = Chem.RWMol()
    for a in kinds:
        q.AddAtom(Chem.Atom(a))
    for i, j in bonds:
        q.AddBond(i, j, Chem.BondType.SINGLE)
    for a in q.GetAtoms():
        a.SetNoImplicit(True)
    q = q.GetMol()
    Chem.SanitizeMol(q)
    return q


def put(q, places):
    from rdkit import Chem
    from rdkit.Geometry import Point3D

    c = Chem.Conformer(len(places))
    for i, x in enumerate(places):
        c.SetAtomPosition(i, Point3D(*x))
    q.RemoveAllConformers()
    q.AddConformer(c)


def cut(folder):
    gaps, rows = [], []
    with open(os.path.join(folder, ".res"), encoding="utf-8") as f:
        for line in f:
            m = re.match(r"\$tmer (\w)_\{([^,]+),([^}]+)\}/\$f\s+x\s+-1 1\s+\$w\s+([\d.]+)", line)
            if m:
                gaps.append([m[1] + "_" + m[2], m[1] + "_" + m[3], m[4]])
    for n in sorted({x for g in gaps for x in g[:2]}):
        with open(os.path.join(folder, n, "struc.xyz"), encoding="utf-8") as f:
            lines = f.read().split("\n")
        rows += [[n] + line.split() for line in lines[2:2 + int(lines[0])]]
    write("reference", ["lowest", "shape", "gap_kcal_mol"], gaps)
    write("chains", ["shape", "atom", "x_angstrom", "y_angstrom", "z_angstrom"], rows)


def chains(program):
    from rdkit.Chem import rdForceFieldHelpers as F

    shapes, energy = {}, {}
    for r in table("chains"):
        shapes.setdefault(r["shape"], []).append((r["atom"].capitalize(), tuple(float(r[a + "_angstrom"]) for a in "xyz")))
    for n, atoms in shapes.items():
        kinds, x = [a for a, _ in atoms], [p for _, p in atoms]
        bonds = [(i, j) for i in range(len(x)) for j in range(i) if math.dist(x[i], x[j]) < (1.7 if kinds[i] == kinds[j] == "C" else 1.25 if "C" in (kinds[i], kinds[j]) else 0)]
        assert len(bonds) == len(x) - 1
        q = molecule(kinds, bonds)
        put(q, x)
        energy[n] = F.MMFFGetMoleculeForceField(q, F.MMFFGetMoleculeProperties(q)).CalcEnergy() * CAL, xtb(program, x, [], None, kinds)[0] * KJ
    write("gaps", ["lowest", "shape", "reference_kJ_mol", "MMFF94_kJ_mol", "GFN2_kJ_mol"],
          [[r["lowest"], r["shape"], "%.2f" % (float(r["gap_kcal_mol"]) * CAL)] + ["%.2f" % (energy[r["shape"]][k] - energy[r["lowest"]][k]) for k in (0, 1)] for r in table("reference")])
    q, rows = molecule([a for a, _ in chain(180)], BONDS), []
    p = F.MMFFGetMoleculeProperties(q)
    p.SetMMFFTorsionTerm(False)
    for v in range(0, 181, 15):
        put(q, [x for _, x in chain(v)])
        f = F.MMFFGetMoleculeForceField(q, p)
        f.MMFFAddTorsionConstraint(0, 1, 2, 3, False, float(v), float(v), 5000.0)
        f.Minimize(maxIts=20000, forceTol=1e-6, energyTol=1e-9)
        rows.append([v, "%.3f" % (F.MMFFGetMoleculeForceField(q, p).CalcEnergy() * CAL)])
    write("without-term", ["held_deg", "MMFF94_without_the_turn_kJ_mol"], rows)
    write("ring", ["ring", "turn_of_CH3_deg", "starts_of_200", "MMFF94_kJ_mol", "GFN2_kJ_mol"], ring(program))
    for name in ("gaps", "without-term", "ring"):
        for r in table(name):
            print(*r.values())


def ring(program):
    """Methylcyclohexane, two hundred starts by chance: how many end in each valley of MMFF94, and the energy of the valleys by both methods."""
    from rdkit import Chem
    from rdkit.Chem import AllChem
    from rdkit.Chem import rdForceFieldHelpers as F
    from rdkit.Chem import rdMolTransforms as T

    q = Chem.AddHs(Chem.MolFromSmiles("CC1CCCCC1"))
    ends = {}
    for i in AllChem.EmbedMultipleConfs(q, 200, randomSeed=5):
        f = F.MMFFGetMoleculeForceField(q, F.MMFFGetMoleculeProperties(q), confId=i)
        f.Minimize(maxIts=20000, forceTol=1e-6, energyTol=1e-9)
        c = q.GetConformer(i)
        inside = [abs(T.GetDihedralDeg(c, *t)) for t in ((1, 2, 3, 4), (2, 3, 4, 5), (3, 4, 5, 6), (4, 5, 6, 1), (5, 6, 1, 2), (6, 1, 2, 3))]
        ends.setdefault(round(f.CalcEnergy() * CAL, 1), []).append((abs(T.GetDihedralDeg(c, 0, 1, 2, 3)), min(inside) > 45, [tuple(x) for x in c.GetPositions()]))
    kinds, rows = [a.GetSymbol() for a in q.GetAtoms()], []
    for e in sorted(ends):
        turn, chair, x = ends[e][0]
        rows.append([("chair" if chair else "twist"), f"{turn:.0f}", len(ends[e]), e, xtb(program, x, ["--opt", "tight"], None, kinds)[0] * KJ])
    return [r[:3] + ["%.1f" % (r[3] - rows[0][3]), "%.2f" % (r[4] - rows[0][4])] for r in rows]


def cheap(program):
    from rdkit.Chem import rdForceFieldHelpers as F

    q = molecule([a for a, _ in chain(180)], BONDS)
    p, rows = F.MMFFGetMoleculeProperties(q), []
    for v in [*range(0, 181, 15), "valley", "far valley"]:
        first = {"valley": 65, "far valley": 180}.get(v, v)
        put(q, [x for _, x in chain(first)])
        f = F.MMFFGetMoleculeForceField(q, p)
        if v == first:
            f.MMFFAddTorsionConstraint(0, 1, 2, 3, False, float(v), float(v), 5000.0)
        f.Minimize(maxIts=20000, forceTol=1e-6, energyTol=1e-9)
        force = F.MMFFGetMoleculeForceField(q, p).CalcEnergy() * CAL
        x = [tuple(r) for r in q.GetConformer().GetPositions()]
        y = xtb(program, x, ["--opt", "tight"], v if v == first else None)[1]
        rows.append([v if v == first else "free", f"{angle(x):.1f}", f"{force:.3f}", f"{angle(y):.1f}", f"{xtb(program, y, [])[0]:.7f}"])
        print(*rows[-1], flush=True)
    write("cheap", ["held_deg", "MMFF94_deg", "MMFF94_kJ_mol", "GFN2_deg", "GFN2_Eh"], rows)


def xtb(program, x, args, hold=None, kinds=None):
    """The energy in hartree and the places after the run."""
    with tempfile.TemporaryDirectory() as d:
        with open(os.path.join(d, "a.xyz"), "w", encoding="utf-8") as f:
            f.write(f"{len(x)}\n\n" + "".join("{} {:.8f} {:.8f} {:.8f}\n".format(a, *p) for a, p in zip(kinds or [a for a, _ in chain(180)], x)))
        if hold is not None:
            with open(os.path.join(d, "hold.inp"), "w", encoding="utf-8") as f:
                f.write(f"$constrain\n  force constant=5.0\n  dihedral: 1, 2, 3, 4, {hold:.3f}\n$end\n")
            args = args + ["--input", "hold.inp"]
        r = subprocess.run([program, "a.xyz", "--gfn", "2"] + args, cwd=d, capture_output=True, text=True, env=dict(os.environ, OMP_NUM_THREADS="1"), check=False).stdout
        e = [float(line.split()[-3]) for line in r.split("\n") if "TOTAL ENERGY" in line][-1]
        end = os.path.join(d, "xtbopt.xyz")
        if os.path.exists(end):
            with open(end, encoding="utf-8") as f:
                x = [tuple(float(v) for v in line.split()[1:4]) for line in f.read().split("\n")[2:16]]
        return e, x


def make():
    from pyscf import dft, gto, lib, mp, scf
    from pyscf.geomopt.geometric_solver import kernel

    lib.num_threads(int(os.environ.get("OMP_NUM_THREADS", "1")))

    def functional(m):
        k = dft.RKS(m).density_fit()
        k.xc, k.disp, k.conv_tol = "b3lyp", "d4", 1e-10
        k.grids.level = 4
        return k

    rows = [list(r.values()) for r in table("good")]
    shapes = [list(r.values()) for r in table("shapes")]
    for v in ANGLES[len(rows):]:
        m, more = gto.M(atom=chain(v), basis="def2-svp", verbose=0), {}
        with tempfile.TemporaryDirectory() as d:
            if v not in (180, 65):
                more = {"constraints": os.path.join(d, "hold.txt")}
                with open(more["constraints"], "w", encoding="utf-8") as f:
                    f.write(f"$set\ndihedral 1 2 3 4 {v}\n")
            ok, m = kernel(functional(m), maxsteps=80, **more)
        x = [tuple(p) for p in m.atom_coords(unit="Angstrom").tolist()]
        m = gto.M(atom=[(a, p) for (a, _), p in zip(chain(180), x)], basis="def2-tzvp", verbose=0)
        k = functional(m).run()
        far = k.scf_summary["dispersion"]                                    # D4 adds the same number to each shape that has these places
        f = scf.RHF(m).density_fit().run(conv_tol=1e-10)
        e = mp.MP2(f, frozen=4).run().e_tot                                  # the four inner pairs stay where they are
        rows.append(["free" if v in (180, 65) else v, f"{angle(x):.1f}"] + [f"{u:.7f}" for u in (f.e_tot, k.e_tot - far, k.e_tot, e)])
        shapes += [[rows[-1][1], a] + [f"{u:.5f}" for u in p] for (a, _), p in zip(chain(180), x)]
        print(ok, *rows[-1], flush=True)
        write("shapes", ["angle_deg", "atom", "x_angstrom", "y_angstrom", "z_angstrom"], shapes)
        write("good", ["held_deg", "angle_deg"] + [k + "_Eh" for k in METHODS], rows)


def check():
    few, good = table("cheap"), table("good")
    assert len(few) == 15 and len(good) in (0, 6) and len(table("shapes")) == len(good) * 14    # the six angles with PySCF are still to come
    far = min(few, key=lambda r: float(r["GFN2_Eh"]))
    print("angle  MMFF94   GFN2")
    for r in few:
        e = float(r["MMFF94_kJ_mol"]) - min(float(s["MMFF94_kJ_mol"]) for s in few), (float(r["GFN2_Eh"]) - float(far["GFN2_Eh"])) * KJ
        print(f"{r['MMFF94_deg']:>5} {e[0]:7.1f} {e[1]:7.1f}")
    if good:
        print("angle  " + "  ".join(METHODS))
    for r in good:
        assert r["held_deg"] == "free" or abs(float(r["angle_deg"]) - float(r["held_deg"])) < 0.6
        t = [(float(r[k + "_Eh"]) - float(good[0][k + "_Eh"])) * KJ for k in METHODS]
        assert all(v > -1e-9 for v in t)                                       # the flat zigzag is the lowest by each method
        print(f"{r['angle_deg']:>5} " + " ".join(f"{v:7.1f}" for v in t))
    gaps = table("gaps")
    assert len(gaps) == 15 and len(table("without-term")) == 13 and len({r["shape"] for r in table("chains")}) == 18
    for k in ("MMFF94", "GFN2"):
        off = [float(r[k + "_kJ_mol"]) - float(r["reference_kJ_mol"]) for r in gaps]
        print(f"fifteen gaps, {k}: mean of the errors {sum(off) / 15:.2f}, of their sizes {sum(map(abs, off)) / 15:.2f}, worst {max(off, key=abs):.2f} kJ/mol")
    print(f"butane-turn: {len(good)} angles with PySCF, all right")


if __name__ == "__main__":
    if "--cheap" in sys.argv:
        cheap(sys.argv[sys.argv.index("--cheap") + 1])
    elif "--cut" in sys.argv:
        cut(sys.argv[sys.argv.index("--cut") + 1])
    elif "--chains" in sys.argv:
        chains(sys.argv[sys.argv.index("--chains") + 1])
    else:
        if "--make" in sys.argv:
            make()
        check()
