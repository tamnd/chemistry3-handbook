"""P1, Chapter 4, fig:nuc-isotope-row. Five nuclei with counted protons and neutrons."""

from _p1_04 import METAL, POS, nucleus

from chb.figlib import FULL, figure, tint

ROW = (("H", 1, 1), ("H", 1, 2), ("H", 1, 3), ("Cl", 17, 35), ("Cl", 17, 37))
XS = (0.6, 1.9, 3.2, 5.6, 8.3)


@figure("p1-04-isotope-row", size=(FULL, 2.2), kind="particles",
        alt="Five nuclei as heaps of balls. Hydrogen 1 is one proton, hydrogen 2 is one proton and one neutron, hydrogen 3 "
            "is one proton and two neutrons. Chlorine 35 has 17 protons and 18 neutrons, chlorine 37 has 17 protons and "
            "20 neutrons.")
def isotope_row(c):
    for x, (name, p, a) in zip(XS, ROW, strict=True):
        nucleus(c, (x, 0), p, a - p, 0.17, seed=a)
        c.label((x, 1.72), rf"{{}}^{{{a}}}\mathrm{{{name}}}", pos="center")
        c.text((x, -1.55), f"{p} p, {a - p} n", pos="center")
    c.view(-0.1, 10.1, -2.5, 2.1)
    for x, col, name in ((3.0, POS, "proton"), (5.2, tint(METAL, 0.7), "neutron")):
        c.circle((x, -2.2), 0.17, color="ink", width=0.4, fill=col)
        c.text((x + 0.17, -2.2), name, pos="right", gap=3)
