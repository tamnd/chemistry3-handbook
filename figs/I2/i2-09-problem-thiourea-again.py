"""I2, Chapter 9, fig:hsb-thiourea. Thiourea with its possible donor atoms marked."""

from _i2_09 import STRUT, SULFUR, page

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/thiourea.yaml")
assert MOL.formula == "CH4N2S"


@figure("i2-09-problem-thiourea-again", size=(FULL, 1.45), aspect="auto", kind="structure",
        alt="The molecule thiourea: a carbon atom with a double bond to sulfur and two NH2 groups. Rings mark the sulfur atom and the two nitrogen atoms.")
def thiourea(c):
    page(c, FULL, 1.45)
    d = molecules.skeletal(c, MOL, at=(7.7, 2.45), bond=1.05)
    for k, word, hue in ((3, "sulfur", SULFUR), (0, "nitrogen", "#1D4ED8"), (2, "nitrogen", "#1D4ED8")):
        p = d.at[k]
        c.circle(p, 0.5, color=hue, width=1.3, dash="dashed")
        side = "left" if p[0] < 6.75 else "right"
        c.text((p[0] + (0.75 if side == "right" else -0.75), p[1]), STRUT + word, pos=side, gap=0, color=hue)
