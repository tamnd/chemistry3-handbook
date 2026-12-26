"""F6, Chapter 8, fig:smo-lab-sheet. The heaps of the home lab, counted by trying all ways."""

from _f6_08 import FLOOR, FULL, GREY, INK, PYRAMID, SOURCE, TETRA, ALL, canvas, card, figure, itertools, mark, say, solid


def parity(p):
    return sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2


def turns(kind):
    """The ways in which a turn can change the places 0 to 3 of a shape."""
    perms = list(itertools.permutations(range(4)))
    if kind == "tetrahedron":
        return [p for p in perms if parity(p) == 0]
    square = [p for p in perms if all((p[k] - p[(k + 1) % 4]) % 4 in (1, 3) for k in range(4))]
    return square if kind == "square" else [p for p in square if all((p[(k + 1) % 4] - p[k]) % 4 == 1 for k in range(4))]


def heaps(kind, kinds):
    return len({min("".join(w[t[k]] for k in range(4)) for t in turns(kind)) for w in set(itertools.permutations(kinds))})


ROWS = {kind: (heaps(kind, "RRBB"), heaps(kind, "RBYG")) for kind in ("square", "pyramid", "tetrahedron")}
assert ROWS == {"square": (2, 3), "pyramid": (2, 6), "tetrahedron": (1, 2)}
SHELF = (1, 2)


@figure("f6-08-lab-count-sheet", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="A table with a drawing in each row. The square has 2 heaps with two red and two blue, and 3 with four colours. The pyramid with carbon on top has 2 and 6. The tetrahedron has 1 and 2. The last row is the shelf: 1 and 2, as the tetrahedron.")
def sheet(c):
    canvas(c, FULL, 3.0)
    say(c, 8.0, 7.25, "two red, two blue", color=GREY)
    say(c, 11.5, 7.25, "four colours", color=GREY)
    for i, (kind, numbers) in enumerate(ROWS.items()):
        y = 5.95 - 1.85 * i
        same = numbers == SHELF
        card(c, 0.05, y - 0.86, 13.4, y + 0.86, SOURCE if same else GREY, 0.95 if same else 0.98, 1.1 if same else 0.6)
        if kind == "square":
            p = [(1.35 - 0.5, y + 0.5), (1.35 + 0.5, y + 0.5), (1.35 + 0.5, y - 0.5), (1.35 - 0.5, y - 0.5)]
            c.path(p, closed=True, color=INK, width=1.2)
            for q, k in zip(p, "RBYG", strict=True):
                mark(c, *q, k, 0.15)
        elif kind == "pyramid":
            solid(c, 1.35, y + 0.1, 0.72, PYRAMID, "RBYG", turn=22, tilt=24, r=0.15, edges=FLOOR, core_at=(0, 0, 0.7))
        else:
            solid(c, 1.35, y - 0.12, 0.72, TETRA, "RBYG", turn=20, tilt=16, r=0.15, edges=ALL)
        say(c, 3.0, y, "pyramid, carbon on top" if kind == "pyramid" else kind, pos="right")
        for x, n in zip((8.0, 11.5), numbers, strict=True):
            c.text((x, y), rf"\textbf{{{n}}}", color=SOURCE if same else INK)
    c.segment((0.05, 0.95), (13.4, 0.95), color=GREY, width=0.8)
    say(c, 3.0, 0.45, "the shelf", pos="right", color=SOURCE)
    for x, n in zip((8.0, 11.5), SHELF, strict=True):
        c.text((x, 0.45), rf"\textbf{{{n}}}", color=SOURCE)
