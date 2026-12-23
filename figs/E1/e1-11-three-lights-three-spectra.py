"""E1, Chapter 11, fig:led-three-lights-three-spectra. Daylight and candle as glowing bodies (computed by Planck's law), and the white LED."""

from _e1 import page
from _e1_11 import glow, plot, strip, waves, white_led, words

from chb.figlib import FULL, figure

LIGHTS = (("daylight", glow(5800)), ("a candle", glow(1900)), ("a white LED", white_led))


@figure("e1-11-three-lights-three-spectra", size=(FULL, 2.35), kind="spectrum",
        alt="Three curves of light from 400 to 700 nanometres. Daylight: nearly level. Candle: almost nothing in the blue, and a steep climb to the red. White LED: a "
            "blue peak, a valley, a broad hill. Under each curve lies its band of colours.")
def three(c):
    page(c, FULL, 2.35)
    wide = 3.7
    for k, (name, light) in enumerate(LIGHTS):
        x0 = 0.4 + 4.48 * k
        plot(c, x0, 2.05, wide, 2.7, light, width=1.5)
        c.segment((x0, 2.05), (x0 + wide, 2.05), width=0.6)
        strip(c, x0, x0 + wide, 1.4, 1.93, light)
        waves(c, x0, 1.28, wide, name=False)
        words(c, x0 + wide / 2, 5.4, name)
    words(c, FULL * 2.54 / 2, 0.38, "wavelength in nm")
