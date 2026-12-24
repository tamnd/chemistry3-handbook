"""The point groups of F7 and its tables of characters, with the axes that I2 uses too. No writer types a character: a figure or a
page takes its table from this file.

    from _f7_groups import GROUP, HEAD, ROWS, STAY, XYZ, chars, fall, held, show
    len(GROUP["Td"])                              # 24
    fall("D4h", D)                                # {'A1g': 1, 'B1g': 1, 'B2g': 1, 'Eg': 1}
    vibrations("C2v", WATER)                      # {'A1': 2, 'B2': 1}
    held("C2v")["B2"]                             # ['y', 'R_x', 'yz']

Run the file to check it: python figs/F7/_f7_groups.py builds each group from one to four moves, finds its classes, and compares them with
the printed head. It tests the length of the rows and the right angles between them, and finds by projection where x, y, z, the
turns and the d functions belong. This confirms the tables that stand here. It is no proof for all groups.

The axes
--------
C2v            z is the axis, and the molecule lies in the plane yz. So x is B1 and y is B2. Many books take xz, and then B1 and
               B2 change places.
C3v, D3h, D3d  z is the main axis. In C3v and D3h a mirror sv holds z and x, and in D3, D3h and D3d an axis C2 lies on x.
C4v, D4h, Oh   the atoms around the centre stand on the axes. C2' and sv go through atoms, C2'' and sd between them.
D2d            C2' lies on x and y, and the two mirrors sd lie between them.
D6h            C2' and sv go through atoms of benzene, C2'' and sd between them. An atom stands on x.
Td             the axes of the cube are x, y and z, and the atoms stand on four corners of the cube.

A matrix is a tuple of three rows. mul(a, b) does b first and then a.
"""
import itertools
import math

ONE = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
INV = ((-1, 0, 0), (0, -1, 0), (0, 0, -1))


def mul(a, b):
    return tuple(tuple(round(sum(a[i][k] * b[k][j] for k in range(3)), 7) + 0.0 for j in range(3)) for i in range(3))


def act(m, v):
    return tuple(sum(m[i][k] * v[k] for k in range(3)) for i in range(3))


def trace(m):
    return m[0][0] + m[1][1] + m[2][2]


def det(m):
    return sum(m[0][i] * (m[1][(i + 1) % 3] * m[2][(i + 2) % 3] - m[1][(i + 2) % 3] * m[2][(i + 1) % 3]) for i in range(3))


def turn(n, axis=(0, 0, 1), k=1):
    t = 2 * math.pi * k / n
    c, s = math.cos(t), math.sin(t)
    L = math.sqrt(sum(a * a for a in axis))
    x, y, z = (a / L for a in axis)
    C = 1 - c
    return tuple(tuple(round(v, 12) for v in r) for r in ((c + x * x * C, x * y * C - z * s, x * z * C + y * s),
                 (y * x * C + z * s, c + y * y * C, y * z * C - x * s), (z * x * C - y * s, z * y * C + x * s, c + z * z * C)))


def mirror(normal):
    return mul(INV, turn(2, normal))


def improper(n, axis=(0, 0, 1), k=1):
    return mul(mirror(axis), turn(n, axis, k)) if k % 2 else turn(n, axis, k)


def make(gens):
    gens = [mul(ONE, g) for g in gens]
    one = mul(ONE, ONE)
    found, new = {one}, [one]
    while new:
        new = [m for m in {mul(a, g) for a in new for g in gens} if not any(close(m, f) for f in found)]
        found.update(new)
        if len(found) > 400:
            raise ValueError("no finite group")
    return sorted(found)


def close(a, b):
    return all(abs(a[i][j] - b[i][j]) < 1e-4 for i in range(3) for j in range(3))


def index(group, m):
    for i, g in enumerate(group):
        if close(g, m):
            return i
    raise ValueError("not in the group")


def inverse(m):
    return tuple(zip(*m))


def classes(group):
    left, out = set(range(len(group))), []
    while left:
        a = min(left)
        c = {index(group, mul(mul(g, group[a]), inverse(g))) for g in group}
        out.append(sorted(c))
        left -= c
    return out


