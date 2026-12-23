"""Calculate the data set h2-five-functions, two electrons and two protons, and check its numbers.

The five functions are made of one 1s function at each proton. All their areas have formulas, so the program needs nothing but
Python. The table all-mixings.csv needs PySCF; without it this table is left as it is. Energies are in hartree with the push
of the protons in them, lengths in bohr. Two hydrogen atoms far apart have -1 hartree.

usage:
  python3 -I fetch.py DIR       calculate the tables again, write them to DIR, and compare
  python3 -I fetch.py --check   check the numbers only, without PySCF and without the network
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HARTREE = 27.211386245981                                  # eV, CODATA 2022
BOHR = 52.9177210544                                       # pm, CODATA 2022
EULER = 0.5772156649015329
PLACES = [1, 1.2, 1.4, 1.6, 1.8, 2, 2.5, 3, 3.5, 4, 5, 6, 8, 10, 20]
FAR = [1, 1.2, 1.4, 1.6, 2, 2.5, 3, 4, 5, 6]               # for PySCF
# the exact curve at PLACES, copied from data/P1/pachucki-2010 (pachucki2010); it ends before 20 bohr
EXACT = [-1.124539720, -1.164935243, -1.174475714, -1.168583373, -1.155068738, -1.138132957, -1.093938130, -1.057326269,
         -1.031858085, -1.016390253, -1.003785659, -1.000835708, -1.000055605, -1.000008756]
TABLES = ("curves", "lowest", "halves", "all-mixings", "kinds")

faults = []


# the areas of two 1s functions with the exponent z ---------------------------------------------------------------------------

def e1(x):
    """The exponential integral, the area under exp(-t)/t from x outwards."""
    if x < 1.5:
        total, term = -EULER - math.log(x), 1.0
        for k in range(1, 60):
            term *= -x / k
            total -= term / k
        return total
    b, c = x + 1, 1e300
    d = h = 1 / b
    for i in range(1, 400):
        b += 2
        d = 1 / (b - i * i * d)
        c = b - i * i / c
        h *= c * d
        if abs(c * d - 1) < 1e-16:
            break
    return h * math.exp(-x)


def areas(R, z=1.0):
    """S; the energy of one electron AA and AB; and the push of two electrons (AA|AA), (AA|BB), (AA|AB), (AB|AB)."""
    w = z * R
    e = math.exp(-w)
    S = e * (1 + w + w * w / 3)
    haa = z * z / 2 - z - (1 - (1 + w) * e * e) / R
    hab = -z * z / 2 * S + (z * z - 2 * z) * e * (1 + w)
    aabb = z * (1 / w - e * e * (1 / w + 11 / 8 + 0.75 * w + w * w / 6))
    aaab = z * (e * (w + 1 / 8 + 5 / (16 * w)) - e**3 * (1 / 8 + 5 / (16 * w)))
    T = math.exp(w) * (1 - w + w * w / 3)
    abab = z / 5 * (-e * e * (-25 / 8 + 23 * w / 4 + 3 * w * w + w**3 / 3)
                    + 6 / w * (S * S * (EULER + math.log(w)) - T * T * e1(4 * w) + 2 * S * T * e1(2 * w)))
    return S, haa, hab, 0.625 * z, aabb, aaab, abab


def atoms(R, z=1.0, sign=1):
    """One electron at each atom: AB + BA (sign 1) or AB - BA (sign -1)."""
    S, a, b, _, J, _, K = areas(R, z)
    return (2 * a + J + sign * (2 * S * b + K)) / (1 + sign * S * S) + 1 / R


def fixed(R, z=1.0):
    """Electron 1 at A and electron 2 at B, without the change of places."""
    _, a, _, _, J, _, _ = areas(R, z)
    return 2 * a + J + 1 / R


def orbitals(R, z=1.0, sign=1):
    """Both electrons in the sum (1) or both in the difference (-1)."""
    S, a, b, A, J, L, K = areas(R, z)
    n = 1 + sign * S
    return 2 * (a + sign * b) / n + (2 * A + 2 * J + 4 * K + 8 * sign * L) / (4 * n * n) + 1 / R


def coupling(R, z=1.0):
    """The energy that couples 'both in the sum' and 'both in the difference'."""
    S, _, _, A, J, _, _ = areas(R, z)
    return (A - J) / (2 * (1 - S * S))


def mixed(R, z=1.0):
    """(energy, ionic number / covalent number, second function / first function) of the best mixture."""
    S = areas(R, z)[0]
    g, u, k = orbitals(R, z), orbitals(R, z, -1), coupling(R, z)
    E = (g + u) / 2 - math.sqrt((u - g) ** 2 / 4 + k * k)
    c = (E - g) / k                                        # second over first, a negative number
    t = -c * (1 + S) / (1 - S)
    return E, (1 - t) / (1 + t), c


def lowest(f, a, b, turns=80):
    g = (5**0.5 - 1) / 2
    c, d = b - g * (b - a), a + g * (b - a)
    for _ in range(turns):
        if f(c) < f(d):
            b, d = d, c
            c = b - g * (b - a)
        else:
            a, c = c, d
            d = a + g * (b - a)
    return (a + b) / 2


def size(f, R):
    return lowest(lambda z: f(R, z), 0.7, 2.0)


def mix(R, z=1.0):
    return mixed(R, z)[0]


def same_half(R, z, c, i):
    """The chance that both electrons are in one half, for c (AB + BA) + i (AA + BB)."""
    w = z * R / 2
    q = math.exp(-2 * w) * (1 + w) / 2                     # the part of a 1s cloud behind a plane at the distance R/2
    p, S = 1 - q, areas(R, z)[0]
    left = c * c * (2 * p * q + S * S / 2) + i * i * (p * p + q * q + S * S / 2) + 2 * c * i * S
    return 2 * left / ((c * c + i * i) * (2 + 2 * S * S) + 8 * c * i * S)


# all mixtures of a large set of functions, with PySCF --------------------------------------------------------------------------

def pairs(h, g, sign):
    """The lowest state of two electrons in orthogonal functions: (energy, table of the two electrons)."""
    import numpy as np
    from scipy.sparse.linalg import LinearOperator, eigsh

    n = len(h)
    I, J = np.triu_indices(n, 0 if sign > 0 else 1)
    f = np.where(I == J, 1.0, math.sqrt(0.5))
    G = g.transpose(0, 2, 1, 3).reshape(n * n, n * n)

    def table(v):
        C = np.zeros((n, n))
        C[I, J] = v.ravel() * f
        C[J, I] = sign * C[I, J]
        return C

    def turn(v):
        C = table(v)
        D = h @ C + C @ h + (G @ C.ravel()).reshape(n, n)
        return (D[I, J] + sign * D[J, I]) * f * np.where(I == J, 0.5, 1)

    start = np.full(len(I), 1e-3)
    start[0] = 1
    e, v = eigsh(LinearOperator((len(I), len(I)), matvec=turn, dtype=float), k=1, which="SA", v0=start, tol=1e-10)
    return e[0], table(v[:, 0])


def large(R):
    """(one product, two products with their best shapes, all pairs, all pairs of equal spins, same half, same half of equal spins, kinds)."""
    import numpy as np
    from pyscf import ao2mo, dft, gto, mcscf, scf, symm

    m = gto.M(atom=f"H 0 0 {-R / 2}; H 0 0 {R / 2}", basis="cc-pvqz", unit="B", symmetry="Dooh", verbose=0)
    mf = scf.RHF(m).run(conv_tol=1e-12)
    C = mf.mo_coeff
    n = C.shape[1]
    kind = symm.label_orb_symm(m, m.irrep_name, m.symm_orb, C)
    h, g = C.T @ mf.get_hcore() @ C, ao2mo.restore(1, ao2mo.kernel(m, C), n)
    e, D = pairs(h, g, 1)
    t, U = pairs(h, g, -1)
    grid = dft.gen_grid.Grids(m)
    grid.level = 5
    grid.build()
    f = dft.numint.eval_ao(m, grid.coords) @ C
    L = (f * (grid.weights * (grid.coords[:, 2] < 0))[:, None]).T @ f
    halves = [2 * float(np.einsum("pq,pr,qs,rs", X, L, L, X, optimize=True)) for X in (D, U)]
    two = mcscf.CASSCF(mf, 2, 2)
    two.kernel(two.sort_mo_by_irrep({"A1g": 1, "A1u": 1}))
    kinds = []
    for allowed in (("A1g",), ("A1g", "A1u"), ("A1g", "A1u", "E1gx", "E1gy", "E1ux", "E1uy")):
        x = [i for i in range(n) if kind[i] in allowed]
        kinds.append(pairs(h[np.ix_(x, x)], g[np.ix_(x, x, x, x)], 1)[0] + 1 / R)
    return mf.e_tot, two.e_tot, e + 1 / R, t + 1 / R, *halves, kinds


def calculate():
    f = "{:.8f}".format
    curves = [["R_bohr", "S", "E_orbitals", "E_atoms", "E_atoms_fixed", "E_equal_spins", "E_second", "coupling", "E_mixed", "ionic_over_covalent",
               "second_over_first", "zeta_orbitals", "E_orbitals_size", "zeta_atoms", "E_atoms_size", "zeta_mixed", "E_mixed_size",
               "ionic_over_covalent_size", "second_over_first_size", "E_exact"]]
    halves = [["R_bohr", "orbitals", "atoms", "mixed", "atoms_size", "mixed_size"]]
    for k, R in enumerate(PLACES):
        zo, za, zm = size(orbitals, R), size(atoms, R), size(mix, R)
        curves.append([f"{R:g}", *map(f, (areas(R)[0], orbitals(R), atoms(R), fixed(R), atoms(R, 1, -1), orbitals(R, 1, -1), coupling(R), *mixed(R),
                       zo, orbitals(R, zo), za, atoms(R, za), zm, *mixed(R, zm))), f"{EXACT[k]:.9f}" if k < len(EXACT) else ""])
        halves.append([f"{R:g}", *(f"{x:.5f}" for x in (same_half(R, 1, 1, 1), same_half(R, 1, 1, 0), same_half(R, 1, 1, mixed(R)[1]),
                                                       same_half(R, za, 1, 0), same_half(R, zm, 1, mixed(R, zm)[1])))])
    low = [["function", "R_bohr", "R_pm", "E", "depth_eV", "zeta", "ionic_over_covalent"]]
    for name, g, free in (("orbitals", orbitals, 0), ("atoms", atoms, 0), ("atoms, places fixed", fixed, 0), ("mixed", mix, 0),
                          ("orbitals, best size", orbitals, 1), ("atoms, best size", atoms, 1), ("mixed, best size", mix, 1)):
        R = lowest((lambda x, g=g: g(x, size(g, x))) if free else g, 1, 3, 45)
        z = size(g, R) if free else 1.0
        ratio = f"{mixed(R, z)[1]:.4f}" if g is mix else ""
        low.append([name, f"{R:.5f}", f"{R * BOHR:.3f}", f(g(R, z)), f"{(-1 - g(R, z)) * HARTREE:.5f}", f"{z:.5f}", ratio])
    out = {"curves": curves, "lowest": low, "halves": halves}
    try:
        import pyscf                                       # noqa: F401
    except ImportError:
        print("PySCF is not here: all-mixings.csv and kinds.csv stay as they are")
        return out
    every = [["R_bohr", "E_one_product", "E_two_products", "E_all", "E_all_equal_spins", "same_half", "same_half_equal_spins"]]
    for R in FAR:
        *e, a, b, kinds = large(R)
        every.append([f"{R:g}", *(f"{x:.6f}" for x in e), f"{a:.4f}", f"{b:.4f}"])
        if R == 1.4:
            names = ("one product", "two products, best shapes", "round the axis, even", "round the axis, all", "with one plane through the axis", "all")
            values = (e[0], e[1], *kinds, e[2])
            out["kinds"] = [["functions", "E", "depth_eV"]] + [[k, f"{v:.6f}", f"{(-1 - v) * HARTREE:.4f}"] for k, v in zip(names, values)]
    out["all-mixings"] = every
    return out


# checks --------------------------------------------------------------------------------------------------------------------

def table(name, folder=os.path.join(HERE, "extract")):
    with open(os.path.join(folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.8g}, want {want:.8g} within {tol:g}")


def order(what, *values):
    """A better set of functions may not lie above a poorer one, and none lies below the exact energy."""
    for low, high in zip(values, values[1:]):
        if low > high + 1e-7:
            faults.append(what)
            print(f"fault: {what} is not in order")


def check():
    count = 0
    exact = {}
    for row in table("curves"):
        r = {k: float(v) for k, v in row.items() if v}
        R = r["R_bohr"]
        for name, want in (("E_orbitals", orbitals(R)), ("E_atoms", atoms(R)), ("E_equal_spins", atoms(R, 1, -1)), ("E_mixed", mix(R)), ("E_atoms_fixed", fixed(R)),
                           ("E_orbitals_size", orbitals(R, r["zeta_orbitals"])), ("E_atoms_size", atoms(R, r["zeta_atoms"])), ("E_mixed_size", mix(R, r["zeta_mixed"]))):
            near(f"{name} at {R:g} bohr", r[name], want, 3e-8)
            count += 1
        near(f"both roads at {R:g} bohr", r["E_mixed"], from_atoms(R), 1e-8)
        count += 1
        exact[R] = r.get("E_exact", -1.0)
        order(f"the curves at {R:g} bohr", exact[R], r["E_mixed_size"], min(r["E_atoms_size"], r["E_orbitals_size"]))
        order(f"the curves at {R:g} bohr", r["E_mixed"], min(r["E_atoms"], r["E_orbitals"]))
    for row in table("all-mixings"):
        r = {k: float(v) for k, v in row.items()}
        order(f"all mixtures at {r['R_bohr']:g} bohr", exact[r["R_bohr"]], r["E_all"], r["E_two_products"], r["E_one_product"])
        near(f"all mixtures at {r['R_bohr']:g} bohr", r["E_all"], exact[r["R_bohr"]], 1.2e-3)
        count += 1
    for r in table("lowest"):
        near("depth: " + r["function"], float(r["depth_eV"]), (-1 - float(r["E"])) * HARTREE, 2e-5)
        near("length: " + r["function"], float(r["R_pm"]), float(r["R_bohr"]) * BOHR, 2e-3)
        count += 2
    print(f"{count} numbers were checked")


def from_atoms(R, z=1.0):
    """The energy of the best mixture from the other end: AB + BA with AA + BB."""
    S, a, b, A, J, L, K = areas(R, z)
    N, M = 2 + 2 * S * S, 4 * S
    cc, ii, ci = 4 * a + 4 * S * b + 2 * J + 2 * K, 4 * a + 4 * S * b + 2 * A + 2 * K, 4 * (S * a + b) + 4 * L
    x, y, w = N * N - M * M, cc * N + ii * N - 2 * ci * M, cc * ii - ci * ci
    return (y - math.sqrt(y * y - 4 * x * w)) / (2 * x) + 1 / R


def again(out):
    os.makedirs(out, exist_ok=True)
    for name, rows in calculate().items():
        with open(os.path.join(out, name + ".csv"), "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows(rows)
        if os.path.exists(os.path.join(HERE, "extract", name + ".csv")):
            for new, old in zip(table(name, out), table(name), strict=True):
                for k in new:
                    try:
                        near(f"{name}, {k}", float(new[k]), float(old[k]), 2e-6 if name in ("curves", "kinds") else 1e-4)
                    except ValueError:
                        if new[k] != old[k]:
                            faults.append(k)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        again(sys.argv[1])
    check()
    sys.exit(1 if faults else 0)
