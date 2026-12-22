"""F1, Chapter 2, fig:lgs-reference. Divide by the reference, ask for the power of ten, turn the sign."""

from _f1_02 import BLUE, GREEN, RED

from chb.figlib import FULL, figure, tint


@figure("f1-02-reference", size=(FULL, 1.85), kind="drawing",
        alt="Three boxes in a row. In the first, 0.001 mol per litre stands over 1 mol per litre, and both units are struck out. An arrow "
            "divide leads to the second box, the bare number 0.001. An arrow ten to which power leads to minus 3, and with the "
            "sign turned the pH is 3.")
def reference(c):
    def box(x, w, colour):
        c.rounded_rect(x, 0, x + w, 4.4, 0.25, fill=tint(colour, 0.88), color=colour, width=1.0)

    box(0, 5.4, BLUE)
    c.label((1.0, 3.2), "0.001", pos="right", gap=0)
    c.label((1.0, 1.2), "1", pos="right", gap=0)
    c.segment((0.7, 2.2), (4.7, 2.2), width=0.9)
    for y in (3.2, 1.2):
        c.label((2.75, y), r"\mathrm{mol/L}", pos="right", gap=0, color="muted")
        c.segment((2.7, y - 0.4), (4.5, y + 0.4), color=RED, width=1.1)
    box(9.0, 3.0, GREEN)
    c.label((10.5, 2.2), "0.001", pos="center")
    box(16.6, 4.0, RED)
    c.label((18.6, 3.1), "10^{-3}", pos="center")
    c.label((18.6, 1.3), r"\mathrm{pH} = 3", pos="center", color=RED)
    c.arrow((5.6, 2.2), (8.8, 2.2), width=1.1)
    c.text((7.2, 2.2), "divide", pos="above", gap=4)
    c.arrow((12.2, 2.2), (16.4, 2.2), width=1.1)
    c.text((14.3, 2.2), "ten to which", pos="above", gap=4)
    c.text((14.3, 2.2), "power?", pos="below", gap=4)
    c.text((2.7, 5.1), "a quantity over a reference", pos="center")
    c.text((10.5, 5.1), "a pure number", pos="center")
    c.text((18.6, 5.1), "turn the sign", pos="center")
