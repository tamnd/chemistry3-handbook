"""E1, Chapter 4, fig:sun-portion. The energy of one mole of photons against the wavelength."""

from _e1_04 import AMBER, UVA, UVB, VIS, energy, lines, page, quad, say, tint

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as ph

BOND = 347                                     # kJ/mol, one C-C bond (bondenergies2026)
assert [round(energy(w)) for w in (300, 400, 700)] == [399, 299, 171]
EDGE = energy(1) / BOND
assert round(EDGE) == 345


@figure("e1-04-portion-size", size=(FULL, 2.6), kind="graph",
        alt="The energy of one mole of photons falls when the wavelength grows: 399 kJ at 300 nm, 299 kJ at 400 nm and 171 kJ at 700 nm. A dashed line at 347 kJ is the energy of one "
            "mole of single bonds between carbon atoms. Only light below 345 nm is above it.")
def portion(c):
    page(c, FULL, 2.6)
    f = ph.Frame(c, (280, 720), (0, 450), box=(1.2, 0.95, 9.6, 5.6))
    for a, b, colour in ((290, 320, UVB), (320, 400, UVA)):
        quad(c, f(a, 0)[0], f(0, 0)[1], f(b, 0)[0], f(0, 450)[1], fill=tint(colour, 0.85), layer=BACK)
    f.axes("", "", xticks=(300, 400, 500, 600, 700), yticks=(0, 100, 200, 300, 400))
    say(c, 5.4, 0.25, "wavelength in nm")
    say(c, 0.4, 6.15, "kJ in one mole of photons", pos="right")
    say(c, f(305, 0)[0], f(0, 45)[1], "UVB", UVB)
    say(c, f(360, 0)[0], f(0, 45)[1], "UVA", UVA)
    c.path([f(w, energy(w)) for w in range(280, 721, 5)], color=VIS, width=2.0)
    c.segment(f(280, BOND), f(720, BOND), color=AMBER, width=1.2, dash="dashed")
    for w in (300, 400, 700):
        c.circle(f(w, energy(w)), 0.09, color=VIS, width=0.8, fill=VIS)
        say(c, f(w, 0)[0] + 0.15, f(0, energy(w))[1] + 0.28, f"{energy(w):.0f}", pos="right")
    lines(c, 10.05, f(0, BOND)[1] + 0.2, ("to break one mole of", "C--C bonds: 347 kJ"), colour=AMBER, pos="right")
    lines(c, 10.05, 2.9, ("One portion of UVB", "has enough for such", "a bond. One of red", "light has only half", "of it."), pos="right")
