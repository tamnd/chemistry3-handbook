"""I2, Chapter 5, fig:hue-three-scales. One line through three scales: nm, cm^-1 and kJ/mol."""

from _i2_05 import digits, light, page
from _i2_numbers import KJ, nanometres
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("i2-05-from-nm-to-kj", size=(FULL, 1.95), aspect="auto", kind="graph",
        alt="Three scales under one another, with the energy growing to the right. Above: the wavelength from 800 to 350 nm, with a rainbow under it. Middle: the wavenumber from 12,000 to "
            "28,000 per centimetre. Below: the energy from 150 to 325 kJ per mole. One upright line goes through 493 nm, 20,300 per centimetre and 243 kJ per mole.")
def from_nm_to_kj(c):
    page(c, FULL, 1.95)
    x = lambda v: 1.0 + 10.6 * (v - 12000) / 16000
    n = 90
    for k in range(n):
        u, v = 1e7 / 700 + k * (25000 - 1e7 / 700) / n, 1e7 / 700 + (k + 1) * (25000 - 1e7 / 700) / n
        c.polygon([(x(u), 3.55), (x(v) + 0.01, 3.55), (x(v) + 0.01, 3.95), (x(u), 3.95)], fill=light(2e7 / (u + v)), color=None, width=0)
    for y, unit in ((4.0, "nm"), (2.3, r"cm$^{-1}$"), (0.9, "kJ/mol")):
        c.segment((1.0, y), (11.6, y), width=1.0)
        c.text((11.85, y), r"\strut " + unit, pos="right", gap=0)
    for nm in (800, 700, 600, 500, 450, 400, 360):
        c.segment((x(nanometres(nm)), 4.0), (x(nanometres(nm)), 4.12), width=0.9)
        c.text((x(nanometres(nm)), 4.4), r"\strut " + str(nm), gap=0)
    for v in range(13000, 28001, 5000):
        c.segment((x(v), 2.3), (x(v), 2.18), width=0.9)
        c.text((x(v), 1.88), r"\strut " + digits(v), gap=0)
    for e in range(150, 326, 25):
        c.segment((x(e / KJ), 0.9), (x(e / KJ), 0.78), width=0.9)
        c.text((x(e / KJ), 0.45), r"\strut " + str(e), gap=0)
    at = x(20300)
    c.segment((at, 0.9), (at, 4.0), color="ink", width=1.8)
    for y, words in ((2.62, "20,300"), (1.22, "243")):
        c.text((at + 0.12, y), r"\strut \textbf{" + words + "}", pos="right", gap=0)
    c.circle((at, 4.0), 0.08, fill="ink")
