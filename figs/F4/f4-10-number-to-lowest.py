"""F4, Chapter 10, fig:rin-number. A ring with three groups, numbered in four ways."""

from chb.figlib import FULL, figure, molecules

from _f4_ring import COUNT, MARK, cross, hook, locants, molecule, page, straight

MOL = molecules.structure("structures/2-bromo-1-chloro-4-methylbenzene.yaml")
RING = (5, 7, 9, 2, 3, 4)                       # from the carbon with chlorine over the one with bromine
SIGNS = {n: MOL.atoms[m].symbol for n in RING for m in MOL._near(n - 1) if m + 1 not in RING}
assert SIGNS == {5: "Cl", 7: "Br", 2: "C"}
WAYS = [[RING[(s + t * k) % 6] for k in range(6)] for s in range(6) for t in (1, -1)]
SETS = {tuple(w): tuple(k for k, n in enumerate(w, 1) if n in SIGNS) for w in WAYS}
BEST = min(SETS.values())
assert BEST == (1, 2, 4) and [w for w, s in SETS.items() if s == BEST] == [RING]
SHOWN = [RING, (7, 5, 4, 3, 2, 9), (2, 9, 7, 5, 4, 3), (2, 3, 4, 5, 7, 9)]


@figure("f4-10-number-to-lowest", size=(FULL, 2.1), aspect="auto", kind="structure",
        alt="One ring with chlorine, bromine and a methyl group, four times, each time with other numbers in the ring. The groups get the "
            "numbers 1, 2, 4, then 1, 2, 5, then 1, 3, 4, then 1, 4, 5. The first set has a tick and the others have a cross.")
def number_to_lowest(c):
    page(c, FULL, 2.1)
    sets = [SETS[w] for w in SHOWN]
    assert sets == [(1, 2, 4), (1, 2, 5), (1, 3, 4), (1, 4, 5)]
    mol = straight(MOL, 6, 2, -90)
    if mol.xy[7][0] < 0 and mol.xy[7][0] < mol.xy[5][0]:
        mol = straight(MOL, 6, 2, -90, flip=True)
    for k, (way, numbers) in enumerate(zip(SHOWN, sets, strict=True)):
        x = 1.6 + 3.35 * k
        d = molecule(c, mol, (x, 3.15), bond=0.75, around=RING)
        locants(c, d, {n: str(i) for i, n in enumerate(way, 1)}, colour="muted", inside=0.32, lit=dict.fromkeys(SIGNS, COUNT))
        good = numbers == BEST
        c.label((x - 0.2, 0.6), r"\mathbf{" + ",".join(map(str, numbers)) + "}", pos="center", color=MARK if good else "mutedtext")
        (hook if good else cross)(c, x + 0.62, 0.6, 0.15)


