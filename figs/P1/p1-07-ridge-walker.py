"""P1, Chapter 7, fig:per-ridge-walker. Carbon, neon and sodium: the spectrum, and the rooms that its peaks fill."""

from _p1_07 import boxes, fill, hund, spectrum

from chb.figlib import FULL, figure
from chb.figlib import elements as el


@figure("p1-07-ridge-walker", size=(FULL, 3.5), kind="spectrum",
        alt="Three spectra with boxes beside them. Carbon has peaks at 284.2, 16.6 and 11.3 eV and the boxes 2, 2, 2. Neon has "
            "peaks at 870.2, 48.5 and 21.6 eV and the boxes 2, 2, 6. Sodium has peaks at 1071, 71.0, 38.0 and 5.1 eV and the "
            "boxes 2, 2, 6, 1.")
def ridge_walker(c):
    for row, s in enumerate(("Na", "Ne", "C")):
        y, z = 3.1 * row, el.element(s).number
        spectrum(c, s, (0, y, 8.6, y + 2.0), lo=3, hi=3000, top=6.8, ticks=(1000, 100, 10), axis=row == 0, s=0.024, names=False,
                 push={"2s": 0.05, "2p": -0.05} if s == "C" else None)
        c.label((0.1, y + 1.6), rf"_{{{z}}}\mathrm{{{s}}}", pos="right", size="normalsize")
        x = 9.2
        for name, n in fill(z).items():
            x = boxes(c, x, y + 0.75, hund(name, n), name, u=0.5) + 0.22
    c.view(-0.3, 13.9, -1.25, 9.0)
