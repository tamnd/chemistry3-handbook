"""I2, Chapter 10, fig:stb-passport, for @exr:stb-passport. The ion with six ammonia at nickel(II), ideal shape, and a passport with gaps."""
from _i2 import METAL, STRUT, page
from _i2_complex import brackets, octahedron

from chb.figlib import FULL, figure

H = 2.35
ROWS = (("formula", r"$\mathrm{[Ni(NH_3)_6]^{2+}}$"), ("neighbours and shape", "6, octahedron"), ("oxidation number", ""), ("d electrons", ""),
        ("unpaired electrons", ""), ("all six together", ""), ("one ligand stays", ""))


@figure("i2-10-problem-passport", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left: a nickel ion with six ammonia molecules at the corners of an octahedron, in brackets with the charge 2+. Right: a list. Formula "
            "and shape are filled in. Oxidation number, d electrons, unpaired electrons, all six together and one ligand stays are empty.")
def passport(c):
    page(c, FULL, H)
    octahedron(c, 2.65, 3.0, "Ni", ["NH3"] * 6, s=1.55, r=0.42)
    brackets(c, 2.65, 3.0, r"2+", w=2.05, h=2.2)
    x, w, h, y = 5.9, 7.35, 0.72, 5.52
    c.rounded_rect(x, y - h * len(ROWS), x + w, y, 0.1, color=METAL, width=1.1, fill="white")
    for k, (name, words) in enumerate(ROWS):
        at = y - (k + 0.5) * h
        if k:
            c.segment((x, at + h / 2), (x + w, at + h / 2), color="light", width=0.7)
        c.text((x + 0.18, at), STRUT + name, pos="right", gap=0, color="mutedtext")
        if words:
            c.text((x + 4.1, at), STRUT + words, pos="right", gap=0)
        else:
            c.segment((x + 4.1, at - 0.16), (x + 7.1, at - 0.16), color="mutedtext", width=0.8)
