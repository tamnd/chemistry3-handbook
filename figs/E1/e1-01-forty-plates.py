"""E1, Chapter 1, fig:soa-forty-plates. One drop of dish soap, and the forty plates that its surfactant could cover."""

from _e1 import page, surfactant
from _e1_01 import STRUT, bead

from chb.figlib import FILL, FULL, figure

PLATES = round(0.01 * 6.022e23 / 306.47 * 0.20e-18 / 0.10)     # a hundredth of a gram, 0.20 nm² each, 0.10 m² a plate
ACROSS = 10
assert PLATES == 39                                           # 3.93 m² without rounding; the text rounds to 4.0 m² and to forty


@figure("e1-01-forty-plates", size=(FULL, 1.9), kind="drawing",
        alt="On the left one drop. An arrow leads from it to forty plates in four rows of ten. Under them a row of soap molecules stands side by side, with "
            "the words one molecule thick.")
def forty_plates(c):
    page(c, FULL, 1.9)
    bead(c, (1.2, 2.95), 0.3)
    c.text((1.2, 2.2), STRUT + "one drop")
    c.text((1.2, 1.75), STRUT + "0.01 g inside", color="mutedtext")
    c.arrow((2.1, 2.95), (3.2, 2.95), width=1.3)
    for k in range(4 * ACROSS):
        p = (3.95 + 0.97 * (k % ACROSS), 4.3 - 0.93 * (k // ACROSS))
        c.circle(p, 0.41, color="ink", width=0.8, fill="#F1F5F9", layer=FILL)
        c.circle(p, 0.28, color="muted", width=0.6, fill="white", layer=FILL)
    c.text((5.6, 0.45), STRUT + "forty plates, both sides,")
    c.text((9.0, 0.45), STRUT + "one molecule thick:")
    for j in range(6):
        surfactant(c, (10.95 + 0.36 * j, 0.25), 90, length=0.45, r=0.13)
