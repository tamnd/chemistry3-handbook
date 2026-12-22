"""P1, Chapter 11, fig:sha-nf3-against-nh3. The lone pair helps the three arrows of ammonia, and works against those of NF3."""

from _p1_11c import MU

from chb.figlib import WIDE, domains, figure, molecules

VIEWS = {"NH3": (100, 14), "NF3": (30, 14)}
NH3 = molecules.structure("structures/ammonia.yaml")
NF3 = molecules.structure("structures/nitrogen-trifluoride.yaml")


@figure("p1-11-nf3-against-nh3", size=(WIDE, 2.35), panels=2, share=False, kind="molecule-3d",
        alt="Ammonia and nitrogen trifluoride, each a low pyramid with a lone pair on top. In ammonia the arrows of the bonds "
            "point down from the nitrogen to the hydrogens, the same way as the arrow of the lone pair. In nitrogen "
            "trifluoride they point up from the fluorines to the nitrogen, against the arrow of the lone pair.")
def nf3_against_nh3(a, b):
    for c, mol, bonds, name in ((a, NH3, {(1, 2): 1.0, (1, 3): 1.0, (1, 4): 1.0}, "NH3"),
                                (b, NF3, {(2, 1): 1.0, (3, 1): 1.0, (4, 1): 1.0}, "NF3")):
        turn, tilt = VIEWS[name]
        domains.molecule(c, mol, turn, tilt, scale=0.9, arrows=bonds, debye=0.75, gap=0.5)
        c.arrow((0.75, 1.5), (0.75, 0.75), color="accent", width=1.6)
        c.text((0.83, 1.15), "lone pair", pos="right", color="accent", gap=2)
        c.text((0, -1.55), f"measured {MU[name]:g} D", pos="center")
    a.caption = "ammonia"
    b.caption = "nitrogen trifluoride"
