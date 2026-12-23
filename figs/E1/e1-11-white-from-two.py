"""E1, Chapter 11, fig:led-white-from-two. The blue peak and the hill of the powder, computed with the places and widths of hong2022."""

from _e1 import page
from _e1_11 import bell, hill, plot, strip, waves, white_led, words

from chb.figlib import FULL, figure


@figure("e1-11-white-from-two", size=(FULL, 2.9), kind="spectrum",
        alt="A curve of light against wavelength from 400 to 700 nanometres. A narrow blue peak stands at 450, then a valley near 480, then a broad low hill with "
            "its top near 540 that reaches from green to red. A coloured band below shows the same light.")
def two(c):
    page(c, FULL, 2.9)
    x0, wide, y0, high = 0.9, 11.7, 2.25, 4.1
    top = max(white_led(w) for w in range(400, 701))
    plot(c, x0, y0, wide, high, white_led, top=top, width=1.8)
    plot(c, x0, y0, wide, high, lambda w: bell(w, 450, 25), fill=False, top=top, width=0.9, dash="dashed", colour_="#1D4ED8")
    plot(c, x0, y0, wide, high, lambda w: 0.62 * hill(w), fill=False, top=top, width=0.9, dash="dashed", colour_="#92400E")
    strip(c, x0, x0 + wide, 1.45, 2.1, white_led)
    waves(c, x0, 1.3, wide)
    words(c, x0 + 2.5, 5.9, ["what is left of the blue", "of the crystal"], pos="right")
    words(c, x0 + 6.6, 5.0, "what the yellow powder gives", pos="right")
    c.arrow((x0, y0), (x0, y0 + high + 0.35), color="ink", width=0.8)
    c.text((x0 - 0.2, y0 + high + 0.5), r"\strut how much light", pos="right", gap=0)
