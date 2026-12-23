"""E1, Chapter 11, fig:led-three-whites. The bands that a film makes of daylight (5800 K, computed), of a lamp and of a screen."""

from _e1 import page
from _e1_11 import glow, screen, strip, waves, white_led, words

from chb.figlib import FULL, figure

ROWS = (("daylight", glow(5800), "all colours"), ("a lamp", white_led, "blue and a broad hill"), ("a screen", screen, "three narrow colours"))


@figure("e1-11-three-whites", size=(FULL, 2.25), kind="spectrum",
        alt="Three bands of colour from 400 to 700 nanometres. Daylight: bright all the way from blue to red. A lamp: a bright blue line, a dark place, then a wide band "
            "from green to red. A screen: three separate bright places, blue, green and red.")
def whites(c):
    page(c, FULL, 2.25)
    x0, wide = 2.0, 7.0
    for k, (name, light, note) in enumerate(ROWS):
        y = 4.4 - 1.25 * k
        words(c, x0 - 0.15, y + 0.45, name, pos="left")
        strip(c, x0, x0 + wide, y, y + 0.9, light)
        words(c, x0 + wide + 0.15, y + 0.45, note, pos="right")
    waves(c, x0, 1.75, wide)
