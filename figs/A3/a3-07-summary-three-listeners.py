"""A3, Chapter 7, fig:ift-summary. Mirror, laser, magnet: what goes in, what comes back."""

from _a3_07 import BEAM, GREEN, THREE, page, say
from chb.figlib import FULL, figure


@figure("a3-07-summary-three-listeners", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A table with three columns, a mirror that moves, a laser, and a magnet, and four rows: what goes in, what the detector gets, how a spectrum is made of it, and what decides the detail.")
def summary_three_listeners(c):
    page(c, FULL, 2.6)
    xs = (0.2, 2.75, 6.35, 9.95)
    for x, words, hue in zip(xs[1:], ("infrared with a mirror", "Raman", "a magnet"), (BEAM, GREEN, THREE), strict=True):
        say(c, x, 6.15, words, pos="right", bold=True, hue=hue)
    c.segment((0.1, 5.75), (13.35, 5.75), width=1.1)
    rows = (("goes in", "all colours at once", "one colour, strong", "a short push"),
            ("comes back", "a sum over the way", "changed light, faint", "a sound over time"),
            ("then", "a transform", "a grating, mostly", "a transform"),
            ("fine detail by", "a longer way", "a narrow slit", "longer listening"),
            ("watch out for", "air in the beam", "glow", "too short a wait"))
    for k, row in enumerate(rows):
        y = 5.2 - 1.05 * k
        for j, (x, words) in enumerate(zip(xs, row, strict=True)):
            say(c, x, y, words, pos="right", hue="muted" if j == 0 else "ink", small=True)
        c.segment((0.1, y - 0.52), (13.35, y - 0.52), color="light", width=0.8)
