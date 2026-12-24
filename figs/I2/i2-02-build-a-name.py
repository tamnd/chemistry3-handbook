"""I2, Chapter 2, fig:lig-build. Six places and seven choices: how the name grows. A still picture of the moving figure build-a-name."""

from _i2_02 import f, number, page, panel
from _i2_complex import octahedron

from chb.figlib import FULL, figure

STEPS = (("1", "the metal", "... chromium(III)", "3+"), ("2 to 5", "four times water", "tetraaqua ... chromium(III)", "3+"),
         ("6 and 7", "twice chloride", "tetraaquadichloridochromium(III)", "1+"))


@figure("i2-02-build-a-name", size=(FULL, 2.75), aspect="auto", kind="structure",
        alt="A chromium ion with six places, numbered from 2 to 7, while the metal is number 1. Four places have water and two have chloride. A list shows how the name "
            "grows: first chromium(III), then tetraaqua and chromium(III), then tetraaquadichloridochromium(III), with the charge 1 plus.")
def build_a_name(c):
    page(c, FULL, 2.75)
    panel(c, 0.1, 1.35, 5.2, 6.8)
    o, s = (2.65, 4.05), 1.62
    at = octahedron(c, *o, "Cr", ("Cl", "H2O", "H2O", "H2O", "H2O", "Cl"), s=s, r=0.42, m=0.38)
    for p, k in ((at[1], 2), (at[2], 3), (at[3], 4), (at[4], 5), (at[5], 6), (at[0], 7)):
        number(c, (p[0] + 0.5, p[1] + 0.32), k)
    number(c, (o[0] + 0.32, o[1] + 0.52), 1)
    for k, (which, what, name, charge) in enumerate(STEPS):
        y = 6.2 - 1.6 * k
        c.text((5.6, y), rf"\strut choice {which}: {what}" if k == 0 else rf"\strut choices {which}: {what}", pos="right", gap=0, color="mutedtext",
               size="footnotesize")
        c.text((5.6, y - 0.6), r"\strut " + name.replace("...", r"\,\_\,\_\,"), pos="right", gap=0)
        c.text((13.2, y - 0.6), r"\strut " + charge, pos="left", gap=0)
    c.rounded_rect(0.1, 0.15, 13.35, 1.2, 0.12, color="light", width=1.0, fill="#EEF2FF")
    c.text((6.73, 0.67), r"\strut " + f("[CrCl2(H2O)4]", "+") + r"\quad six neighbours, charge 1+\quad \textit{cis} or \textit{trans} is open", gap=0)
