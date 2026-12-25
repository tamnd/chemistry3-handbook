"""F6, Chapter 8, fig:smo-four-shapes. The count of four shapes against the bottles that are known."""

from _f6_08 import FULL, GREY, INK, PRISM_EDGES, SLIP, SOURCE, TODAY, canvas, card, figure, itertools, prism, ring, say


def count(turns, k, n=6):
    """How many patterns of k marks are there, if the moves in `turns` bring equal ones together?"""
    return len({min(tuple(sorted(t[m] for m in marks)) for t in turns) for marks in itertools.combinations(range(n), k)})


def moves(edges, double=()):
    """All ways to give new places to the six atoms that keep the edges and the double bonds."""
    e, d = {frozenset(x) for x in edges}, {frozenset(x) for x in double}
    return [p for p in itertools.permutations(range(6)) if {frozenset(p[i] for i in x) for x in e} == e and {frozenset(p[i] for i in x) for x in d} == d]


RING = [(k, (k + 1) % 6) for k in range(6)]
SHAPES = (("closed ring", moves(RING)), ("open chain", moves(RING[:5])), ("prism", moves(PRISM_EDGES)), ("ring with fixed double bonds", moves(RING, RING[::2])))
COUNTS = [[count(m, k) for k in (1, 2)] for _, m in SHAPES]
SHELF = [1, 3]
assert COUNTS == [[1, 3], [3, 9], [1, 3], [1, 4]]


@figure("f6-08-four-shapes-tested", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="A table. The closed ring gives 1 kind with one mark and 3 with two marks: it passes. The open chain gives 3 and 9: it fails. The prism gives 1 and 3: it passes. The ring with fixed double bonds gives 1 and 4: it fails. The last row is the shelf: 1 and 3.")
def table(c):
    canvas(c, FULL, 3.1)
    for x, words in ((7.3, "one mark"), (9.6, "two marks"), (12.1, "the test")):
        say(c, x, 7.5, words, color=GREY)
    for i, ((name, _), numbers) in enumerate(zip(SHAPES, COUNTS, strict=True)):
        y = 6.45 - 1.42 * i
        card(c, 0.05, y - 0.66, 13.4, y + 0.66, GREY, 0.98, 0.6)
        if i in (0, 3):
            ring(c, 0.95, y, 0.48, double="fixed" if i else "")
        elif i == 1:
            p = [(0.3 + 0.26 * k, y + (0.13 if k % 2 else -0.13)) for k in range(6)]
            c.path(p, color=INK, width=1.4)
            for q in p:
                c.circle(q, 0.045, n=16, color=INK, fill="white", width=0.8)
        else:
            prism(c, 0.95, y, 0.42, turn=14, tilt=20, width=1.2)
        say(c, 1.95, y, name, pos="right")
        for x, n, want in zip((7.3, 9.6), numbers, SHELF, strict=True):
            say(c, x, y, rf"\textbf{{{n}}}" if n != want else str(n), color=INK if n == want else SLIP, size="")
        ok = numbers == SHELF
        say(c, 12.1, y, "passes" if ok else "fails", color=TODAY if ok else SLIP)
    y = 6.45 - 1.42 * 4
    card(c, 0.05, y - 0.55, 13.4, y + 0.55, SOURCE, 0.93, 1.0)
    say(c, 1.95, y, r"\textbf{the shelf}", pos="right", color=SOURCE)
    for x, n in zip((7.3, 9.6), SHELF, strict=True):
        say(c, x, y, rf"\textbf{{{n}}}", color=SOURCE, size="")
