"""O1, Chapter 6, fig:mir-colour. The specific rotation of table sugar for four wavelengths: the angles of the certificate of the standard
sugar of NIST (26.016 g in 100 mL, a tube of 1 dm), and a curve through two of them."""

import math

from _o1_06 import page, words

from chb.figlib import FULL, figure, physics

COLOURS = "real"
W = 0.95 * FULL
RHO = 0.26016                                            # g/mL
ANGLES = ((546.23, 20.38), (589.44, 17.306), (632.99, 14.870), (882.60, 7.415))
POINTS = [(nm, a / RHO) for nm, a in ANGLES]
INKS = ("#2E9E3F", "#D9A400", "#D0301F", "#6B2A2A")
NAMES = ("green", "yellow", "red", "infrared")


def drude():
    """a and the square of the wavelength 0 of the curve a / (nm^2 - q) through the first two points."""
    (l1, r1), (l2, r2) = POINTS[:2]
    q = (r1 * l1 ** 2 - r2 * l2 ** 2) / (r1 - r2)
    return r1 * (l1 ** 2 - q), q


@figure("o1-06-colour-of-the-lamp", size=(W, 2.6), aspect="auto", kind="graph",
        alt="A falling curve of the specific rotation of sugar against the wavelength from 500 to 950 nm, with four points: 78.3 at 546 nm, 66.5 at "
            "589 nm, 57.2 at 633 nm and 28.5 at 883 nm.")
def colour(c):
    page(c, W, 2.6)
    a, q = drude()
    f = physics.Frame(c, (500, 950), (0, 100), box=(1.4, 1.15, 12.2, 6.0))
    f.axes("", "", "", "", xticks=(500, 600, 700, 800, 900), yticks=(0, 20, 40, 60, 80, 100))
    curve = lambda nm: a / (nm ** 2 - q)  # noqa: E731
    c.path([tuple(p) for p in f.fn(curve, 500, 950)], color="muted", width=1.6)
    for (nm, r), ink, name in zip(POINTS, INKS, NAMES):
        assert abs(curve(nm) - r) < 0.4, (nm, r, curve(nm))
        p = f(nm, r)
        c.circle(tuple(p), 0.13, n=30, fill=ink, color="ink", width=0.8)
        c.text((p[0] + (0.25 if nm < 800 else -2.4), p[1] + (0.2 if nm < 800 else 0.9)), rf"\strut {name}, {nm:.0f} nm: +{r:.1f}", pos="right", gap=0)
    assert 140 < math.sqrt(q) < 160
    words(c, 6.8, 0.35, "wavelength of the light in nm")
    c.text((0.15, 6.45), r"\strut specific rotation", pos="right", gap=0)
