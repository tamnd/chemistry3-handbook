"""S13, Chapter 5, fig:fla-sun-with-dark-lines. Dark lines in the light of the Sun over the bright lines of hydrogen and sodium.
Only the lines of these two elements are drawn; the true spectrum has thousands of dark lines."""

from _s13 import page
from _s13_05 import LINES, strip
from _s13_lines import DARK, Scale

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-05-sun-with-dark-lines", size=(FULL, 2.1), kind="spectrum",
        alt="Above, a band of all colours, the light of the Sun, with five dark lines at 410, 434, 486, 589 and 656 nanometres. Below it, two dark strips with bright lines: hydrogen has four of the places and sodium has the one at 589.")
def sun(c):
    page(c, FULL, 2.1)
    x0, x1 = 2.6, 12.8
    band = Scale(c, (x0, 3.55, x1, 4.75), 390, 700)
    band.band(390, 700)
    for nm in (*LINES["H"], 589.3):
        c.segment((band(nm), 3.55), (band(nm), 4.75), color=DARK, width=1.8)
        c.label((band(nm), 4.75), f"{nm:.0f}", pos="above", size="footnotesize", gap=2)
        c.segment((band(nm), 3.5), (band(nm), 2.68 if nm != 589.3 else 1.98), color="muted", width=0.5, dash="dotted")
    c.text((x0 - 0.2, 4.15), "the Sun", pos="left", gap=0)
    for y, el, name in ((2.15, "H", "hydrogen"), (1.45, "Na", "sodium")):
        s = strip(c, x0, x1, y, 0.5, el, 390, 700, 1.8)
        c.text((x0 - 0.2, y + 0.25), name, pos="left", gap=0)
    s.axis(range(400, 701, 50), "wavelength", "nm")
