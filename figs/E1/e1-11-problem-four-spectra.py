"""E1, Chapter 11, fig:led-problem-four-spectra. A candle, B cool white, C red LED, D warm white; each as high as its highest place."""

from _e1 import page
from _e1_11 import cool_led, glow, plot, red_led, warm_led, waves

from chb.figlib import FULL, figure

CURVES = (("A", glow(1900)), ("B", cool_led), ("C", red_led), ("D", warm_led))


@figure("e1-11-problem-four-spectra", size=(FULL, 3.5), kind="spectrum",
        alt="Four curves of light from 400 to 700 nanometres. A climbs from blue to red without a break. B has a high narrow peak at 450 and a low broad hill. C is one narrow "
            "peak near 635. D has a low narrow peak at 450 and a high broad hill with its top near 600.")
def four(c):
    page(c, FULL, 3.5)
    for k, (name, light) in enumerate(CURVES):
        x, y = 0.75 + 6.65 * (k % 2), 5.5 - 4.2 * (k // 2)
        plot(c, x, y, 5.5, 2.75, light, width=1.6)
        c.segment((x, y), (x, y + 2.9), width=0.8)
        waves(c, x, y, 5.5, name=k > 1)
        c.text((x + 0.4, y + 2.45), r"\textbf{" + name + "}", size="large")
