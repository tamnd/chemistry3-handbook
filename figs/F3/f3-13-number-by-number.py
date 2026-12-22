"""F3, Chapter 13, fig:con-number-by-number. From five numbers to the atoms in one mole."""

from _f3_13 import AMOUNT, ATOMS, EDGE, FIRST, FIXED, NA_BALL, OTHER, READ, tint

from chb.figlib import FULL, figure

CELL = (EDGE * 1e-10) ** 3
CELLS = FIRST["volume"][0] / CELL
assert f"{CELL:.4e} {CELLS:.4e} {ATOMS:.4e} {AMOUNT:.4f} {NA_BALL:.5e}" == "1.6019e-22 2.6910e+24 2.1528e+25 35.7477 6.02214e+23"


@figure("f3-13-number-by-number", size=(FULL, 2.35), kind="drawing",
        alt="Two roads that meet. Above: the volume 431.07 cubic centimetres, divided by the volume of one cell, gives 2.6910 times 10 to the "
            "24 cells, and times 8 it gives 2.1528 times 10 to the 25 atoms. Below: the mass 1000.11 grams, divided by the molar mass 27.977, "
            "gives 35.7477 moles. The atoms divided by the moles give 6.02214 times 10 to the 23.")
def number_by_number(c):
    def card(x, y, w, name, value, colour):
        c.rounded_rect(x, y - 0.55, x + w, y + 0.55, 0.12, fill=tint(colour, 0.88), color=colour, width=0.8)
        c.text((x + w / 2, y + 0.24), name, pos="center", size="footnotesize")
        c.label((x + w / 2, y - 0.23), value, pos="center")

    def step(x0, x1, y, words):
        c.arrow((x0, y), (x1, y), width=0.9)
        c.label(((x0 + x1) / 2, y + 0.3), words, pos="center", color=OTHER)

    card(0, 4.0, 2.75, "volume of the ball", r"431.07\ \mathrm{cm^3}", READ)
    step(2.8, 4.75, 4.0, r"\div a_\mathrm{Si}^{\,3}")
    card(4.8, 4.0, 2.75, "cells", r"2.6910\times 10^{24}", READ)
    step(7.6, 9.0, 4.0, r"\times 8")
    card(9.05, 4.0, 2.75, "atoms", r"2.1528\times 10^{25}", READ)
    card(0, 0.7, 2.75, "mass of the ball", r"1000.11\ \mathrm{g}", OTHER)
    step(2.8, 9.0, 0.7, r"\div\ 27.977\ \mathrm{g/mol}")
    card(9.05, 0.7, 2.75, "amount", r"35.7477\ \mathrm{mol}", OTHER)
    c.arrow((10.42, 3.4), (10.42, 2.88), width=0.9)
    c.arrow((10.42, 1.3), (10.42, 1.82), width=0.9)
    c.rounded_rect(5.6, 1.87, 13.2, 2.83, 0.12, fill=tint(FIXED, 0.9), color=FIXED, width=1.1)
    c.label((9.4, 2.35), r"\mathrm{atoms}\div\mathrm{moles} = 6.02214\times 10^{23}\ \mathrm{mol^{-1}}", pos="center", color=FIXED)
