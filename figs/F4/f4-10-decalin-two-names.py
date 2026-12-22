"""F4, Chapter 10, fig:rin-decalin. Naphthalene and decalin, and the bridge without an atom."""

from chb.figlib import FULL, figure, molecules

from _f4_ring import COUNT, MARK, PLUS, molecule, page, straight
from _f4_skel import dots

NAPHTHALENE, DECALIN = (molecules.structure(f"structures/{n}.yaml") for n in ("naphthalene", "decalin"))
HEADS = (4, 9)
assert NAPHTHALENE.formula == "C10H8" and DECALIN.formula == "C10H18" and not any(b.order > 1 for b in DECALIN.bonds)
SIDES = [[n for n in r if n + 1 not in HEADS] for r in DECALIN.rings()]
assert [len(s) for s in SIDES] == [4, 4] and 2 + 4 + 4 + 0 == len(DECALIN.atoms)


@figure("f4-10-decalin-two-names", size=(FULL, 2.0), aspect="auto", kind="structure",
        alt="Naphthalene, C10H8, with alternate double lines. Decalin, C10H18, with single lines only. In decalin the two shared atoms have a dot. "
            "The bridge on the left has 4 atoms, the one on the right has 4, and the bond between the dots is a bridge with 0.")
def decalin(c):
    page(c, FULL, 2.0)
    d = molecule(c, straight(NAPHTHALENE, 9, 4, 90), (3.0, 3.05), bond=1.0, around=range(1, 11))
    c.text((3.0, 1.05), r"\strut \textbf{naphthalene}", color=MARK)
    c.label((3.0, 0.45), r"\mathrm{C_{10}H_8}", pos="center", color="mutedtext")
    c.arrow((5.25, 3.05), (6.75, 3.05), color="muted", width=1.2)
    c.label((6.0, 3.4), r"+10\,\mathrm{H}", pos="center", color=COUNT)
    d = molecule(c, straight(DECALIN, 9, 4, 90), (9.7, 3.05), bond=1.0, around=range(1, 11))
    for ring, ink in zip(DECALIN.rings(), (COUNT, PLUS), strict=True):
        for i, j in zip(ring, ring[1:] + ring[:1], strict=True):
            if {i + 1, j + 1} != set(HEADS):
                c.segment(d.at[i], d.at[j], color=ink, width=2.2)
        mid = sum(d.at[i] for i in ring) / 6
        c.label(tuple(mid), r"\mathbf{4}", pos="center", color=ink)
    c.segment(d.atom(4), d.atom(9), color=MARK, width=2.2)
    c.label((9.55, 3.05), r"\mathbf{0}", pos="center", color=MARK, size="small")
    dots(c, d, HEADS, "#1E293B", r=0.12)
    c.text((9.7, 1.05), r"\strut \textbf{decalin, bicyclo[4.4.0]decane}", color=MARK)
    c.label((9.7, 0.45), r"\mathrm{C_{10}H_{18}}", pos="center", color="mutedtext")
