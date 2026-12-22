"""F4, Chapter 5, fig:ske-end. The end of a line is a carbon with three hydrogens, and not a hydrogen."""

from _f4_skel import MARK, MINUS, cross, hook, page, skeleton

from chb.figlib import WIDE, figure, molecules

BUTANE = molecules.structure("structures/butane.yaml")
B = 1.0


@figure("f4-05-end-or-hydrogen", size=(WIDE, 1.65), aspect="auto", kind="drawing",
        alt="One skeleton of three lines, read in two ways. Right: CH3, CH2, CH2, CH3, which is butane, C4H10. Wrong: H, CH2, CH2, H, "
            "as if the two ends were hydrogens, which gives C2H6 and is a different substance.")
def end_or_hydrogen(c):
    page(c, WIDE, 1.65)
    skeleton(c, BUTANE, (1.45, 2.4))
    c.text((1.45, 0.35), r"\strut the drawing")
    skeleton(c, BUTANE, (5.2, 2.4), bond=B, letters="all")
    hook(c, 3.75, 3.65)
    c.label((5.2, 0.85), r"\mathrm{C_4H_{10}}", color=MARK, pos="center")
    c.text((5.2, 0.35), r"\strut an end is a carbon", color=MARK)
    d = skeleton(c, BUTANE, (9.0, 2.4), bond=B)
    for n, tex, h in ((1, r"\mathrm{H}", 0.2), (2, r"\mathrm{CH_2}", 0.34), (3, r"\mathrm{CH_2}", 0.34), (4, r"\mathrm{H}", 0.2)):
        x, y = d.atom(n)
        c.rounded_rect(x - h, y - 0.19, x + h, y + 0.19, 0.04, fill="white", color="white")
        c.label((x, y), tex, pos="center", size="footnotesize", tick=True, color=MINUS)
    cross(c, 7.65, 3.65)
    c.label((9.0, 0.85), r"\mathrm{C_2H_6}", color=MINUS, pos="center")
    c.text((9.0, 0.35), r"\strut an end is no hydrogen", color=MINUS)
