"""B3, Chapter 8, fig:cdn-dialects. Three blocks of the square in the usual code and in the mitochondria of vertebrates. The four words that differ are from the page wikipediamitocode2026."""

from _b3 import page
from _b3_01 import words
from _b3_08 import CODE, block
from chb.figlib import FULL, figure

OTHER = {"AGA": "*", "AGG": "*", "AUA": "M", "UGA": "W"}


@figure("b3-08-other-dialects", size=(FULL, 2.1), aspect="auto", kind="drawing",
        alt="Three blocks, each in two forms. Usual: UGA is stop, AUA is isoleucine, AGA and AGG are arginine. In the mitochondria of vertebrates UGA is tryptophan, AUA is methionine, AGA and AGG are stop words. The four words have a frame.")
def dialects(c):
    page(c, FULL, 2.1)
    code = {**CODE, **OTHER}
    for k, two in enumerate(("UG", "AU", "AG")):
        x, w = 0.3 + 4.55 * k, 1.75
        hot = [t for t in OTHER if t[:2] == two]
        block(c, x, 4.35, two, w, 0.75, hot, each=True)
        c.arrow((x + w + 0.08, 2.85), (x + w + 0.42, 2.85), color="ink", width=1.2)
        block(c, x + w + 0.5, 4.35, two, w, 0.75, hot, code=code, each=True)
        words(c, x + w / 2, 4.85, "usual")
        words(c, x + 1.5 * w + 0.5, 4.85, "mitochondria")
        words(c, x + w + 0.25, 0.7, ("a stop word less", "Met has a second word", "two new stop words")[k])