def kind(m):
    """E, C_n, i, S_n or s, with the axis or the line on the mirror."""
    d = round(det(m))
    p = m if d > 0 else mul(INV, m)
    c = max(-1.0, min(1.0, (trace(p) - 1) / 2))
    ang = round(math.degrees(math.acos(c)), 3)
    if ang < 0.01:
        return "E" if d > 0 else "i"
    if d < 0:
        ang = round(180 - ang, 3)             # the turn that goes with the mirror
        if ang < 0.01:
            return "s"
    for n in range(2, 13):
        for k in range(1, n):
            if math.gcd(n, k) == 1 and abs(ang - 360 * k / n) < 0.05:
                w = ("C" if d > 0 else "S") + str(n)
                return w if k == 1 else w + "^" + str(k)
    raise ValueError(ang)


X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
GENS = {
    "C1": [], "Cs": [mirror(Z)], "Ci": [INV], "C2": [turn(2)], "C3": [turn(3)], "C4": [turn(4)], "C5": [turn(5)], "C6": [turn(6)],
    "S4": [improper(4)], "S6": [improper(6)],
    "C2v": [turn(2), mirror(X)], "C3v": [turn(3), mirror(Y)], "C4v": [turn(4), mirror(Y)], "C5v": [turn(5), mirror(Y)], "C6v": [turn(6), mirror(Y)],
    "C2h": [turn(2), INV], "C3h": [turn(3), mirror(Z)], "C4h": [turn(4), INV], "C6h": [turn(6), INV],
    "D2": [turn(2), turn(2, X)], "D3": [turn(3), turn(2, X)], "D4": [turn(4), turn(2, X)], "D6": [turn(6), turn(2, X)],
    "D2h": [turn(2), turn(2, X), INV], "D3h": [turn(3), turn(2, X), mirror(Z)], "D4h": [turn(4), turn(2, X), INV],
    "D5h": [turn(5), turn(2, X), mirror(Z)], "D6h": [turn(6), turn(2, X), INV], "D8h": [turn(8), turn(2, X), INV],
    "D2d": [improper(4), turn(2, X)], "D3d": [turn(3), turn(2, X), INV], "D4d": [improper(8), turn(2, X)], "D5d": [turn(5), turn(2, X), INV],
    "T": [turn(2), turn(3, (1, 1, 1))], "Td": [improper(4), turn(3, (1, 1, 1))], "Th": [turn(2), turn(3, (1, 1, 1)), INV],
    "O": [turn(4), turn(4, X)], "Oh": [turn(4), turn(4, X), INV],
}
G5 = (1 + math.sqrt(5)) / 2
GENS["I"] = [turn(2), turn(3, (1, 1, 1)), turn(5, (0, 1, G5))]
GENS["Ih"] = GENS["I"] + [INV]

GROUP = {n: make(g) for n, g in GENS.items()}

# the classes with the number of their moves, in the order of print
_HEADS = {"C2v": "E C2 s(xz) s(yz)", "C3v": "E 2C3 3sv", "C2h": "E C2 i sh", "D2h": "E C2(z) C2(y) C2(x) i s(xy) s(xz) s(yz)",
      "D3": "E 2C3 3C2", "C4v": "E 2C4 C2 2sv 2sd", "D3h": "E 2C3 3C2 sh 2S3 3sv",
      "D4h": "E 2C4 C2 2C2' 2C2'' i 2S4 sh 2sv 2sd", "O": "E 8C3 6C2' 6C4 3C2", "Td": "E 8C3 3C2 6S4 6sd",
      "Oh": "E 8C3 6C2' 6C4 3C2 i 8S6 6sd 6S4 3sh",
      "D6": "E 2C6 2C3 C2 3C2' 3C2''", "D6h": "E 2C6 2C3 C2 3C2' 3C2'' i 2S3 2S6 sh 3sd 3sv",
      "D2d": "E 2S4 C2 2C2' 2sd", "D3d": "E 2C3 3C2 i 2S6 3sd"}
