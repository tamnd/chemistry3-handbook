"""F4, Chapter 10, fig:rin-menthol. Menthol, numbered the right way and the wrong way round."""

from chb.figlib import FULL, figure, molecules

from _f4_ring import COUNT, MARK, cross, hook, locants, molecule, page, turned

MOL = molecules.structure("structures/menthol.yaml")
WAY = (9, 5, 4, 3, 2, 11)                       # from the carbon with OH over the one with the propan-2-yl group
OTHER = (WAY[0], *reversed(WAY[1:]))
assert all(b - 1 in MOL._near(a - 1) for a, b in zip(WAY, WAY[1:] + WAY[:1], strict=True)) and MOL.atoms[9].symbol == "O"


def places(way):
    return [k for k, n in enumerate(way, 1) if any(m + 1 not in way and MOL.atoms[m].symbol == "C" for m in MOL._near(n - 1))]


assert places(WAY) == [2, 5] and places(OTHER) == [3, 6]


@figure("f4-10-cyclohexane-names", size=(FULL, 1.95), aspect="auto", kind="structure",
        alt="Menthol twice: a ring of six single bonds with an OH group, a propan-2-yl group next to it and a methyl group. On the left the OH "
            "is at 1 and the branches are at 2 and 5, with a tick. On the right the count goes the other way, and the branches are at 3 "
            "and 6, with a cross.")
def cyclohexane_names(c):
    page(c, FULL, 1.95)
    for x, way, good in ((3.4, WAY, True), (10.0, OTHER, False)):
        d = molecule(c, turned(MOL, 0), (x, 2.75), bond=0.8, around=WAY)
        here = places(way)
        locants(c, d, {n: str(k) for k, n in enumerate(way, 1)}, colour="muted", inside=0.33,
                lit={way[0]: "#BE123C", **{way[k - 1]: COUNT for k in here}})
        c.text((x - 0.2, 0.45), rf"\strut OH at 1, branches at {here[0]} and {here[1]}", color=MARK if good else "mutedtext")
        (hook if good else cross)(c, x + 2.55, 0.45, 0.15)
