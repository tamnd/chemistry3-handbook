"""B3, Chapter 2, fig:dhm-check-salts. The helix of AGGGAGCAGATGCTGGTAC in 0.015 and in 0.15 mol/L of salt. The picture does not say which is which, for the reader has to find it."""

from _b3 import DNA, EDGE, note, page
from _b3_01 import plot, words
from _b3_02 import NINETEEN, SOFT, melts, opened
from chb.figlib import FULL, figure


@figure("b3-02-check-two-salts", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Two curves of the same form rise from zero to one. The left one passes one half at 51.5 degrees, and the right one at 62.9 degrees.")
def check_two_salts(c):
    page(c, FULL, 2.7)
    at = plot(c, 1.2, 1.2, 11.9, 4.7, (40, 75), (0, 1), [40, 45, 50, 55, 60, 65, 70, 75], [0, 0.25, 0.5, 0.75, 1], "", "share of open helices")
    c.segment(at(40, 0.5), at(75, 0.5), color=EDGE, width=1.0, dash="dashed")
    for salt, want, ink in ((0.015, 51.5, SOFT), (0.15, 62.9, DNA)):
        tm = melts(*NINETEEN, salt)
        if abs(tm - want) > 0.06:
            raise ValueError("not the number of the text")
        c.path([at(40 + k / 4, opened(40 + k / 4, NINETEEN[0], tm)) for k in range(141)], color=ink, width=2.2)
        p = at(tm, 0.5)
        c.circle(p, 0.1, fill="white", color=ink, width=1.6)
        words(c, p[0] + 0.2, p[1] - 0.28, f"{want} °C", "right", ink)
    words(c, 13.1, 0.4, "temperature, °C", "left")
    note(c, 9.6, 0.4, "computed for 1 µmol/L of strands")
