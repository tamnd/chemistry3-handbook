"""S13, Chapter 5, fig:fla-match-the-lamp. An unknown lamp and three elements under it. The still picture of
interactive/match-the-lamp; it is the lamp of ex:fla-which-lamp."""

from _s13 import page
from _s13_05 import NAMES, strip

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s13-05-match-the-lamp", size=(FULL, 2.55), kind="spectrum", aspect="auto",
        alt="Above, an unknown lamp with a line at 405, one at 436, one at 546 and two close together near 578 nanometres. Below, the lines of hydrogen, helium and mercury. Only those of mercury stand under the lines of the lamp.")
def match(c):
    page(c, FULL, 2.55)
    x0, x1 = 2.9, 13.1
    s = strip(c, x0, x1, 4.75, 1.05, "Hg")
    for w in (404.66, 435.83, 546.07, 578.0):
        c.label((s(w), 5.8), f"{w:.0f}", pos="above", size="footnotesize", gap=1.5, tick=True)
    c.text((x0 - 0.2, 5.27), "the unknown lamp", pos="left", gap=0, size="footnotesize")
    for i, el in enumerate(("H", "He", "Hg")):
        y = 3.4 - 1.1 * i
        s = strip(c, x0, x1, y, 0.8, el)
        c.text((x0 - 0.2, y + 0.4), NAMES[el], pos="left", gap=0)
    s.axis(range(400, 701, 50), "wavelength", "nm")
