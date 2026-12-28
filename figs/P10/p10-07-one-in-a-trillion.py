"""P10, Chapter 7, section 2. The atoms of three isotopes in one gram of living carbon, on powers of ten."""

import math

from _p10_07 import CARBON, GREY, page, plot, rect, says, words

from chb.figlib import FULL, figure, tint

H = 2.35
ALL = 6.022e23 / 12.01
SECONDS = 5700 * 365.25 * 86400
ATOMS = {12: ALL * 0.9893, 13: ALL * 0.0107, 14: 14 / 60 * SECONDS / math.log(2)}
assert f"{ATOMS[14]:.1e}" == "6.1e+10" and f"{ATOMS[14] / ALL:.1e}" == "1.2e-12"


@figure("p10-07-one-in-a-trillion", size=(FULL, H), kind="graph",
        alt="Three bars on an axis of powers of ten. Carbon-12 has 5 times ten to the 22 atoms, carbon-13 has 5 times ten to the 20, and carbon-14 has 6 times ten to the 10. Between carbon-13 and carbon-14 lie almost ten steps of ten.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.5, 1.35, 11.6, 5.4), (0, 24), (0, 3), (0, 5, 10, 15, 20), (), "atoms in one gram of living carbon", "", grid=True, tick=lambda k: rf"$10^{{{k}}}$")
    for k, (mass, n) in enumerate(ATOMS.items()):
        (x0, y0), (x1, y1) = at(0, 2.2 - k), at(math.log10(n), 2.8 - k)
        rect(c, x0, y0, x1, y1, colour=CARBON if mass == 14 else GREY, fill=tint(CARBON if mass == 14 else GREY, 0.55))
        words(c, x0 - 0.2, (y0 + y1) / 2, rf"$^{{{mass}}}$C", pos="left")
        e = int(math.log10(n))
        words(c, x1 + 0.2, (y0 + y1) / 2, rf"${n / 10**e:.1f}\times 10^{{{e}}}$", pos="right", halo=True)
    says(c, 13.35, 0.2, "computed")