ROWS = {
    "C2v": {"A1": (1, 1, 1, 1), "A2": (1, 1, -1, -1), "B1": (1, -1, 1, -1), "B2": (1, -1, -1, 1)},
    "C3v": {"A1": (1, 1, 1), "A2": (1, 1, -1), "E": (2, -1, 0)},
    "D3": {"A1": (1, 1, 1), "A2": (1, 1, -1), "E": (2, -1, 0)},
    "C4v": {"A1": (1, 1, 1, 1, 1), "A2": (1, 1, 1, -1, -1), "B1": (1, -1, 1, 1, -1), "B2": (1, -1, 1, -1, 1), "E": (2, 0, -2, 0, 0)},
    "D2d": {"A1": (1, 1, 1, 1, 1), "A2": (1, 1, 1, -1, -1), "B1": (1, -1, 1, 1, -1), "B2": (1, -1, 1, -1, 1), "E": (2, 0, -2, 0, 0)},
    "O": {"A1": (1, 1, 1, 1, 1), "A2": (1, 1, -1, -1, 1), "E": (2, -1, 0, 0, 2), "T1": (3, 0, -1, 1, -1), "T2": (3, 0, 1, -1, -1)},
    "Td": {"A1": (1, 1, 1, 1, 1), "A2": (1, 1, 1, -1, -1), "E": (2, -1, 2, 0, 0), "T1": (3, 0, -1, 1, -1), "T2": (3, 0, -1, -1, 1)},
    "D6": {"A1": (1, 1, 1, 1, 1, 1), "A2": (1, 1, 1, 1, -1, -1), "B1": (1, -1, 1, -1, 1, -1), "B2": (1, -1, 1, -1, -1, 1),
           "E1": (2, 1, -1, -2, 0, 0), "E2": (2, -1, -1, 2, 0, 0)}}


def _centre(rows):
    out = {n + "g": r + r for n, r in rows.items()}
    out.update({n + "u": r + tuple(-v for v in r) for n, r in rows.items()})
    return out


def _plane(rows):
    out = {n + "'": r + r for n, r in rows.items()}
    out.update({n + "''": r + tuple(-v for v in r) for n, r in rows.items()})
    return out


ROWS["C2h"] = _centre({"A": (1, 1), "B": (1, -1)})
ROWS["D2h"] = _centre({"A": (1, 1, 1, 1), "B1": (1, 1, -1, -1), "B2": (1, -1, 1, -1), "B3": (1, -1, -1, 1)})
ROWS["D3h"] = _plane(ROWS["D3"])
ROWS["D3d"] = _centre(ROWS["D3"])
ROWS["D4h"] = _centre(ROWS["C4v"])
ROWS["Oh"] = _centre(ROWS["O"])
ROWS["D6h"] = _centre(ROWS["D6"])


def _axis(m):
    p = m if det(m) > 0 else mul(INV, m)
    for v in itertools.product((0, 1, 0.37, -0.61), repeat=3):
        w = tuple(a + b for a, b in zip(v, act(p, v)))
        if max(map(abs, w)) > 1e-3:
            L = math.sqrt(sum(a * a for a in w))
            return tuple(a / L for a in w)


def name(g, m):
    """The name of the class of a move in the head of the table."""
    k = kind(m)
    if k in ("E", "i"):
        return k
    if k[0] in "CS" and k not in ("C2",):
        return k.split("^")[0]
    a = _axis(m)
    on = [abs(abs(c) - 1) < 1e-4 for c in a]
    through = any(abs(abs(a[0] * math.cos(t) + a[1] * math.sin(t)) - 1) < 1e-4 for t in [math.pi * j / (3 if g in ("D6h", "D6", "D3h", "D3d", "C3v", "D3") else 2) for j in range(6)])
    if g in ("O", "Oh", "Td"):
        if k == "C2":
            return "C2" if any(on) else "C2'"
        return "sh" if any(on) else "sd"
    if g == "C2v" and k == "s":
        return "s(yz)" if on[0] else "s(xz)"
    if g == "D2h":
        c = "xyz"[on.index(True)]
        return f"C2({c})" if k == "C2" else {"x": "s(yz)", "y": "s(xz)", "z": "s(xy)"}[c]
    if k == "C2":
        if on[2] or g in ("D3", "D3h", "D3d"):
            return "C2"
        return "C2'" if through else "C2''"
    if on[2]:
        return "sh"
    if g in ("C3v", "D3h"):
        return "sv"
    if g in ("D2d", "D3d"):
        return "sd"
    if g in ("C4v", "D4h"):
        return "sv" if through else "sd"
    # D6h: i times C2' is sd in the order of print, i times C2'' is sv
    return "sd" if through else "sv"


