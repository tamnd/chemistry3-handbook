"""S13, Chapter 5, fig:fla-one-drop-one-colour. Two steps of the sodium atom, one drop, one packet and one line."""

from _s13 import electron, page
from _s13_05 import INK, packet, ripple, step, strip

from chb.figlib import FULL, figure

COLOURS = "real"
E = packet(589.0)
assert round(E, 2) == 2.11


@figure("s13-05-one-drop-one-colour", size=(FULL, 2.45), kind="energy-profile",
        alt="On the left two steps of a sodium atom, 2.11 electronvolts apart. An electron drops from the upper to the lower one. A short yellow wave leaves the atom and goes to a dark strip on the right, "
            "on which one yellow line stands at 589 nanometres.")
def drop(c):
    page(c, FULL, 2.45)
    lo, hi = 1.2, 4.6
    step(c, 1.7, 4.6, lo)
    step(c, 1.7, 4.6, hi)
    c.text((1.55, lo), "lower step", pos="left", gap=0, size="small")
    c.text((1.55, hi), "upper step", pos="left", gap=0, size="small")
    c.circle((3.6, hi + 0.13), 0.11, color="muted", fill="white", width=0.7)      # where the electron was
    electron(c, 3.6, lo + 0.13)
    c.arrow((3.6, hi - 0.06), (3.6, lo + 0.34), color="ink", width=1.4)
    c.label((2.35, (lo + hi) / 2), rf"{E:.2f}\,\mathrm{{eV}}", pos="center")
    c.arrow((2.35, 3.2), (2.35, hi - 0.06), color="muted", width=0.7)
    c.arrow((2.35, 2.6), (2.35, lo + 0.06), color="muted", width=0.7)
    ripple(c, (4.3, 2.9), (6.6, 2.9), INK["yellow"], waves=5, high=0.16, width=1.6)
    c.text((5.4, 3.45), "one packet", gap=0, size="small")
    s = strip(c, 7.0, 13.0, 2.2, 1.4, "Na", width=1.6)
    s.axis(range(400, 701, 100), "wavelength", "nm")
    c.label((s(589.3), 3.6), "589", pos="above", size="footnotesize", gap=1.5, tick=True)
    c.text((3.15, 0.55), r"\strut one drop", gap=0)
    c.text((10.0, 0.55), r"\strut one line", gap=0)
