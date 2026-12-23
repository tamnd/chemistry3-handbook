"""A2, Chapter 6, fig:cnm-reference. Two pieces of the measured curve of record 1138 of the BMRB (linalool in CDCl3, 500 MHz): the solvent
at 77 with a line of the sample, and the reference at 0, drawn 20 times higher."""

from _a2 import CARBON, page
from _a2_06 import curve, trace, words

from chb.figlib import FULL, figure

H = 2.35
SHIFT, HEIGHT = curve("001138")
_at = {round(float(s), 1): h for s, h in zip(SHIFT, HEIGHT, strict=True)}
assert _at[0.0] == 0.0385 and _at[73.5] == 0.1975 and min(_at[77.3], _at[77.0], _at[76.8]) > 0.94


@figure("a2-06-reference-line", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two pieces of a measured carbon spectrum. Left, from 80 to 70 ppm: three high grey lines of the solvent at 77.3, 77.0 and 76.8, and a lower line of the sample at 73.5. "
            "Right, from 3 to minus 3 ppm and drawn 20 times higher: one line at 0, the reference.")
def reference(c):
    page(c, FULL, H)
    s = trace(c, (0.4, 7.9, 1.15, 4.6), "001138", 1.05, 80, 70, grey=((78, 76),), ticks=(80, 78, 76, 74, 72, 70), mark=False)
    words(c, s.x(77.03), 5.0, "the solvent, CDCl$_3$", "mutedtext")
    words(c, s.x(73.5), s.y(0.2) + 0.25, "the sample", CARBON)
    r = trace(c, (9.2, 13.0, 1.15, 4.6), "001138", 1.05, 3, -3, scale=20, ticks=(2, 0, -2), mark=False)
    words(c, r.x(0), 5.4, "the reference, TMS")
    words(c, r.x(0), 5.0, r"(drawn 20 $\times$ higher)", "mutedtext")
