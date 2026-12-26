"""P5, Chapter 7, fig:ram-shift-stays. The new line of nitrogen for two lamps, on a scale of energy and on one of nanometres."""

from _p5 import SHAKE, STRUT, page
from _p5_07 import BLUE, N2, VIOLET, Axis, comes_out, more_energy, place

from chb.figlib import figure


@figure("p5-07-shift-stays-when-the-lamp-changes", size=(5.3, 3.1), kind="graph",
        alt="Two scales. On the upper one, in wavenumbers from 25,000 to 20,000, the violet lamp and the blue lamp each have an arrow of the same length, 2330, to their new lines. On the lower one, in nanometres from 400 to 500, the arrow of the violet lamp is 42 long and that of the blue lamp 49.")
def shift(c):
    page(c, 5.3, 3.1)
    up, down = Axis(c, 2.2, 13.0, 25200, 20000, 5.0), Axis(c, 2.2, 13.0, 398, 490, 1.25)
    for a, unit in ((up, place), (down, lambda nm: nm)):
        for k, (lamp, name) in enumerate(((VIOLET, "violet"), (BLUE, "blue"))):
            y = a.y + 1.75 - 0.85 * k
            p, q = a(unit(lamp)), a(unit(comes_out(lamp, N2)))
            c.text((2.0, y), STRUT + name, pos="left", gap=0)
            c.segment((p, y - 0.32), (p, y + 0.32), width=3.0)
            c.segment((q, y - 0.32), (q, y + 0.32), color=SHAKE, width=1.4)
            c.arrow((p + 0.08, y), (q - 0.03, y), color=SHAKE, width=1.2)
            words = "2330" if a is up else f"{comes_out(lamp, N2) - lamp:.0f} nm"
            c.text(((p + q) / 2, y + 0.02), STRUT + words, pos="above", size="small", color=SHAKE, gap=0)
    up.draw((25000, 24000, 23000, 22000, 21000, 20000), "wavenumber in cm$^{-1}$")
    more_energy(c, 2.2, 4.1)
    down.draw((400, 420, 440, 460, 480), "wavelength in nm")
