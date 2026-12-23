"""Calculate the data set h2plus-exact, the hydrogen molecule ion, and check its numbers.

One electron and two nuclei that stand still have an exact answer, and a program finds it to any number of figures. There is
no source to fetch: the program below solves the equation with numpy. All energies are in hartree, all lengths in bohr.

usage:
  python3 -I fetch.py DIR       calculate all tables again with numpy, write them to DIR, and compare
  python3 -I fetch.py --check   check the numbers only, without numpy and without the network

The method. In the coordinates lam = (rA + rB)/R and mu = (rA - rB)/R the function is a sum of products of a Laguerre
function of lam and a Legendre function of mu, 14 times 16 of them. A larger set, 17 times 28, changes no energy by 1e-8.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HARTREE = 27.211386245981                                  # eV, CODATA 2022
BOHR = 52.9177210544                                       # pm, CODATA 2022
WAVENUMBER = 219474.6313631                                # cm-1 in a hartree
PROTON, DEUTERON = 1836.152673426, 3670.482967655          # electron masses, CODATA 2022
PLACES = [1, 1.25, 1.5, 1.75, 2, 2.25, 2.5, 3, 4, 5, 6, 8, 10, 12, 15, 20]
TABLES = ("curves", "lowest", "charge", "shaking", "heh")
# D0 in eV from the NIST Chemistry WebBook, theoretical values quoted there (linstrom2026)
NIST = {"H2+": 2.65073, "HD+": 2.667679, "D2+": 2.69192}

faults = []


# two functions, one for each atom: formulas, no numpy ----------------------------------------------------------------------

def parts(R, z=1.0):
    """S, the kinetic integrals AA and AB, and the pull integrals AA and AB of two functions with the exponent z."""
    w = z * R
    S = math.exp(-w) * (1 + w + w * w / 3)
    K = z * math.exp(-w) * (1 + w)
    J = (1 - (1 + w) * math.exp(-2 * w)) / R
    return S, z * z / 2, -z * z / 2 * S + z * K, -(z + J), -2 * K


def two(R, z=1.0, sign=1):
    """Energy, kinetic and potential energy of the sum (1) or the difference (-1) of the two functions."""
    S, taa, tab, vaa, vab = parts(R, z)
    k = (taa + sign * tab) / (1 + sign * S)
    v = (vaa + sign * vab) / (1 + sign * S) + 1 / R
    return k + v, k, v


def lowest(f, a, b, turns=80):
    """The place of the lowest value of f between a and b, by the golden section."""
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


def size(R, sign=1):
    """The exponent for which two functions give the lowest energy at a distance."""
    return lowest(lambda z: two(R, z, sign)[0], 0.3, 2.5)


# the exact answer, with numpy ----------------------------------------------------------------------------------------------

def exact(R, state=0, za=1.0, zb=1.0, nl=14, nm=16):
    """(energy, kinetic, potential, shape) of a state of one electron and two nuclei. The shape goes into psi()."""
    import numpy as np
    from numpy.polynomial import laguerre as La, legendre as Le

    a = R * math.sqrt(0.6 + 0.6 / max(R, 1))               # the function falls as exp(-a (lam - 1))
    x, wx = La.laggauss(60)
    lam, w = 1 + x / (2 * a), wx / (2 * a)
    one = np.eye(max(nl, nm))
    f = np.array([La.lagval(x, one[i][:nl]) for i in range(nl)])
    df = np.array([La.lagval(x, La.lagder(one[i][:nl])) if i else 0 * x for i in range(nl)]) * 2 * a - a * f
    mu, wm = Le.leggauss(40)
    norm = np.sqrt(np.arange(nm) + 0.5)[:, None]
    p = np.array([Le.legval(mu, one[i][:nm]) for i in range(nm)]) * norm
    dp = np.array([Le.legval(mu, Le.legder(one[i][:nm])) if i else 0 * mu for i in range(nm)]) * norm

    def area(u, weight, wq):
        return (u * (weight * wq)) @ u.T

    c = 2 * math.pi * R**3 / 8
    S = c * (np.kron(area(f, lam**2, w), area(p, 1, wm)) - np.kron(area(f, 1, w), area(p, mu**2, wm)))
    T = c * 2 / R**2 * (np.kron(area(df, lam**2 - 1, w), area(p, 1, wm)) + np.kron(area(f, 1, w), area(dp, 1 - mu**2, wm)))
    V = -c * 2 / R * ((za + zb) * np.kron(area(f, lam, w), area(p, 1, wm)) - (za - zb) * np.kron(area(f, 1, w), area(p, mu, wm)))
    turn = np.linalg.inv(np.linalg.cholesky(S))
    e, vectors = np.linalg.eigh(turn @ (T + V) @ turn.T)
    v = turn.T @ vectors[:, state]
    push = za * zb / R
    return e[state] + push, v @ T @ v, v @ V @ v + push, (R, a, nl, nm, v)


def psi(shape, z, rho):
    """The function at places z along the axis (the middle is 0) and rho beside it; its largest value is positive."""
    import numpy as np
    from numpy.polynomial import laguerre as La, legendre as Le

    R, a, nl, nm, v = shape
    ra, rb = np.hypot(z + R / 2, rho), np.hypot(z - R / 2, rho)
    x, mu = 2 * a * ((ra + rb) / R - 1), (ra - rb) / R
    f = np.array([La.lagval(x, np.eye(nl)[i]) for i in range(nl)]) * np.exp(-x / 2)
    p = np.array([Le.legval(mu, np.eye(nm)[i]) * math.sqrt(i + 0.5) for i in range(nm)])
    return np.einsum("ij,i...,j...->...", v.reshape(nl, nm), f, p) * (1 if v[0] > 0 else -1)


def cloud(kind, R):
    """The density as a function of (z, rho): half (half of each free atom), sum, difference, size (best exponent), exact."""
    import numpy as np

    if kind == "exact":
        shape = exact(R)[3]
        return lambda z, rho: psi(shape, z, rho) ** 2
    k = size(R) if kind == "size" else 1.0
    n, S = k**3 / math.pi, parts(R, k)[0]

    def f(z, rho):
        a, b = np.exp(-k * np.hypot(z + R / 2, rho)), np.exp(-k * np.hypot(z - R / 2, rho))
        if kind == "half":
            return n * (a * a + b * b) / 2
        s = -1 if kind == "difference" else 1
        return n * (a + s * b) ** 2 / (2 + 2 * s * S)
    return f


def held(d, z0, z1, wide=18.0):
    """How much of a cloud is between two planes across the axis. The planes may not have a nucleus between them."""
    import numpy as np

    g, w = np.polynomial.legendre.leggauss(80)
    z, wz = (z0 + z1) / 2 + g * (z1 - z0) / 2, w * (z1 - z0) / 2
    cuts = [0, 1, 3, 7, wide]
    r = np.concatenate([(a + b) / 2 + g * (b - a) / 2 for a, b in zip(cuts, cuts[1:])])
    wr = np.concatenate([w * (b - a) / 2 for a, b in zip(cuts, cuts[1:])])
    Z, Q = np.meshgrid(z, r)
    return float((d(Z, Q) * 2 * math.pi * Q * wr[:, None] * wz[None, :]).sum())


def moved(d, e, far=14.0, h=0.02):
    """How much of the electron has to move to make the cloud d out of the cloud e."""
    import numpy as np

    Z, Q = np.meshgrid(np.arange(-far, far + h / 2, h), np.arange(h / 2, far, h))
    return float((np.clip(d(Z, Q) - e(Z, Q), 0, None) * 2 * math.pi * Q).sum() * h * h)


def with_p(R, z, q):
    """The sum of the two 1s functions and the sum of two p functions that point at the other nucleus: (H, S), both normalized."""
    import numpy as np

    x, wx = np.polynomial.laguerre.laggauss(40)
    fall = R * min(z, q)
    lam, w = 1 + x / fall, wx * np.exp(x) / fall
    mu, wm = np.polynomial.legendre.leggauss(40)
    L, M = np.meshgrid(lam, mu, indexing="ij")
    W = 2 * math.pi * (R / 2) ** 3 * (L * L - M * M) * w[:, None] * wm[None, :]
    Z, rho = R / 2 * L * M, R / 2 * np.sqrt(np.clip((L * L - 1) * (1 - M * M), 0, None))
    ra, rb = R / 2 * (L + M), R / 2 * (L - M)
    s, p = [], []
    for r, z0, way in ((ra, -R / 2, 1), (rb, R / 2, -1)):
        f = np.exp(-z * r)
        s.append(np.array([f, -z * f * rho / r, -z * f * (Z - z0) / r]))
        f, c = np.exp(-q * r), way * (Z - z0)
        p.append(np.array([f * c, -q * f * c * rho / r, -q * f * c * (Z - z0) / r + way * f]))
    both = [s[0] + s[1], p[0] + p[1]]
    V = 1 / R - 1 / ra - 1 / rb
    S = np.array([[(W * a[0] * b[0]).sum() for b in both] for a in both])
    H = np.array([[(W * ((a[1] * b[1] + a[2] * b[2]) / 2 + V * a[0] * b[0])).sum() for b in both] for a in both])
    n = np.sqrt(np.diag(S))
    return H / np.outer(n, n), S / np.outer(n, n)


def lower(H, S):
    """The lower energy of a two times two problem with overlap."""
    a = 1 - S[0][1] ** 2
    b = 2 * H[0][1] * S[0][1] - H[0][0] - H[1][1]
    c = H[0][0] * H[1][1] - H[0][1] ** 2
    return (-b - math.sqrt(b * b - 4 * a * c)) / (2 * a)


def shake(mass, energies, grid, h):
    """The two lowest levels of a mass on a curve: the kinetic energy as a full table between the points of the grid."""
    import numpy as np

    d = np.arange(len(grid))[:, None] - np.arange(len(grid))[None, :]
    near = np.where(d == 0, 1, d)
    K = np.where(d == 0, math.pi**2 / 3, 2 * (-1.0) ** d / near**2) / h**2 / (2 * mass)
    return np.linalg.eigvalsh(K + np.diag(energies))[:2]


def calculate():
    """Every table as a list of rows; the first row has the names."""
    import numpy as np

    f = "{:.8f}".format
    curves = [["R_bohr", "E_g", "Ek_g", "Ep_g", "E_u", "S", "E_sum", "Ek_sum", "Ep_sum", "E_difference", "zeta", "E_size", "Ek_size", "Ep_size"]]
    for R in PLACES:
        z = size(R)
        curves.append([f"{R:g}", *map(f, (*exact(R)[:3], exact(R, 1)[0], parts(R)[0], *two(R), two(R, 1, -1)[0], z, *two(R, z)))])
    low = [["function", "R_bohr", "R_pm", "E", "Ek", "Ep", "depth_eV"]]
    for name, curve in (("exact", lambda R: exact(R)[:3]), ("two functions, unchanged", two), ("two functions, best size", lambda R: two(R, size(R)))):
        R = lowest(lambda x, curve=curve: curve(x)[0], 1.2, 3.5, 45)
        e = curve(R)
        low.append([name, f"{R:.5f}", f"{R * BOHR:.3f}", *map(f, e), f"{(-0.5 - e[0]) * HARTREE:.5f}"])
    e = lower(*with_p(2.0, 1.24, 1.5))
    low.append(["with p functions at 2 bohr, exponents 1.24 and 1.5", "2.00000", f"{2 * BOHR:.3f}", f(e), "", "", f"{(-0.5 - e) * HARTREE:.5f}"])
    charge = [["R_bohr", "cloud", "between_the_planes", "at_a_nucleus", "in_the_middle", "moved"]]
    for R in (2.0, 2.49283, 3.0):
        half = cloud("half", R)
        for kind in ("half", "sum", "difference", "size", "exact"):
            d, tiny = cloud(kind, R), np.array([1e-9])
            charge.append([f"{R:g}", kind, f"{held(d, -R / 2, R / 2):.4f}", f"{d(tiny + R / 2, tiny)[0]:.4f}", f"{d(0 * tiny, tiny)[0]:.4f}",
                           f"{moved(d, half):.4f}"])
    h = 0.05
    grid = np.arange(0.4, 9, h)
    energies = np.array([exact(R)[0] for R in grid])
    shaking = [["ion", "reduced_mass", "zero_point_eV", "depth_left_eV", "first_step_per_cm"]]
    bottom = float(low[1][3])
    for name, a, b in (("H2+", PROTON, PROTON), ("HD+", PROTON, DEUTERON), ("D2+", DEUTERON, DEUTERON)):
        m = a * b / (a + b)
        e0, e1 = shake(m, energies, grid, h)
        shaking.append([name, f"{m:.3f}", f"{(e0 - bottom) * HARTREE:.4f}", f"{(-0.5 - e0) * HARTREE:.4f}", f"{(e1 - e0) * WAVENUMBER:.1f}"])
    heh = [["R_bohr", "E_lowest", "E_second"]]
    for R in (1, 1.5, 2, 2.5, 3, 3.5, 4, 5, 6, 8):
        heh.append([f"{R:g}", *(f(exact(R, s, 2.0, 1.0)[0]) for s in (0, 1))])
    return dict(zip(TABLES, (curves, low, charge, shaking, heh)))


# checks --------------------------------------------------------------------------------------------------------------------

def table(name, folder=os.path.join(HERE, "extract")):
    with open(os.path.join(folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.8g}, want {want:.8g} within {tol:g}")


def check():
    count = 0
    for row in table("curves"):
        r = {k: float(v) for k, v in row.items()}
        R, z = r["R_bohr"], r["zeta"]
        for names, want in ((("E_sum", "Ek_sum", "Ep_sum"), two(R)), (("E_size", "Ek_size", "Ep_size"), two(R, z)), (("E_difference",), two(R, 1, -1)),
                            (("S",), parts(R)), (("E_g",), (r["Ek_g"] + r["Ep_g"],))):
            for n, w in zip(names, want):
                near(f"{n} at {R:g} bohr", r[n], w, 3e-8)
                count += 1
        if not r["E_g"] <= r["E_size"] <= r["E_sum"] + 1e-8:   # no guess may lie below the exact energy
            faults.append(f"order at {R:g} bohr")
            print(f"fault: the three energies at {R:g} bohr are not in order")
        if R >= 15:                                            # far away: a field leans the atom, and its slope adds a little
            near(f"mean of the two states at {R:g} bohr", (r["E_g"] + r["E_u"]) / 2 + 0.5, -2.25 / R**4 - 7.5 / R**6, 5e-7)
            count += 1
    low = {r["function"]: r for r in table("lowest")}
    for name in ("exact", "two functions, best size"):
        near("the half rule: " + name, float(low[name]["Ek"]), -float(low[name]["E"]), 2e-6)
        count += 1
    for r in low.values():
        near("depth: " + r["function"], float(r["depth_eV"]), (-0.5 - float(r["E"])) * HARTREE, 2e-5)
        count += 1
    depth = float(low["exact"]["depth_eV"])
    for r in table("shaking"):
        near("depth and shaking of " + r["ion"], float(r["zero_point_eV"]) + float(r["depth_left_eV"]), depth, 2e-4)
        near("the depth of NIST for " + r["ion"], float(r["depth_left_eV"]), NIST[r["ion"]], 2e-3)
        count += 2
    print(f"{count} numbers were checked")


def again(out):
    os.makedirs(out, exist_ok=True)
    for name, rows in calculate().items():
        with open(os.path.join(out, name + ".csv"), "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows(rows)
        if os.path.exists(os.path.join(HERE, "extract", name + ".csv")):
            for new, old in zip(table(name, out), table(name), strict=True):
                for k in new:
                    try:
                        near(f"{name}, {k}", float(new[k]), float(old[k]), 2e-4 if name in ("charge", "shaking") else 2e-7)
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
