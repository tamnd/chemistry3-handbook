"""P5, Chapter 7, fig:ram-sol-spectra. The three dances of an invented molecule and its two spectra, before and after an exchange."""

from _p5 import GREY, SHAKE, STRUT, page, says
from _p5_07 import AGAINST, BEND, IN_STEP, Axis

from chb.figlib import figure


def three(c, x, y, ways, across, heavy=False):
    for a, b in ((-0.75, 0), (0, 0.75)):
        c.segment((x + a, y), (x + b, y), color=GREY, width=2.0)
    for k, name in enumerate("XYX"):
        px = x + 0.75 * (k - 1)
        thick = heavy and k == 2
        c.circle((px, y), 0.24, color="ink", width=1.8 if thick else 0.8, fill="#D5D9DE" if name == "X" else "white")
        c.text((px, y), name, size="small")
        if across and across[k]:
            s = 1 if across[k] > 0 else -1
            c.arrow((px, y + 0.27 * s), (px, y + 0.27 * s + across[k]), color=SHAKE, width=1.4)
        elif ways and ways[k]:
            c.arrow((px, y + 0.38), (px + ways[k] * (0.7 if k == 1 else 1), y + 0.38), color=SHAKE, width=1.4)


@figure("p5-07-sol-spectrum-and-back", size=(5.3, 2.9), kind="drawing",
        alt="On top three drawings of X Y X: against each other 1400, in step 900, the bend 500. Below on the left, the two spectra: infrared lines at 1400 and 500 go up, a Raman line at 900 goes down. Below on the right, after the exchange of one X for a heavy one: all three lines go up and down, a little lower in wavenumber, and the new ones are short.")
def back(c):
    page(c, 5.3, 2.9)
    for x, ways, across, words in ((2.3, AGAINST, None, "against each other, 1400"), (6.73, IN_STEP, None, "in step, 900"), (11.1, None, BEND, "bend, 500")):
        three(c, x, 6.15, ways, across)
        c.text((x, 5.2), STRUT + words, size="small", pos="below", gap=0)
    for left, name, shift, faint in ((0.9, "two equal ends", 0, 0.0), (7.5, "one end is heavy", 1, 0.35)):
        a = Axis(c, left, left + 5.2, 1600, 300, 2.35)
        c.segment((left, 2.35), (left + 5.2, 2.35), width=0.8)
        for place, seen in ((1400 - 18 * shift, "up"), (900 - 22 * shift, "down"), (500 - 6 * shift, "up")):
            for side, colour, kind in ((1, "ink", "up"), (-1, SHAKE, "down")):
                h = 1.25 if seen == kind else 1.25 * faint
                if h:
                    c.segment((a(place), 2.35), (a(place), 2.35 + side * h), color=colour, width=2.0, dash="solid" if side > 0 else "dashed")
        for t in (1500, 1000, 500):
            c.segment((a(t), 2.3), (a(t), 2.4), width=0.7)
            c.text((a(t), 0.92), STRUT + str(t), pos="below", size="small", gap=0)
        c.text((left + 2.6, 4.2), STRUT + name)
    c.text((7.35, 2.85), STRUT + "infrared", pos="left", size="small", gap=0)
    c.text((7.35, 1.85), STRUT + "Raman", pos="left", size="small", color=SHAKE, gap=0)
    says(c, 13.2, 0.3, "invented")
