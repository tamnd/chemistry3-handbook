"""S13, Chapter 9, fig:mos-from-line-to-number. The wavelength, the frequency and its root for ten metals, computed once for the
reader from the wavelengths of Moseley."""

from _s13_09 import RED, STRONG, SYMBOL, TEN, frequency, root

from chb.figlib import FULL, figure
from chb.figlib.table import Table


@figure("s13-09-from-line-to-number", size=(FULL, 3.1), kind="drawing",
        alt="A table with ten rows from calcium, 20, to zinc, 30. The columns are the metal, its place, the wavelength in nanometres, the frequency, which is 0.2998 divided by the wavelength, and the root of the frequency. The root goes from 0.943 for calcium to 1.440 for zinc, by about 0.05 for each place.")
def sums(c):
    rows = [[SYMBOL[z], str(z), f"{STRONG[z]:.4f}", f"{frequency(STRONG[z]):.3f}", f"{root(STRONG[z]):.3f}"] for z in TEN]
    t = Table(c, rows, head=["metal", "place", "wavelength (nm)", "frequency", "its root"], height=0.6, widths=[1.7, 1.6, 3.3, 3.1, 2.4])
    t.tint(col=4, color=RED, k=0.88)
    y = t.bottom - 0.42
    for a, b, words in ((2, 3, "divide 0.2998 by it"), (3, 4, "take the root")):
        p, q = (t.x[a] + t.x[a + 1]) / 2, (t.x[b] + t.x[b + 1]) / 2
        c.arrow((p + 0.1, y + 0.2), (q - 0.1, y + 0.2), color=RED, width=1.0)
        c.text(((p + q) / 2, y + 0.1), words, pos="below", color=RED, gap=1)
