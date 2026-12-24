"""A2, Chapter 11, fig:noe-check-pattern. Three computed ring regions: 1,2,4, then 1,3,5 with two signals on one place, then 1,2,3."""

from _a2_11 import FULL, Signal, comb, figure, page, words

CASES = (("A", (Signal(7.20, 1, ((8.2, 1),)), Signal(6.95, 1, ((8.2, 1), (2.0, 1))), Signal(6.80, 1, ((2.0, 1),))), ("1H", "1H", "1H")),
         ("B", (Signal(6.72, 1, ((2.0, 2),)), Signal(6.58, 2, ((2.0, 1),))), ("1H", "2H")),
         ("C", (Signal(7.10, 1, ((7.8, 2),)), Signal(6.85, 1, ((7.8, 1),)), Signal(6.70, 1, ((7.8, 1),))), ("1H", "1H", "1H")))


@figure("a2-11-check-pattern", size=(FULL, 3.3), aspect="auto", kind="spectrum",
        alt="Three computed spectra from 7.3 to 6.45 ppm, one under another. A: a doublet of 8.2 Hz at 7.20, a doublet of 8.2 Hz with a small "
            "step at 6.95, and a narrow doublet at 6.80, each 1H. B: a narrow triplet at 6.72 with 1H and a narrow doublet at 6.58 with 2H. "
            "C: a triplet of 7.8 Hz at 7.10 and doublets of 7.8 Hz at 6.85 and 6.70, each 1H.")
def patterns(c):
    page(c, FULL, 3.3)
    for k, (name, signals, areas) in enumerate(CASES):
        y = 6.05 - 2.4 * k
        comb(c, (1.0, 13.15, y, y + 2.15), signals, 7.3, 6.45, [7.2, 7.0, 6.8, 6.6] if k == 2 else (), axis="shift of the proton in ppm" if k == 2 else "",
             names=areas, top=0.72)
        words(c, 0.45, y + 0.9, name, size="large")
