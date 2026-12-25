"""A3, Chapter 7, fig:ift-check-which. Three sums and three spectra. Which belong together?"""

from _a3_07 import ANALYTE, curve, foothold, frame, page, panel, say, seen, total, under
from chb.figlib import FULL, figure


@figure("a3-07-check-which-spectrum", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Above, three sums A, B and C. A swells quickly, B keeps the same height all the way, C fades once and comes back late. "
            "Below, three spectra 1, 2 and 3: one with two lines close together, one with two lines far apart, and one with a single line.")
def check_which_spectrum(c):
    page(c, FULL, 3.0)
    sums = ([(1000, 1), (1200, 1)], [(1100, 2)], [(1000, 1), (1040, 1)])
    for k, lines in enumerate(sums):
        x0 = 0.1 + 4.48 * k
        panel(c, x0, 4.35, x0 + 4.3, 7.5)
        say(c, x0 + 0.35, 7.1, "ABC"[k], bold=True)
        g = frame(c, (0, 300), (-2.1, 2.1), (x0 + 0.25, 4.6, x0 + 4.05, 6.8))
        curve(c, g, lambda t, s=lines: total(s, 1e-4 * t), "ink", 0.9, n=1200)
    for k, lines in enumerate((sums[2], sums[0], sums[1])):
        x0 = 0.1 + 4.48 * k
        panel(c, x0, 0.9, x0 + 4.3, 4.0)
        say(c, x0 + 0.35, 3.6, "123"[k], bold=True)
        g = frame(c, (900, 1300), (0, 2.2), (x0 + 0.35, 1.55, x0 + 3.95, 3.4))
        under(c, g, lambda v, s=lines: seen(s, 0.05, v), ANALYTE, 0.8, n=500, width=1.4)
        foothold(c, g, (900, 1000, 1100, 1200, 1300), drop=0.3)
    say(c, 6.73, 0.4, "above: path difference to 300 micrometres; below: waves in one centimetre", small=True, hue="muted")
