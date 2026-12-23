"""E1, Chapter 4, fig:sun-band. Light from 280 to 750 nm as one band, with the two parts that you cannot see."""

from _e1_04 import BACK, UVA, UVB, page, quad, rgb, say, tint

from chb.figlib import FULL, figure

COLOURS = "real"
X0, X1, LO, HI = 0.5, 13.0, 280, 750


def at(w):
    return X0 + (X1 - X0) * (w - LO) / (HI - LO)


@figure("e1-04-band-of-light", size=(FULL, 1.75), kind="drawing",
        alt="A band of light by its wavelength. From 290 to 320 nm UVB, from 320 to 400 nm UVA, both without a colour, then the colours from violet at 400 nm to red at 700 nm. An arrow to the left "
            "says: shorter wave, more energy in each photon.")
def band(c):
    page(c, FULL, 1.75)
    y0, y1 = 1.35, 2.45
    quad(c, at(290), y0, at(320), y1, fill=tint(UVB, 0.6), colour="ink", width=0.6)
    quad(c, at(320), y0, at(400), y1, fill=tint(UVA, 0.68), colour="ink", width=0.6)
    for w in range(400, 750, 2):
        quad(c, at(w), y0, at(w + 2) + 0.01, y1, fill="#" + "".join(f"{round(255 * v):02X}" for v in rgb(w + 1)), layer=BACK)
    quad(c, at(400), y0, at(750), y1, colour="ink", width=0.6)
    for a, b, words in ((290, 320, r"\textbf{UVB}"), (320, 400, r"\textbf{UVA}")):
        say(c, 0.5 * (at(a) + at(b)), 1.9, words)
    for w in (290, 320, 400, 500, 600, 700):
        c.segment((at(w), y0), (at(w), y0 - 0.12), width=0.8)
        c.text((at(w), y0 - 0.38), str(w), size="footnotesize")
    say(c, 6.7, 0.45, "wavelength in nm")
    say(c, 0.5 * (at(290) + at(400)), 2.85, "you cannot see it")
    say(c, 0.5 * (at(400) + at(750)), 2.85, "you see it as colours")
    c.arrow((8.4, 3.75), (at(290), 3.75), color="ink", width=1.6)
    say(c, 8.65, 3.75, "shorter wave, more energy", pos="right")
