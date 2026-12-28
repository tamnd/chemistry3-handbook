"""M2, Preface, fig:m2-one-cell-five-numbers. One edge from X-rays, and five numbers that follow from it."""

import math

from _m2_00 import FULL, ONE, RIGHT, THREE, TWO, WRONG, Scene, box, cells, figure, page, salt_sites, words

ROW = cells("cells")["9003308"]
A = float(ROW["a_pm"])
R0 = A / 2
RHO = 4 * (22.98977 + 35.453) / (6.02214e23 * (A * 1e-10) ** 3)
LINE = 2 * math.degrees(math.asin(154.06 / 2 / (A / 2)))
PULL = -1.74756 * 138935 / R0
IONS = 8 * (0.3e9 / A) ** 3
assert (round(R0, 1), round(RHO, 3), round(LINE, 2), round(PULL)) == (282.0, 2.164, 31.70, -861) and 1.19e18 < IONS < 1.21e18
W, H = 2.54 * FULL, 3.1
SAYS = ((2.1, 6.3, ("a ruler for atoms", rf"\textbf{{{R0:.1f} pm}}", "from ion to ion"), ONE), (2.1, 2.3, ("a scale", rf"\textbf{{{RHO:.3f} g/cm³}}", "the density"), TWO),
        (11.35, 6.3, ("a detector", rf"\textbf{{{LINE:.2f}°}}", "a line of the powder"), THREE), (11.35, 2.3, ("a sum of charges", rf"\textbf{{{PULL:.0f} kJ/mol}}".replace("-", "−"), "the pull"), WRONG))


@figure("m2-00-one-cell-five-numbers", size=(FULL, H), aspect="auto", kind="structure",
        alt=f"In the middle one cell of salt, a cube with small sodium ions and large chloride ions and the edge {A} picometres. Lines go to five boxes: a ruler for atoms, {R0:.1f} picometres from ion to ion; a scale, {RHO:.3f} grams per cubic centimetre; "
            f"a detector, a line at {LINE:.2f} degrees; a sum of charges, minus {-PULL:.0f} kilojoules per mole; and a count, 1.2 times ten to the eighteen ions in a grain of 0.3 millimetres.")
def draw(c):
    page(c, FULL, H)
    mid = (W / 2, 4.75)
    for x, y, _, ink in SAYS:
        c.segment((x + math.copysign(1.75, mid[0] - x), y), (mid[0] + math.copysign(2.0, x - mid[0]), mid[1] + 0.35 * (y - mid[1])), color=ink, width=1.2)
    c.segment((mid[0], 2.3), (mid[0], 1.55), color=RIGHT, width=1.2)
    s = Scene(c, at=mid, k=2.75)
    s.box()
    for p, name, q in salt_sites():
        s.ball(p, name, r=0.075 if name == "Na" else 0.12, charge=q, show="none")
    s.paint()
    words(c, mid[0], 7.35, f"the edge, {A} pm", "ink")
    for x, y, rows, ink in SAYS:
        box(c, x, y, 3.5, 1.6, rows, ink, line=0.46)
    box(c, mid[0], 0.85, 7.2, 1.2, ("a grain of 0.3 mm", r"\textbf{1.2 million million million ions}"), RIGHT, line=0.46)
