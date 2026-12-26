"""O3, Chapter 4, fig:sup-cations. The tert-butyl cation between water molecules, and between anions that do nothing. The big anions are a drawing."""

from _o3_04 import GREY, IN, around, bent, charge, cluster, molecules, page, places, tint, water_to_plus, words

from chb.figlib import FULL, figure

H = 2.95


@figure("o3-04-cations-that-stay", size=(FULL, H), kind="molecule-3d",
        alt="Twice the same cation: a flat carbon atom with three methyl groups and a plus. On the left three water molecules turn their oxygen atoms with their pairs to it, and one "
            "pair moves in. On the right large grey ions stand around it at a distance.")
def two(c):
    page(c, FULL, H)
    mol = molecules.structure("structures/tert-butyl-cation.yaml")
    xyz = places(mol)
    middle = min(range(4), key=lambda i: sum(((xyz[i] - xyz[j]) ** 2).sum() for j in range(4)))
    xyz = xyz - xyz[middle]
    s = 0.62
    for x in (3.3, 10.1):
        waters = [water_to_plus((0, 0, 0), u, 3.55, 25 + 60 * k) for k, u in enumerate(around(3, 30))] if x < 6 else []
        cluster(c, [(mol, xyz), *waters], (x, 4.1), s)
        charge(c, x + 0.34, 4.42, plus=True)
        if x > 6:
            for u in around(5, 90 + 36):
                p = (x + 2.62 * u[0], 4.25 + 2.35 * u[1])
                c.circle(p, 0.58, fill=tint(GREY, 0.75), color=GREY, width=0.8)
                charge(c, *p, r=0.17)
    bent(c, (4.95, 5.15), (3.62, 4.02), rise=0.35, colour=IN, width=1.2)
    c.segment((6.75, 0.9), (6.75, 7.2), color=GREY, width=0.7, dash="dashed")
    words(c, 3.3, 0.8, "in water: a pair moves in,")
    words(c, 3.3, 0.3, "after a millionth of a second at most")
    words(c, 10.1, 0.8, "between large idle anions:")
    words(c, 10.1, 0.3, "nobody has a pair to give")