def split(w):
    h = "".join(itertools.takewhile(str.isdigit, w))
    return int(h or 1), w[len(h):]


HEAD = {g: [split(w) for w in s.split()] for g, s in _HEADS.items()}
CLASS = {g: [[m for m in GROUP[g] if name(g, m) == w] for _, w in HEAD[g]] for g in HEAD}


def chars(g, f):
    """The value of f for one move of each class, tested to be equal in the class."""
    out = []
    for c in CLASS[g]:
        v = [f(m) for m in c]
        assert max(v) - min(v) < 1e-4, (g, v)
        out.append(round(v[0], 6))
    return out


def fall(g, f):
    x = f if isinstance(f, (list, tuple)) else chars(g, f)
    h, out = len(GROUP[g]), {}
    for r, row in ROWS[g].items():
        n = sum(k * a * b for (k, _), a, b in zip(HEAD[g], x, row)) / h
        assert abs(n - round(n)) < 1e-4, (g, r, n, x)
        if round(n):
            out[r] = round(n)
    return out


def show(d):
    return " + ".join((str(v) if v > 1 else "") + k for k, v in d.items())


def XYZ(m):
    return trace(m)


def TURN(m):
    return trace(m) * round(det(m))


def SYM2(f):
    """The products of two functions, x^2 to yz for f = XYZ."""
    return lambda m: (f(m) ** 2 + f(mul(m, m))) / 2


def STAY(places):
    return lambda m: sum(all(abs(a - b) < 1e-4 for a, b in zip(act(m, p), p)) for p in places)


def D(m):
    return SYM2(XYZ)(m) - 1


def arrows(g, atoms):
    """The characters of the three arrows on each atom."""
    return [a * b for a, b in zip(chars(g, STAY(atoms)), chars(g, XYZ))]


def vibrations(g, atoms):
    """The rows of the vibrations: all arrows without the three of travel and the three of turning. The molecule is not straight."""
    return fall(g, [a - b - c for a, b, c in zip(arrows(g, atoms), chars(g, XYZ), chars(g, TURN))])


def product(g, *rows):
    """The characters of the product of some rows."""
    return [math.prod(v) for v in zip(*(ROWS[g][r] for r in rows))]


# Where a function belongs. A step or a turn is a vector, and a d function is a table of 3 x 3 numbers.
STEPS = {"x": X, "y": Y, "z": Z}
TURNS = {"R_x": X, "R_y": Y, "R_z": Z}
SHELL = {"z^2": ((-1, 0, 0), (0, -1, 0), (0, 0, 2)), "x^2 - y^2": ((1, 0, 0), (0, -1, 0), (0, 0, 0)), "xy": ((0, 1, 0), (1, 0, 0), (0, 0, 0)),
         "xz": ((0, 0, 1), (0, 0, 0), (1, 0, 0)), "yz": ((0, 0, 0), (0, 0, 1), (0, 1, 0))}


def moved(m, f):
    """The function with the name f after the move m, as a flat list of numbers."""
    if f in STEPS:
        return act(m, STEPS[f])
    if f in TURNS:
        return tuple(det(m) * v for v in act(m, TURNS[f]))
    return tuple(v for row in mul(mul(m, SHELL[f]), inverse(m)) for v in row)


