"""S13, Chapter 5, fig:fla-hydrogen-four-lines. The four lines of hydrogen that an eye can see, on the ruler of wavelengths."""

from _s13 import page
from _s13_05 import LINES, strip

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-05-hydrogen-four-lines", size=(FULL, 1.55), kind="spectrum",
        alt="A dark strip with the four lines of hydrogen: violet at 410 nanometres, blue at 434, blue green at 486 and red at 656. Below it, the gaps from line to line: 24, 52 and 170 nanometres.")
def four(c):
    page(c, FULL, 1.55)
    s = strip(c, 0.6, 12.7, 1.45, 1.35, "H", 390, 700, 2.4)
    for nm in LINES["H"]:
        c.label((s(nm), 2.8), f"{nm:.0f}", pos="above", size="small", gap=2)
    s.axis(range(400, 701, 50), "wavelength", "nm")
