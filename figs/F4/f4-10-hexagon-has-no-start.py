"""F4, Chapter 10, fig:rin-no-start. Chlorobenzene in the six directions of the page: one molecule."""

from chb.figlib import FULL, figure, molecules

from _f4_ring import COUNT, molecule, page, turned

MOL = molecules.structure("structures/chlorobenzene.yaml")
RING = (2, 3, 4, 5, 6, 7)
START = 120                                     # brings the chlorine atom from the lower right to the top


@figure("f4-10-hexagon-has-no-start", size=(FULL, 1.35), aspect="auto", kind="structure",
        alt="Six drawings of chlorobenzene in a row. From one to the next the ring is turned by 60 degrees with the clock, so "
            "the chlorine atom goes round. A dot stands at the top corner of each hexagon and does not move.")
def hexagon_has_no_start(c):
    page(c, FULL, 1.35)
    seen = set()
    for k in range(6):
        p = (1.18 + 2.22 * k, 2.0)
        d = molecule(c, turned(MOL, START - 60 * k), p, bond=0.6, around=RING)
        top = max(RING, key=lambda n: d.atom(n)[1])
        seen.add(top)
        c.circle(d.atom(top), 0.12, n=30, fill=COUNT, color="white", width=0.8)
        c.label((p[0], 0.35), rf"{60 * k}^\circ" if k else r"\text{start}", pos="center", color="mutedtext")
    assert seen == set(RING)                    # each carbon is once on top
