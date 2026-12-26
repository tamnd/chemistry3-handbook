"""O2, Chapter 14, fig:ser-judge-three. Three drawings of a small peptide, and one of them is right."""

from _o2_14 import general, page, panel, tag

from chb.figlib import FULL, figure

H = 1.5
R3 = 0.866
XY = {1: (0, 0), 2: (R3, -0.5), 5: (R3, -1.5), 3: (2 * R3, 0), 4: (2 * R3, 1), 6: (3 * R3, -0.5), 7: (4 * R3, 0), 8: (5 * R3, -0.5), 9: (5 * R3, -1.5), 10: (6 * R3, 0), 11: (7 * R3, 0.5)}


@figure("o2-14-problem-judge-three-peptides", size=(FULL, H), aspect="auto", kind="structure",
        alt="Three skeletal formulas of two linked units, with a free nitrogen group at one end and a free acid group at the other. A: N H 3 plus, a carbon atom with a methyl group, C=O, an "
            "N H 2 plus in the link, CH2, COO minus. B: the same with one N-H in the link and no charge there. C: drawn from right to left, COO minus on the left at a carbon atom with a methyl "
            "group, one N-H in the link, C=O, CH2, and N H 3 plus on the right.")
def three(c):
    page(c, FULL, H)
    b, w = 0.6, 4.4
    a = {k: v for k, v in XY.items() if k not in (9, 11)} | {9: (5 * R3, -1.5)}
    a = {1: (0, 0), 2: (R3, -0.5), 5: (R3, -1.5), 3: (2 * R3, 0), 4: (2 * R3, 1), 6: (3 * R3, -0.5), 7: (4 * R3, 0), 8: (5 * R3, -0.5), 9: (5 * R3, -1.5), 10: (6 * R3, 0)}
    m = {k: (-v[0], v[1]) for k, v in a.items()}
    m |= {5: (-5 * R3 + R3, 1.0)}
    says = (("A", "[NH3+:1][CH:2]([CH3:5])[C:3](=[O:4])[NH2+:6][CH2:7][C:8](=[O:9])[O-:10]", a, {1: "left", 6: "down", 10: "right"}),
            ("B", "[NH3+:1][CH:2]([CH3:5])[C:3](=[O:4])[NH:6][CH2:7][C:8](=[O:9])[O-:10]", a, {1: "left", 10: "right"}),
            ("C", "[NH3+:1][CH2:2][C:3](=[O:4])[NH:6][CH:7]([CH3:5])[C:8](=[O:9])[O-:10]", m, {1: "down", 10: "left"}))
    for k, (name, smiles, xy, h) in enumerate(says):
        x0 = 0.08 + (w + 0.05) * k
        panel(c, x0, 0.08, x0 + w, 3.72, "muted", 0.985)
        tag(c, x0 + 0.4, 3.32, name)
        general(c, smiles, xy, x0 + 0.25, 1.75, bond=b, h=h)
