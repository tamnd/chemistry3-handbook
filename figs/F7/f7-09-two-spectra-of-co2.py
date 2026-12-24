"""F7, Chapter 9, fig:see-co2-spectra. The measured places of carbon dioxide in the infrared and in Raman light."""

from _f7 import page
from _f7_08 import ruler
from _f7_09 import seen, two_lights

from chb.figlib import FULL, figure


@figure("f7-09-two-spectra-of-co2", size=(FULL, 2.2), kind="graph",
        alt="A ruler from 500 to 2500 per centimetre. Upward, in the infrared, carbon dioxide has a band at 667 and one at 2349. Downward, in Raman light, it has lines at 1285 and 1388. No place is in both.")
def lines(c):
    page(c, FULL, 2.2)
    x = ruler(c, 500, 2500, 1.7, 12.9, 0.95, 500)
    infrared, raman = seen("CO2")
    assert min(abs(a - b) for a in infrared for b in raman) > 500
    two_lights(c, x, 3.4, infrared, raman, ends=(1.7, 12.9))
    c.label((7.3, 0.2), r"\text{wavenumber}\ /\ \mathrm{cm^{-1}}", pos="center", size="small")
