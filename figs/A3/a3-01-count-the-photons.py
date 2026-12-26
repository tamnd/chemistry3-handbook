"""A3, Chapter 1, fig:ins-count. Photons each second in one microwatt: P lambda / (h c)."""

from _a3 import ANALYTE, page
from _a3_01 import dots, plot
from _a3_numbers import C, H
from chb.figlib import FULL, figure


def photons(nm, watt=1e-6):
    """Photons each second, in units of 10^12."""
    return watt * nm * 1e-9 / (H * C) / 1e12


@figure("a3-01-count-the-photons", size=(FULL, 2.4), kind="graph",
        alt="A straight line through zero. Across: the wavelength from 0 to 800 nanometres. Up: photons each second in one microwatt, in units of ten to the "
            "twelfth. Four points: 2.01 at 400, 2.52 at 500, 3.02 at 600 and 3.52 at 700 nanometres.")
def count(c):
    page(c, FULL, 2.4)
    f = plot(c, (1.4, 1.35, 11.6, 5.1), (0, 800), (0, 4.2), (0, 200, 400, 600, 800), (0, 1, 2, 3, 4), "wavelength, nm", r"photons each second, $10^{12}$")
    f.curve(photons, 0, 400, color="muted", width=1.0, dash="dashed")
    f.curve(photons, 400, 800, color=ANALYTE, width=1.6)
    for nm in (400, 500, 600, 700):
        dots(f, [nm], [photons(nm)], r=0.1)
        p = f(nm, photons(nm))
        c.text((p[0] + 0.15, p[1] - 0.28), f"{photons(nm):.2f}", pos="right", gap=0)
