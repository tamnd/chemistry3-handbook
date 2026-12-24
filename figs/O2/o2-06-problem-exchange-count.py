"""O2, Chapter 6, fig:alp-problem-fading. A model spectrum of pentan-2-one before and a long time after a base in heavy water, for 90 MHz."""

from _o2 import page
from _o2_01 import say
from _o2_06 import axis, trace

from chb.figlib import FULL, figure

H, STEP = 3.1, 7.3 / 90                                                  # a coupling of 7.3 Hz, in ppm at 90 MHz
ROW = {1: (1,), 3: (1, 2, 1), 4: (1, 3, 3, 1), 6: (1, 5, 10, 10, 5, 1)}  # the pattern of n - 1 equal neighbours
BEFORE = ((2.4, 2, 3), (2.1, 3, 1), (1.6, 2, 6), (0.9, 3, 3))            # shift, area, lines
AFTER = ((1.6, 2, 4), (0.9, 3, 3))


def lines(groups, tall):
    return [(s + STEP * (k - (n - 1) / 2), tall * area * w / sum(ROW[n])) for s, area, n in groups for k, w in enumerate(ROW[n])]


@figure("o2-06-problem-exchange-count", size=(FULL, H), aspect="auto", kind="spectrum",
        alt="Two spectra with the larger shift on the left. Above: three lines at 2.4 with the area 2, one line at 2.1 with the area 3, six lines at 1.6 with the area 2, three lines at 0.9 with the area 3, and a low line of the water at 4.8. "
            "Below: nothing at 2.4 and 2.1, four lines at 1.6 with the area 2, the three lines at 0.9 as before, and a tall line of the water.")
def fading(c):
    page(c, FULL, H)
    at = lambda v: 2.6 + (2.75 - v) * 4.7 if v < 3 else 0.4 + (5.0 - v) * 4.7
    for y, groups, water, words in ((4.7, BEFORE, 0.35, "before the base"), (1.05, AFTER, 2.35, "after a long time")):
        trace(c, at, y, lines(groups, 0.72), 0.008, 1.0, "ink", 0.6, 2.72)
        trace(c, at, y, [(4.8, water)], 0.012, 1.0, "mutedtext", 4.62, 4.98)
        say(c, 13.2, y + 2.5, words, "ink", "left")
        for s, area, n in groups:
            say(c, at(s), y + 0.72 * area * max(ROW[n]) / sum(ROW[n]) + 0.42, rf"\textbf{{{area}}}")
        say(c, at(4.8) + 0.2, y + water + 0.05 if water < 1 else y + water - 0.2, "water", "mutedtext", "right")
        axis(c, at(4.98), at(4.62), y - 0.06, (4.8,), at)
        axis(c, at(2.72), at(0.6), y - 0.06, (2.5, 2.0, 1.5, 1.0), at, lambda v: f"{v:.1f}")
        for x in (at(4.62) + 0.1, at(2.72) - 0.1):
            c.segment((x - 0.08, y - 0.24), (x + 0.08, y + 0.12), color="ink", width=0.8)
    say(c, at(1.7), 0.25, "chemical shift in ppm", "mutedtext")
