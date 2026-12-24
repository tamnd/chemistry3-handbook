"""The seven tables of characters that I2 uses, with one choice of axes for all chapters.

    from _i2_symmetry import TABLES, D, SIGMA, PI, fall
    fall("Oh", D)                     # {'eg': 1, 't2g': 1}
    fall("D4h", D)                    # {'a1g': 1, 'b1g': 1, 'b2g': 1, 'eg': 1}

Run the file to check it: python _i2_symmetry.py builds each group from its turns and mirrors, counts the operations of each class,
tests that the rows are orthogonal, and works out again where the d functions and the clouds of the ligands fall. With the word
"markdown" it prints the tables as the plan and the front matter have them.

The choice of axes
------------------
Oh, O    the ligands stand on +-x, +-y and +-z. C2' goes between two ligands, C2 is C4 done twice.
Td       the axes of the cube are x, y and z, and the ligands stand on four corners of the cube: (1,1,1), (1,-1,-1), (-1,1,-1) and
         (-1,-1,1). S4 lies on x, y and z.
D4h      z is the axis C4, and the ligands of the square stand on +-x and +-y. C2' goes through ligands, C2'' between them. The mirrors
         sv hold z and a ligand (xz and yz), the mirrors sd go between. So x^2 - y^2 is b1g and aims at the ligands, and xy is b2g.
C4v      z is the axis, and the ligands of the base stand on +-x and +-y. sv holds ligands, sd goes between. x^2 - y^2 is b1, xy is b2.
D3       z is the axis C3 of the propeller, and one axis C2 lies on x.
C2v      z is the axis C2, and the two ligands that are alike lie in the plane yz, as the two hydrogen atoms of water do. So x is b1 and
         y is b2. Books that put the molecule into xz exchange the names b1 and b2.

A capital letter names a row of a table (T2g), and a small letter an orbital or a cloud that belongs to it (t2g).
"""

import itertools
import math

# group: (generators as signed permutations or as matrices, classes with the number of operations, rows)
_S = {"Oh": "E 8C3 6C2' 6C4 3C2 i 8S6 6sd 6S4 3sh", "O": "E 8C3 6C2' 6C4 3C2", "Td": "E 8C3 3C2 6S4 6sd",
      "D4h": "E 2C4 C2 2C2' 2C2'' i 2S4 sh 2sv 2sd", "C4v": "E 2C4 C2 2sv 2sd", "D3": "E 2C3 3C2", "C2v": "E C2 s(xz) s(yz)"}
_ROWS = {
    "O": {"A1": (1, 1, 1, 1, 1), "A2": (1, 1, -1, -1, 1), "E": (2, -1, 0, 0, 2), "T1": (3, 0, -1, 1, -1), "T2": (3, 0, 1, -1, -1)},
    "Td": {"A1": (1, 1, 1, 1, 1), "A2": (1, 1, 1, -1, -1), "E": (2, -1, 2, 0, 0), "T1": (3, 0, -1, 1, -1), "T2": (3, 0, -1, -1, 1)},
    "C4v": {"A1": (1, 1, 1, 1, 1), "A2": (1, 1, 1, -1, -1), "B1": (1, -1, 1, 1, -1), "B2": (1, -1, 1, -1, 1), "E": (2, 0, -2, 0, 0)},
    "D3": {"A1": (1, 1, 1), "A2": (1, 1, -1), "E": (2, -1, 0)},
    "C2v": {"A1": (1, 1, 1, 1), "A2": (1, 1, -1, -1), "B1": (1, -1, 1, -1), "B2": (1, -1, -1, 1)}}


def _with_centre(rows):
    """The rows of a group that has the centre as well: each row twice, with g and with u."""
    out = {n + "g": r + r for n, r in rows.items()}
    out.update({n + "u": r + tuple(-v for v in r) for n, r in rows.items()})
    return out


_ROWS["Oh"] = _with_centre(_ROWS["O"])
_ROWS["D4h"] = _with_centre(_ROWS["C4v"])       # D4 has the numbers of C4v, with C2' and C2'' for sv and sd

# what each row holds: the functions s, p and d in it
FUNCTIONS = {
    "Oh": {"A1g": "x^2 + y^2 + z^2", "Eg": "z^2, x^2 - y^2", "T2g": "xy, xz, yz", "T1u": "x, y, z"},
    "O": {"A1": "x^2 + y^2 + z^2", "E": "z^2, x^2 - y^2", "T1": "x, y, z", "T2": "xy, xz, yz"},
    "Td": {"A1": "x^2 + y^2 + z^2", "E": "z^2, x^2 - y^2", "T2": "x, y, z; xy, xz, yz"},
    "D4h": {"A1g": "z^2", "B1g": "x^2 - y^2", "B2g": "xy", "Eg": "xz, yz", "A2u": "z", "Eu": "x, y"},
    "C4v": {"A1": "z; z^2", "B1": "x^2 - y^2", "B2": "xy", "E": "x, y; xz, yz"},
    "D3": {"A1": "z^2", "A2": "z", "E": "x, y; x^2 - y^2, xy; xz, yz"},
    "C2v": {"A1": "z; z^2, x^2 - y^2", "A2": "xy", "B1": "x; xz", "B2": "y; yz"}}

