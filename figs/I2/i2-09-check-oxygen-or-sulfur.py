"""I2, Chapter 9, fig:hsb-check-cysteine. Cysteine with its three groups that have donor atoms."""

from _i2_09 import OXYGEN, STRUT, SULFUR, page

from chb.figlib import FULL, figure, molecules

MOL = molecules.structure("structures/cysteine-l.yaml")
assert MOL.formula == "C3H7NO2S"


@figure("i2-09-check-oxygen-or-sulfur", size=(FULL, 1.65), aspect="auto", kind="drawing",
        alt="The molecule cysteine. A ring marks the sulfur atom with its hydrogen, another the nitrogen atom, a third the acid group with two oxygen atoms.")
def cysteine(c):
    page(c, FULL, 1.65)
    d = molecules.skeletal(c, MOL, at=(6.2, 0.8), bond=1.05)
    s, n, o, oh = d.at[3], d.at[0], d.at[5], d.at[6]
    c.circle(s, 0.5, color=SULFUR, width=1.3, dash="dashed")
    c.circle(n, 0.5, color="#1D4ED8", width=1.3, dash="dashed")
    middle = ((o[0] + oh[0]) / 2, (o[1] + oh[1]) / 2)
    c.path([(middle[0] - 1.25, middle[1] - 1.1), (middle[0] + 0.5, middle[1] - 1.1), (middle[0] + 1.0, middle[1] + 1.15), (middle[0] - 1.25, middle[1] + 1.15)],
           closed=True, color=OXYGEN, width=1.3, dash="dashed")
    c.text((s[0] + 0.75, s[1]), STRUT + "sulfur", pos="right", gap=0, color=SULFUR)
    c.text((n[0] + 0.75, n[1]), STRUT + "nitrogen", pos="right", gap=0, color="#1D4ED8")
    c.text((middle[0] - 1.45, middle[1]), STRUT + "two oxygen atoms", pos="left", gap=0, color=OXYGEN)
