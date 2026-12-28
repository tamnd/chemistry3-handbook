"""Shapes of four small molecules with a force field (MMFF94, RDKit) and with GFN2-xTB. Writes the tables of extract/ into the folder OUT.

usage: python make.py XTB OUT        XTB is the program xtb 6.7.1
"""
import csv, os, subprocess, sys, time
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem, rdForceFieldHelpers as F, rdMolTransforms as T

XTB, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
HARTREE, KCAL = 2625.4996, 4.184
TERMS = ("Bond", "Angle", "StretchBend", "Torsion", "VdW", "Ele")
os.makedirs(OUT, exist_ok=True)
work = os.path.join(OUT, "work"); os.makedirs(work, exist_ok=True); os.chdir(work)
env = dict(os.environ, OMP_NUM_THREADS="1")


def write(name, head, rows):
    with open(os.path.join(OUT, name), "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n"); w.writerow(head); w.writerows(rows)
    print(name, len(rows), flush=True)


def molecule(smiles, seed=7):
    m = Chem.AddHs(Chem.MolFromSmiles(smiles)); AllChem.EmbedMolecule(m, randomSeed=seed); AllChem.MMFFOptimizeMolecule(m, maxIters=5000)
    return m


def props(m, only=None):
    p = F.MMFFGetMoleculeProperties(m, mmffVariant="MMFF94")
    if only:
        for t in TERMS + ("Oop",):
            getattr(p, f"SetMMFF{t}Term")(t == only)
    return p


def energy(m, only=None, conf=-1):
    return F.MMFFGetMoleculeForceField(m, props(m, only), confId=conf, nonBondedThresh=1000.0).CalcEnergy() * KCAL


def relax(m, hold):
    """Lowest MMFF94 energy with some values held. hold: list of (kind, atoms, value). A small shake first, because the search stops
    at once when it starts on a point where all forces cancel by symmetry."""
    rnd, best = np.random.default_rng(3), None
    for shake in (0.02, 0.01, 0.005, 0.0):
        c = m.GetConformer()
        for i, p in enumerate(c.GetPositions() + rnd.normal(0, 1, (m.GetNumAtoms(), 3)) * shake): c.SetAtomPosition(i, [float(x) for x in p])
        for tol in (1e-4, 1e-6):
            f = F.MMFFGetMoleculeForceField(m, props(m), nonBondedThresh=1000.0); f.Initialize()
            for kind, a, v in hold:
                if kind == "distance": f.MMFFAddDistanceConstraint(*a, False, v, v, 1e6)
                if kind == "angle": f.MMFFAddAngleConstraint(*a, False, v, v, 1e4)
                if kind == "dihedral": f.MMFFAddTorsionConstraint(*a, False, v, v, 1e4)
            for _ in range(40):
                if f.Minimize(maxIts=5000, forceTol=tol, energyTol=tol * 1e-3) == 0: break
        e = energy(m)
        if best is None or e < best[0]: best = (e, m.GetConformer().GetPositions().copy())
    for i, p in enumerate(best[1]): m.GetConformer().SetAtomPosition(i, [float(x) for x in p])


def xtb(m, hold, opt=True):
    """The energy of GFN2-xTB in hartree at its own lowest shape with the values held, and the shape."""
    open("a.xyz", "w").write(Chem.MolToXYZBlock(m))
    s = "$constrain\nforce constant=20\n" + "".join(f"{k}: {','.join(str(i + 1) for i in a)},{v}\n" for k, a, v in hold) + "$end\n"
    open("c.inp", "w").write(s)
    if opt:
        r = subprocess.run([XTB, "a.xyz", "--gfn", "2", "--opt", "vtight"] + (["--input", "c.inp"] if hold else []), capture_output=True, text=True, env=env)
        assert "GEOMETRY OPTIMIZATION CONVERGED" in r.stdout, r.stdout[-2000:]
        xyz = open("xtbopt.xyz").read()
    else:
        xyz = open("a.xyz").read()
    open("b.xyz", "w").write(xyz)
    r = subprocess.run([XTB, "b.xyz", "--gfn", "2"], capture_output=True, text=True, env=env).stdout
    return float([x for x in r.splitlines() if "TOTAL ENERGY" in x][-1].split()[3]), xyz


