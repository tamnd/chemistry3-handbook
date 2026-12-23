"""Q1, Chapter 4, fig:vib-ratio-of-lines. The first steps of HCl and DCl, and the place of the DCl line for a perfect spring with the same force constant."""

from _q1_04 import GREY, INK, KINETIC, MOST, TOTAL, atom, first, math, page, red, text

from chb.figlib import figure

COLOURS = "real"
H = 1.9
HCL, DCL = first("HCl"), first("DCl")
GUESS = HCL * math.sqrt(red("HCl") / red("DCl"))
assert round(HCL) == 2886 and round(DCL) == 2091 and round(GUESS) == 2070


@figure("q1-04-ratio-of-lines", size=(MOST, H), kind="spectrum",
        alt="A scale of wavenumbers from 1900 to 3000 per centimetre with two lines: DCl at 2091 and HCl at 2886. A small ring close to the left of the DCl line, at 2070, marks the place for a perfect spring.")
def lines(c):
    page(c, MOST, H)
    f = lambda v: 1.0 + 9.9 * (v - 1900) / 1100
    y = 1.05
    c.path([(f(1880), y), (f(3040), y)], color=INK, width=0.7, arrow="->")
    for t in range(2000, 3001, 200):
        c.tick((f(t), y), (0, 1))
        text(c, f(t), y, str(t), INK, "below", gap=4)
    text(c, f(3000) + 0.1, 0.25, "wavenumber (cm⁻¹)", INK, "left", gap=0)
    for v, name, k, a in ((DCL, "DCl", "D", 0.2), (HCL, "HCl", "H", 0.2)):
        c.segment((f(v), y), (f(v), 3.1), color=TOTAL, width=2.2)
        x = f(v) + 0.45
        c.segment((x, 3.45), (x + 0.62, 3.45), color=INK, width=1.8)
        atom(c, x, 3.45, a, k)
        atom(c, x + 0.62, 3.45, 0.32, "Cl")
        text(c, x - 0.2, 2.65, f"{name}: {v:.0f}", INK, "right", gap=0)
    c.circle((f(GUESS), y + 0.95), 0.1, n=40, color=KINETIC, fill="white", width=1.3)
    text(c, f(GUESS) - 0.15, y + 0.95, "2070", KINETIC, "left", gap=1)
    c.path([(f(HCL) - 0.1, 1.75), (f(DCL) + 0.15, 1.75)], color=GREY, width=0.9, arrow="->")
    text(c, (f(HCL) + f(DCL)) / 2, 1.75, "swap H for D", GREY, "above", gap=2)