TABLES = {g: {"classes": _S[g].split(), "rows": _ROWS[g]} for g in ("Oh", "O", "Td", "D4h", "C4v", "D3", "C2v")}

_h = math.sqrt(3) / 2
C4Z, C4X = ((0, -1, 0), (1, 0, 0), (0, 0, 1)), ((1, 0, 0), (0, 0, -1), (0, 1, 0))
C2X, INV = ((1, 0, 0), (0, -1, 0), (0, 0, -1)), ((-1, 0, 0), (0, -1, 0), (0, 0, -1))
C3Z, C3D = ((-0.5, -_h, 0), (_h, -0.5, 0), (0, 0, 1)), ((0, 0, 1), (1, 0, 0), (0, 1, 0))
S4Z, MXZ = ((0, -1, 0), (1, 0, 0), (0, 0, -1)), ((1, 0, 0), (0, -1, 0), (0, 0, 1))
C2Z = ((-1, 0, 0), (0, -1, 0), (0, 0, 1))
_GENERATORS = {"Oh": (C4Z, C4X, INV), "O": (C4Z, C4X), "Td": (S4Z, C3D), "D4h": (C4Z, C2X, INV), "C4v": (C4Z, MXZ), "D3": (C3Z, C2X),
               "C2v": (C2Z, MXZ)}


def _times(a, b):
    return tuple(tuple(round(sum(a[i][k] * b[k][j] for k in range(3)), 9) + 0.0 for j in range(3)) for i in range(3))


def group(name):
    """All operations of a group, as matrices, made from two or three of them."""
    one = ((1.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 0.0, 1.0))
    found, new = {one}, [one]
    while new:
        new = [m for m in {_times(a, g) for a in new for g in _GENERATORS[name]} if m not in found]
        found.update(new)
    return sorted(found)


def _apply(m, v):
    return tuple(sum(m[i][k] * v[k] for k in range(3)) for i in range(3))


def _kind(name, m):
    """The class of an operation, from its trace, its determinant and the place of its axis or mirror."""
    trace = round(sum(m[i][i] for i in range(3)), 6)
    det = round(sum(m[0][i] * (m[1][(i + 1) % 3] * m[2][(i + 2) % 3] - m[1][(i + 2) % 3] * m[2][(i + 1) % 3]) for i in range(3)))
    turn = {3: "E", 1: "C4", 0: "C3", -1: "C2"}[round(trace * det)]
    word = turn if det > 0 else {"E": "i", "C4": "S4", "C3": "S6", "C2": "s"}[turn]
    if turn != "C2":
        return word
    # the axis, or the line that stands on the mirror
    proper = m if det > 0 else tuple(tuple(-v for v in r) for r in m)
    axis = next(w for v in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, -1, 0), (1, 0, -1), (0, 1, -1))
                for w in [tuple(a + b for a, b in zip(v, _apply(proper, v)))] if max(map(abs, w)) > 1e-6)
    zeros = sum(abs(a) < 1e-6 for a in axis)          # 2: the axis lies on x, y or z
    on_z = zeros == 2 and abs(axis[2]) > 1e-6
    if name in ("Oh", "O", "Td"):
        return (("C2" if zeros == 2 else "C2'") if det > 0 else ("sh" if zeros == 2 else "sd"))
    if name in ("D4h", "C4v"):
        if on_z:
            return "C2" if det > 0 else "sh"
        return (("C2'" if zeros == 2 else "C2''") if det > 0 else ("sv" if zeros == 2 else "sd"))
    if name == "C2v" and det < 0:
        return "s(yz)" if abs(axis[0]) > 1e-6 else "s(xz)"
    return "C2"


def _count(word):
    head = "".join(itertools.takewhile(str.isdigit, word))
    return int(head or 1), word[len(head):]


def _tensor(name):
    """The function as a symmetric matrix with the length 1, so that a product of two of them is an overlap."""
    r, s = 1 / math.sqrt(2), 1 / math.sqrt(6)
    return {"z^2": ((-s, 0, 0), (0, -s, 0), (0, 0, 2 * s)), "x^2 - y^2": ((r, 0, 0), (0, -r, 0), (0, 0, 0)),
            "xy": ((0, r, 0), (r, 0, 0), (0, 0, 0)), "xz": ((0, 0, r), (0, 0, 0), (r, 0, 0)), "yz": ((0, 0, 0), (0, 0, r), (0, r, 0))}[name]