def places(xyz):
    return np.array([[float(v) for v in x.split()[1:4]] for x in xyz.splitlines()[2:]])


def dist(p, a, b): return float(np.linalg.norm(p[a] - p[b]))


def row(m): return [f"{energy(m):.3f}"] + [f"{energy(m, t):.3f}" for t in TERMS]


HEAD = ["mmff94_kJ_mol", "stretch", "bend", "stretch_bend", "twist", "push_and_pull", "charges"]
shapes = []


def keep(name, method, xyz):
    for x in xyz.splitlines()[2:]:
        s = x.split(); shapes.append([name, method, s[0], *(f"{float(v):.5f}" for v in s[1:4])])


# butane: the middle twist
b, rows = molecule("CCCC"), []
for a in range(0, 181, 15):
    q = Chem.Mol(b); T.SetDihedralDeg(q.GetConformer(), 0, 1, 2, 3, float(a)); h = [("dihedral", (0, 1, 2, 3), float(a))]
    relax(q, h); g, xyz = xtb(q, h)
    rows.append([a, *row(q), f"{g:.7f}"])
    if a in (0, 60, 120, 180): keep(f"butane-{a}", "MMFF94", Chem.MolToXYZBlock(q)); keep(f"butane-{a}", "GFN2-xTB", xyz)
write("butane.csv", ["angle_deg", *HEAD, "gfn2_xtb_Eh"], rows)
free = []                                            # the gauche valley and the anti valley without a hold
for name, a in (("anti", 180), ("gauche", 65)):
    q = Chem.Mol(b); T.SetDihedralDeg(q.GetConformer(), 0, 1, 2, 3, float(a)); relax(q, []); g, xyz = xtb(q, [])
    open("t.mol", "w").write(""); p = places(xyz)
    c = q.GetConformer(); w = Chem.Mol(q)
    for i, v in enumerate(p): w.GetConformer().SetAtomPosition(i, [float(x) for x in v])
    free.append([name, f"{abs(T.GetDihedralDeg(c, 0, 1, 2, 3)):.1f}", *row(q), f"{abs(T.GetDihedralDeg(w.GetConformer(), 0, 1, 2, 3)):.1f}", f"{g:.7f}"])
write("butane-valleys.csv", ["shape", "mmff94_angle_deg", *HEAD, "gfn2_angle_deg", "gfn2_xtb_Eh"], free)

# ethane: the stretch of CC and the twist; propane: the bend of CCC
e, rows = molecule("CC"), []
for d in (1.33, 1.38, 1.43, 1.48, 1.505, 1.52, 1.53, 1.54, 1.555, 1.58, 1.63, 1.68, 1.73, 1.83, 1.93, 2.13):
    q = Chem.Mol(e); T.SetBondLength(q.GetConformer(), 0, 1, d); h = [("distance", (0, 1), d)]
    relax(q, h); g, xyz = xtb(q, h); got = dist(places(xyz), 0, 1); mm = T.GetBondLength(q.GetConformer(), 0, 1)
    rows.append([d, f"{mm:.5f}", *row(q), f"{got:.5f}", f"{g:.7f}"])
write("ethane-stretch.csv", ["wanted_angstrom", "mmff94_angstrom", *HEAD, "gfn2_angstrom", "gfn2_xtb_Eh"], rows)
rows = []
hs = [n.GetIdx() for n in e.GetAtomWithIdx(0).GetNeighbors() if n.GetIdx() != 1][0], [n.GetIdx() for n in e.GetAtomWithIdx(1).GetNeighbors() if n.GetIdx() != 0][0]
for a in range(0, 61, 10):
    q = Chem.Mol(e); t = (hs[0], 0, 1, hs[1]); T.SetDihedralDeg(q.GetConformer(), *t, float(a)); h = [("dihedral", t, float(a))]
    relax(q, h); g, xyz = xtb(q, h); rows.append([a, *row(q), f"{g:.7f}"])
