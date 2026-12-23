"""O2, Chapter 5, fig:acy-nylon. A piece of nylon 6,6 with one link marked and its two units of six carbon atoms."""

from _o2_05 import dots, general, page, words, zig

from chb.figlib import BACK, FULL, figure

H = 1.95
CHAIN = ["C", "CO", "C", "C", "C", "C", "CO", "N", "C", "C", "C", "C", "C", "C", "N", "C"]


@figure("o2-05-one-link-of-nylon", size=(FULL, H), aspect="auto", kind="structure",
        alt="A zigzag chain. From the left: a C=O, four CH2 groups and a second C=O make the first unit, with six carbon atoms. Then comes a nitrogen atom with a hydrogen "
            "atom, six CH2 groups and another nitrogen atom: the second unit, also with six carbon atoms. The bond between the second C=O and the first nitrogen atom is "
            "marked as the link. Dots on both sides say that the chain goes on.")
def nylon(c):
    page(c, FULL, H)
    smiles, xy, groups = zig(CHAIN)
    ends = (groups[0][0], groups[-1][0])
    b = 0.93
    x0 = 0.5
    _, at = general(c, smiles, xy, x0 + 0.1, 2.75, {e: "" for e in ends}, bond=b, anchor=ends[0])
    dots(c, at(ends[0]), -1)
    dots(c, at(ends[1]), 1)
    a, n = at(groups[6][0]), at(groups[7][0])
    c.circle(((a[0] + n[0]) / 2, (a[1] + n[1]) / 2 + 0.25), 1.12, n=60, fill="#FDE9D3", color="#B45309", width=1.0, dash="dashed", layer=BACK)
    words(c, (a[0] + n[0]) / 2, 4.6, "one link", "#B45309")
    for lo, hi, t in ((groups[1][0], groups[6][0], "six carbon atoms, from the acid"), (groups[7][0], groups[14][0], "six carbon atoms, from the amine")):
        c.brace((at(hi)[0] + 0.15, 1.25), (at(lo)[0] - 0.15, 1.25), color="ink")
        words(c, (at(lo)[0] + at(hi)[0]) / 2, 0.62, t)
