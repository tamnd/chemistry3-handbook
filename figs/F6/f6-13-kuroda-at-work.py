"""F6, Chapter 13, fig:nmt-kuroda. Chika Kuroda in a laboratory, a photograph of 1937."""

from _f6_13 import FULL, figure

from chb.figlib import photo

COLOURS = "real"
KURODA = photo.read("photos/chika-kuroda-1937")
WIDTH = 0.6 * FULL


@figure("f6-13-kuroda-at-work", size=(WIDTH, WIDTH * 0.985), aspect="auto", kind="photograph",
        alt="An old photograph in brown tones. A woman with short dark hair in a dark laboratory coat stands between two tables full of glass and bottles, with a small tube in her hand. Behind her are shelves with flasks and a window.")
def kuroda(c):
    photo.show(c, KURODA, width=2.5 * WIDTH, bar=False, credit=False)
