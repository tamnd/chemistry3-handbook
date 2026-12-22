"""F4, Chapter 10, fig:rin-turn. 1,3-Dimethylbenzene in four positions: the numbers go with the groups."""

from chb.figlib import FULL, figure, molecules

from _f4_ring import locants, molecule, page, turned

META = molecules.structure("structures/1-3-xylene.yaml")
RING = (2, 8, 6, 5, 4, 3)                       # the way round that begins at one methyl group and meets the other at 3
assert all(b - 1 in META._near(a - 1) for a, b in zip(RING, RING[1:] + RING[:1], strict=True))
assert [k for k, n in enumerate(RING, 1) if any(m + 1 not in RING for m in META._near(n - 1))] == [1, 3]


@figure("f4-10-turn-the-ring", size=(FULL, 1.75), aspect="auto", kind="structure",
        alt="1,3-dimethylbenzene in four positions, turned by 0, 60, 120 and 180 degrees. The numbers 1 to 6 inside the ring turn with "
            "it. The methyl groups are at 1 and 3 in each drawing.")
def turn_the_ring(c):
    page(c, FULL, 1.75)
    for k in range(4):
        p = (1.75 + 3.32 * k, 2.55)
        d = molecule(c, turned(META, 60 - 60 * k), p, bond=0.78, around=RING)
        locants(c, d, {n: str(i) for i, n in enumerate(RING, 1)}, colour="muted", lit={RING[0]: "#B45309", RING[2]: "#B45309"}, inside=0.33)
        c.label((p[0], 0.35), rf"{60 * k}^\circ" if k else r"\text{start}", pos="center", color="mutedtext")
