"""P1, Chapter 11, fig:sha-double-bond-pushes. Three groups that are not alike: a double bond, a lone pair, one electron."""

from chb.figlib import FULL, domains, figure, molecules

H2CO = molecules.structure("structures/formaldehyde.yaml")
SO2 = molecules.structure("structures/sulfur-dioxide.yaml")
NO2 = molecules.structure("structures/nitrogen-dioxide.yaml")
assert [round(x, 1) for x in (domains.angle(H2CO, 3, 1, 4), domains.angle(H2CO, 2, 1, 3), domains.angle(SO2, 1, 2, 3),
                              domains.angle(NO2, 2, 1, 3))] == [116.1, 121.9, 119.5, 134.1]


@figure("p1-11-double-bond-pushes", size=(FULL, 1.9), panels=3, share=False, kind="molecule-3d",
        alt="Three flat models. Methanal: the angle between the two H is 116.1 degrees and that between H and O 121.9 "
            "degrees. Sulfur dioxide has a lone pair and an angle of 119.5 degrees. Nitrogen dioxide has one single "
            "electron and an angle of 134.1 degrees.")
def double_bond_pushes(a, b, c):
    domains.molecule(a, H2CO, scale=0.95, lobes=(), angles=[(3, 1, 4), (2, 1, 4)])
    a.caption = "a double bond"
    domains.molecule(b, SO2, scale=0.95, angles=[(1, 2, 3)])
    b.caption = "a lone pair"
    domains.molecule(c, NO2, scale=0.95, angles=[(2, 1, 3)])
    c.caption = "one electron"