write("ethane-twist.csv", ["angle_deg", *HEAD, "gfn2_xtb_Eh"], rows)
p3, rows = molecule("CCC"), []
for a in (92, 97, 102, 107, 110, 112, 114, 117, 122, 127, 132):
    q = Chem.Mol(p3); T.SetAngleDeg(q.GetConformer(), 0, 1, 2, float(a)); h = [("angle", (0, 1, 2), float(a))]
    relax(q, h); g, xyz = xtb(q, h); p = places(xyz); u, v = p[0] - p[1], p[2] - p[1]
    got = np.degrees(np.arccos(u @ v / np.linalg.norm(u) / np.linalg.norm(v)))
    rows.append([a, f"{T.GetAngleDeg(q.GetConformer(), 0, 1, 2):.3f}", *row(q), f"{got:.3f}", f"{g:.7f}"])
write("propane-bend.csv", ["wanted_deg", "mmff94_deg", *HEAD, "gfn2_deg", "gfn2_xtb_Eh"], rows)

# cyclohexane: chair, twist, boat
c = Chem.AddHs(Chem.MolFromSmiles("C1CCCCC1")); ids = AllChem.EmbedMultipleConfs(c, 60, randomSeed=11); AllChem.MMFFOptimizeMoleculeConfs(c, maxIters=5000)
L = sorted((round(energy(c, conf=i), 2), i) for i in ids); print(sorted({x for x, _ in L}))
one = {"chair": L[0][1], "twist": L[-1][1]}; rows = []
for name, i in one.items():
    q = Chem.Mol(c, confId=i); q = Chem.Mol(q); relax(q, []); g, xyz = xtb(q, [])
    rows.append([name, *row(q), f"{g:.7f}"]); keep(f"cyclohexane-{name}", "MMFF94", Chem.MolToXYZBlock(q)); keep(f"cyclohexane-{name}", "GFN2-xTB", xyz)
    if name == "twist": tw = Chem.Mol(q)
h = [("dihedral", (0, 1, 2, 3), 0.0), ("dihedral", (3, 4, 5, 0), 0.0)]
relax(tw, h); g, xyz = xtb(tw, h); rows.append(["boat", *row(tw), f"{g:.7f}"]); keep("cyclohexane-boat", "MMFF94", Chem.MolToXYZBlock(tw)); keep("cyclohexane-boat", "GFN2-xTB", xyz)
write("cyclohexane.csv", ["shape", *HEAD, "gfn2_xtb_Eh"], rows)
write("shapes.csv", ["shape", "method", "atom", "x_angstrom", "y_angstrom", "z_angstrom"], shapes)

