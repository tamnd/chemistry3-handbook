"""I2, Chapter 8, fig:mlo-density. How much of an orbital belongs to iron d clouds: two computations of the same ion."""

from _i2_08 import AIMS, OUTSIDE, page, tint
from chb.figlib import FULL, figure

SHARE = (("lower $\\mathrm{e_g}$", 33, 33), (r"$\mathrm{t_{2g}}$", 98.5, 77), (r"upper $\mathrm{e_g^*}$", 35, 57), (r"empty $\pi^*$ with $\mathrm{t_{2g}}$", 55.5, 16))


@figure("i2-08-density-on-the-ligand", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Bars for four orbitals of the hexacyanidoferrate(II) ion: the share of iron d in percent from two computations. Lower e g: 33 and 33. t two g: 98.5 and 77. Upper e g: 35 and 57. "
            "The empty pi star level: about 55 and 16. The rest up to 100 is on the ligands.")
def density_on_the_ligand(c):
    page(c, FULL, 2.6)
    x0, wide = 4.3, 7.6
    for k in range(5):
        x = x0 + wide * k / 4
        c.segment((x, 1.0), (x, 5.95), color="light", width=0.8)
        c.text((x, 0.68), r"\strut " + f"{25 * k}", gap=0, color="muted")
    c.text((x0 + wide / 2, 0.22), r"\strut share of iron d in the orbital, percent", gap=0, color="muted")
    for k, (name, a, b) in enumerate(SHARE):
        y = 5.35 - 1.2 * k
        c.text((x0 - 0.2, y), r"\strut " + name, pos="left", gap=0)
        for dy, v, hue in ((0.24, a, AIMS), (-0.24, b, OUTSIDE)):
            c.polygon([(x0, y + dy - 0.2), (x0 + wide * v / 100, y + dy - 0.2), (x0 + wide * v / 100, y + dy + 0.2), (x0, y + dy + 0.2)], fill=tint(hue, 0.55), color=hue, width=0.9)
            c.text((x0 + wide * v / 100 + 0.12, y + dy), "55 to 56" if v == 55.5 else f"{v:g}", pos="right", gap=0, color=hue)
    c.text((x0, 6.3), r"\strut above: first computation", pos="right", gap=0, color=AIMS)
    c.text((x0 + 5.1, 6.3), r"\strut below: second one", pos="right", gap=0, color=OUTSIDE)