def D(m, names=("z^2", "x^2 - y^2", "xy", "xz", "yz")):
    """The character of an operation in the space of the d functions, or of some of them."""
    turned = lambda t: _times(_times(m, t), tuple(zip(*m)))
    return sum(sum(a * b for r, q in zip(_tensor(n), turned(_tensor(n))) for a, b in zip(r, q)) for n in names)


OCTAHEDRON = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
TETRAHEDRON = ((1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1))
SQUARE = OCTAHEDRON[:4]


def _same(a, b):
    return all(abs(x - y) < 1e-6 for x, y in zip(a, b))


def SIGMA(places=OCTAHEDRON):
    """The clouds that aim at the metal, one on each ligand: the character is the number of ligands that stay."""
    return lambda m: sum(_same(_apply(m, p), p) for p in places)


def PI(places=OCTAHEDRON):
    """Two clouds on each ligand that stand across the bond."""
    trace = lambda m: sum(m[i][i] for i in range(3))
    along = lambda m, p: sum(a * b for a, b in zip(_apply(m, p), p)) / sum(a * a for a in p)
    return lambda m: sum(trace(m) - along(m, p) for p in places if _same(_apply(m, p), p))


def fall(name, character):
    """How often each row of a table is in a space, with small letters: {'eg': 1, 't2g': 1}."""
    table, ops = TABLES[name], group(name)
    where = {_count(c)[1]: k for k, c in enumerate(table["classes"])}
    out = {}
    for row, numbers in table["rows"].items():
        n = sum(numbers[where[_kind(name, m)]] * character(m) for m in ops) / len(ops)
        if abs(n - round(n)) > 1e-6:
            raise ValueError(f"{row} is {n} times in it")
        if round(n):
            out[row[0].lower() + row[1:]] = round(n)
    return out


def check():
    for name, table in TABLES.items():
        ops, counts = group(name), dict(reversed(_count(c)) for c in table["classes"])
        found = {}
        for m in ops:
            found[_kind(name, m)] = found.get(_kind(name, m), 0) + 1
        assert found == counts, (name, found, counts)
        rows = list(table["rows"].values())
        assert len(rows) == len(counts) and sum(r[0] ** 2 for r in rows) == len(ops), name
        for a, b in itertools.combinations_with_replacement(rows, 2):
            assert sum(n * x * y for n, x, y in zip(counts.values(), a, b)) == (len(ops) if a is b else 0), (name, a, b)
        for row, text in FUNCTIONS[name].items():       # each function of the last column has the characters of its row
            for part in text.split("; "):
                names = part.split(", ")
                if all(n in ("z^2", "x^2 - y^2", "xy", "xz", "yz") for n in names):
                    got = fall(name, lambda m, names=names: D(m, names))
                    label = row[0].lower() + row[1:]
                    assert got == {label: len(names) // rows_dim(table, row)}, (name, row, part, got)
                elif all(n in "xyz" for n in names):
                    got = fall(name, lambda m, names=names: sum(m["xyz".index(n)]["xyz".index(n)] for n in names))
                    assert got == {row[0].lower() + row[1:]: 1}, (name, row, part, got)
    assert fall("Oh", D) == {"eg": 1, "t2g": 1} and fall("Td", D) == {"e": 1, "t2": 1}
    assert fall("D4h", D) == {"a1g": 1, "b1g": 1, "b2g": 1, "eg": 1} and fall("D3", D) == {"a1": 1, "e": 2}
    assert fall("Oh", SIGMA()) == {"a1g": 1, "eg": 1, "t1u": 1} and fall("Oh", PI()) == {"t1g": 1, "t2g": 1, "t1u": 1, "t2u": 1}
    assert fall("Td", SIGMA(TETRAHEDRON)) == {"a1": 1, "t2": 1} and fall("Td", PI(TETRAHEDRON)) == {"e": 1, "t1": 1, "t2": 1}
    assert fall("D4h", SIGMA(SQUARE)) == {"a1g": 1, "b1g": 1, "eu": 1}


def rows_dim(table, row):
    return table["rows"][row][0]


def markdown():
    def nice(text, signs=(("''", "″"), ("'", "′"), ("sh", "σ_h"), ("sv", "σ_v"), ("sd", "σ_d"), ("s(", "σ("), ("^2", "²"), ("-", "−"))):
        for a, b in signs:
            text = text.replace(a, b)
        return text

    for name, table in TABLES.items():
        print(f"\n**{name}**, {len(group(name))} operations\n\n| | " + " | ".join(nice(c) for c in table["classes"]) + " | holds |")
        print("| --- " * (len(table["classes"]) + 2) + "|")
        for row, numbers in table["rows"].items():
            print(f"| {row} | " + " | ".join(nice(str(v)) for v in numbers) + f" | {nice(FUNCTIONS[name].get(row, ''))} |")


if __name__ == "__main__":
    import sys

    check()
    markdown() if "markdown" in sys.argv else print("seven tables, all checks hold")
