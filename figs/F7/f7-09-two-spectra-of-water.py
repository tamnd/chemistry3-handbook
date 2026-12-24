"""F7, Chapter 9, fig:see-water-spectra. The measured places of water vapour in the infrared and in Raman light."""

from _f7 import page
from _f7_08 import RIGHT, ruler
from _f7_09 import seen, two_lights

from chb.figlib import FULL, figure


@figure("f7-09-two-spectra-of-water", size=(FULL, 2.2), kind="graph",
        alt="A ruler from 1000 to 4000 per centimetre. Upward, in the infrared, water has bands at 1595, 3657 and 3756. Downward, in Raman light, it has one line at 3654, below the band at 3657. A ring marks the two.")
def lines(c):
    page(c, FULL, 2.2)
    x = ruler(c, 1000, 4000, 1.7, 12.9, 0.95, 500)
    infrared, raman = seen("H2O")
    near = [(a, b) for a in infrared for b in raman if abs(a - b) < 10]
    assert len(near) == 1 and abs(near[0][0] - near[0][1]) < 3
    at = x(sum(near[0]) / 2)
    c.path([(at - 0.2, 2.45), (at + 0.2, 2.45), (at + 0.2, 4.35), (at - 0.2, 4.35)], closed=True, color=RIGHT, width=1.4)
    two_lights(c, x, 3.4, infrared, raman, ends=(1.7, 12.9))
    c.text((at - 0.35, 2.75), "the same place", pos="left", gap=0, size="small", color=RIGHT)
    c.label((7.3, 0.2), r"\text{wavenumber}\ /\ \mathrm{cm^{-1}}", pos="center", size="small")