# the constants that the force field uses for butane, and the kinds of atoms of some molecules
P, rows = props(b), []
for i, j in ((0, 1), (1, 2), (0, 4)): t = P.GetMMFFBondStretchParams(b, i, j); rows.append(["stretch", b.GetAtomWithIdx(i).GetSymbol() + b.GetAtomWithIdx(j).GetSymbol(), *t])
hb = [n.GetIdx() for n in b.GetAtomWithIdx(1).GetNeighbors() if n.GetSymbol() == "H"]
hc = [n.GetIdx() for n in b.GetAtomWithIdx(2).GetNeighbors() if n.GetSymbol() == "H"]
rows.append(["bend", "CCC", *P.GetMMFFAngleBendParams(b, 0, 1, 2)]); rows.append(["bend", "HCH", *P.GetMMFFAngleBendParams(b, hb[0], 1, hb[1])]); rows.append(["bend", "CCH", *P.GetMMFFAngleBendParams(b, 0, 1, hb[0])])
for n, t in (("CCCC", (0, 1, 2, 3)), ("CCCH", (0, 1, 2, hc[0])), ("HCCH", (hb[0], 1, 2, hc[0]))): rows.append(["twist", n, *P.GetMMFFTorsionParams(b, *t)])
for n, t in (("CC", (0, 3)), ("CH", (0, hc[0])), ("HH", (hb[0], hc[0]))): rows.append(["far", n, *P.GetMMFFVdWParams(*t)])
write("constants.csv", ["term", "atoms", "a", "b", "c", "d", "e"], [r + [""] * (7 - len(r)) for r in rows])
rows = []
for name, s in (("ethane", "CC"), ("ethene", "C=C"), ("ethyne", "C#C"), ("formaldehyde", "C=O"), ("benzene", "c1ccccc1"), ("butane", "CCCC"), ("cyclohexane", "C1CCCCC1"), ("acetone", "CC(C)=O"), ("ethanol", "CCO"), ("acetic acid", "CC(=O)O"), ("water", "O"), ("methane", "C"), ("carbon dioxide", "O=C=O")):
    m = Chem.AddHs(Chem.MolFromSmiles(s)); p = F.MMFFGetMoleculeProperties(m)
    rows += [[name, i, a.GetSymbol(), p.GetMMFFAtomType(i), p.GetMMFFPartialCharge(i)] for i, a in enumerate(m.GetAtoms())] if p else [[name, "", "", "none", ""]]
write("kinds.csv", ["molecule", "atom", "element", "kind", "charge"], rows)

if sys.argv[3:] == ['shapes']: sys.exit()
# the time for one energy, for chains of n carbon atoms: processor time of one thread
rows = []
for n in (4, 8, 16, 32, 64, 128, 256):
    m = Chem.AddHs(Chem.MolFromSmiles("C" * n)); AllChem.EmbedMolecule(m, randomSeed=1, useRandomCoords=True); N = m.GetNumAtoms()
    f = F.MMFFGetMoleculeForceField(m, props(m), nonBondedThresh=1e9); k = max(3, 20000 // N); t = time.process_time()
    for _ in range(k): f.CalcEnergy(); f.CalcGrad()
    rows.append(["MMFF94", n, N, "", f"{(time.process_time() - t) / k:.3e}"])
    if n <= 64:
        f.Minimize(maxIts=500); open("a.xyz", "w").write(Chem.MolToXYZBlock(m)); u = os.times(); r = subprocess.run([XTB, "a.xyz", "--gfn", "2", "--grad"], capture_output=True, text=True, env=env); v = os.times()
        assert "TOTAL ENERGY" in r.stdout
        rows.append(["GFN2-xTB", n, N, "", f"{v.children_user + v.children_system - u.children_user - u.children_system:.3e}"])
    print(rows[-2:], flush=True)
from pyscf import gto, dft, lib
lib.num_threads(1)
for n in (1, 2, 3, 4, 6, 8):
    m = Chem.AddHs(Chem.MolFromSmiles("C" * n)); AllChem.EmbedMolecule(m, randomSeed=1); AllChem.MMFFOptimizeMolecule(m)
    t = time.process_time(); g = gto.M(atom=[(a.GetSymbol(), tuple(p)) for a, p in zip(m.GetAtoms(), m.GetConformer().GetPositions())], basis="def2-svp", verbose=0, max_memory=1200)
    k = dft.RKS(g).density_fit(); k.xc = "b3lyp"; k.kernel(); assert k.converged; k.nuc_grad_method().kernel()
    rows.append(["B3LYP/def2-SVP", n, g.natm, g.nao, f"{time.process_time() - t:.3e}"]); print(rows[-1], flush=True)
write("times.csv", ["method", "carbon_atoms", "atoms", "functions", "seconds_one_thread"], rows)