def held(g):
    """The functions x, y, z, the turns and the d functions in each row, found with the projection onto the row."""
    out = {r: [] for r in ROWS[g]}
    for f in (*STEPS, *TURNS, *SHELL):
        home = []
        for r, row in ROWS[g].items():
            total = [0.0] * len(moved(ONE, f))
            for value, moves in zip(row, CLASS[g]):
                for m in moves:
                    total = [a + value * b for a, b in zip(total, moved(m, f))]
            if max(map(abs, total)) > 1e-3:
                home.append(r)
                want = [len(GROUP[g]) / row[0] * v for v in moved(ONE, f)]
                assert max(abs(a - b) for a, b in zip(total, want)) < 1e-3, (g, f, r)
        assert len(home) == 1, (g, f, home)
        out[home[0]].append(f)
    return out


# Shapes for the tests: only the directions count, so a length is a number that is easy to read.
WATER = [(0, 0, 0), (0, 1, -1), (0, -1, -1)]
AMMONIA = [(0, 0, 0)] + [act(turn(3, k=k), (1, 0, -0.4)) for k in range(3)]
FLAT3 = [(0, 0, 0)] + [act(turn(3, k=k), X) for k in range(3)]
METHANE = [(0, 0, 0), (1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]
OCTAHEDRON = [(0, 0, 0)] + [tuple(s * v for v in a) for a in (X, Y, Z) for s in (1, -1)]
BENZENE = [act(turn(6, k=k), (r, 0, 0)) for r in (1.4, 2.5) for k in range(6)]


def check():
    for g in HEAD:
        h = len(GROUP[g])
        assert sum(k for k, _ in HEAD[g]) == h, g
        for (k, w), c in zip(HEAD[g], CLASS[g]):
            assert len(c) == k, (g, w, k, len(c))
        found = sorted(sorted(c) for c in classes(GROUP[g]))
        mine = sorted(sorted(index(GROUP[g], m) for m in c) for c in CLASS[g])
        assert found == mine, g
        rows = list(ROWS[g].values())
        assert len(rows) == len(HEAD[g]) and sum(r[0] ** 2 for r in rows) == h
        for a, b in itertools.combinations_with_replacement(range(len(rows)), 2):
            s = sum(k * x * y for (k, _), x, y in zip(HEAD[g], rows[a], rows[b]))
            assert s == (h if a == b else 0), (g, a, b)
        assert sum(map(len, held(g).values())) == 11
    sizes = {n: len(GROUP[n]) for n in ("C2v", "C3v", "D3h", "D4h", "D6h", "Td", "O", "Oh", "Ih")}
    assert sizes == {"C2v": 4, "C3v": 6, "D3h": 12, "D4h": 16, "D6h": 24, "Td": 24, "O": 24, "Oh": 48, "Ih": 120}
    assert held("C2v")["B1"] == ["x", "R_y", "xz"] and held("C2v")["B2"] == ["y", "R_x", "yz"]          # the choice of axes
    assert held("D4h")["B1g"] == ["x^2 - y^2"] and held("Oh")["Eg"] == ["z^2", "x^2 - y^2"]
    assert vibrations("C2v", WATER) == {"A1": 2, "B2": 1} and vibrations("C3v", AMMONIA) == {"A1": 2, "E": 2}
    assert vibrations("D3h", FLAT3) == {"A1'": 1, "E'": 2, "A2''": 1} and vibrations("Td", METHANE) == {"A1": 1, "E": 1, "T2": 2}
    assert vibrations("Oh", OCTAHEDRON) == {"A1g": 1, "Eg": 1, "T2g": 1, "T1u": 2, "T2u": 1}
    assert vibrations("D6h", BENZENE) == {"A1g": 2, "A2g": 1, "B2g": 2, "E1g": 1, "E2g": 4, "A2u": 1, "B1u": 2, "B2u": 2, "E1u": 3, "E2u": 2}
    assert fall("C3v", product("C3v", "E", "E")) == {"A1": 1, "A2": 1, "E": 1}
    return len(HEAD)


if __name__ == "__main__":
    print("the tables of characters of F7:", check(), "checked")
    for g in HEAD:
        print(f"{g:4}", "; ".join(f"{r}: {', '.join(f)}" for r, f in held(g).items() if f))
