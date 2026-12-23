"""S13, Chapter 5, fig:fla-summary-from-colour-to-step. The way of the chapter: colour, wavelength, energy of a packet, steps."""

from _s13 import page
from _s13_05 import INK, step

from chb.figlib import FULL, figure

STOPS = (("colour", "what your eye says", "yellow"), ("wavelength", "what the ruler says", "589 nm"), ("energy", "what one packet has", "2.11 eV"), ("steps", "what is in the atom", ""))
WAYS = ("spectroscope", "1240 divided by it", "a difference")


@figure("s13-05-summary-from-colour-to-step", size=(FULL, 1.9), kind="map",
        alt="Four boxes in a row, joined by arrows. The colour yellow leads by a spectroscope to the wavelength, 589 nanometres. The wavelength leads, with 1240 divided by it, to the energy of one packet, 2.11 electronvolts. "
            "The energy is the difference of two steps in the atom, drawn as two lines with an arrow down.")
def way(c):
    page(c, FULL, 1.9)
    w, gap = 2.35, 1.17
    for j, (head, words, value) in enumerate(STOPS):
        x = 0.15 + (w + gap) * j
        c.rounded_rect(x, 1.0, x + w, 3.6, 0.15, color="#0F6868", width=1.1)
        c.text((x + w / 2, 3.2), rf"\strut \textbf{{{head}}}", gap=0)
        if value:
            c.text((x + w / 2, 2.05), rf"\strut {value}", gap=0, color=INK["yellow"] if j == 0 else "ink")
        else:
            step(c, x + 0.5, x + 1.8, 2.65, width=1.8)
            step(c, x + 0.5, x + 1.8, 1.45, width=1.8)
            c.arrow((x + 1.15, 2.62), (x + 1.15, 1.5), color=INK["yellow"], width=1.8)
        c.text((x + w / 2, 0.6), rf"\strut {words}", gap=0, size="footnotesize")
        if j < 3:
            c.arrow((x + w + 0.1, 2.3), (x + w + gap - 0.1, 2.3), color="ink", width=1.3)
            c.text((x + w + gap / 2, 4.05), rf"\strut {WAYS[j]}", gap=0, size="footnotesize")
            c.segment((x + w + gap / 2, 3.85), (x + w + gap / 2, 2.4), color="muted", width=0.5, dash="dotted")
