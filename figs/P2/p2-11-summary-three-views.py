"""P2, Chapter 11, fig:ele-summary-three-views. The coins of the opening again, now with all that the chapter found."""

import math

from _p2_11 import COPPER, ZINC, electron, plate

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el

CARD = "#CDB98F"
RED = "#C8102E"


@figure("p2-11-summary-three-views", size=(FULL, 3.1), kind="three-views",
        alt="Three pictures. What you see: a stack of coins and wet cards, and a red lamp that is lit. What the particles do in "
            "one layer: a zinc atom goes into the wet card as an ion, its two electrons take the wire to the copper face, and "
            "there two hydrogen ions take them and become a hydrogen molecule. What the symbols say: the two halves, their "
            "sum, the voltage by the equation of Nernst, and the voltage zero when the quotient is equal to K.")
def summary(c):
    for x, words in ((2.0, "what you see"), (6.95, "what the particles do"), (11.85, "what the symbols say")):
        c.text((x, 5.0), words)
    # the stack and the lamp
    x, w, y = 2.3, 1.7, 0.2
    for k in range(5):
        plate(c, x, y, x + w, y + 0.08, COPPER, width=0.3)
        plate(c, x, y + 0.08, x + w, y + 0.24, ZINC, width=0.3)
        y += 0.24
        if k < 4:
            plate(c, x + 0.07, y, x + w - 0.07, y + 0.18, CARD, width=0.3)
            y += 0.18
    plate(c, x, y, x + w, y + 0.08, COPPER, width=0.3)
    top = y + 0.08
    lx, ly = 0.95, 3.1
    for r, k in ((0.95, 0.9), (0.66, 0.78)):
        c.circle((lx, ly + 0.35), r, color=None, fill=tint(RED, k), layer=BACK)
    dome = [(lx + 0.3 * math.cos(math.radians(a)), ly + 0.45 + 0.3 * math.sin(math.radians(a))) for a in range(0, 181, 6)]
    c.path([(lx - 0.3, ly), (lx + 0.3, ly), *dome], closed=True, width=0.7, fill=tint(RED, 0.25))
    plate(c, lx - 0.38, ly - 0.1, lx + 0.38, ly + 0.02, RED, 0.25, width=0.6)
    c.path([(lx + 0.15, ly - 0.1), (lx + 0.15, top + 0.04), (x + 0.6, top + 0.04)], width=0.9)
    c.path([(lx - 0.15, ly - 0.1), (lx - 0.15, 0.24), (x, 0.24)], width=0.9)
    # one layer: zinc below, the wet card, copper above
    a, b = 4.9, 8.2
    for y0, y1, colour, k in ((0.2, 1.05, ZINC, 0.55), (1.05, 3.35, CARD, 0.72), (3.35, 4.1, COPPER, 0.55)):
        c.path([(a, y0), (b, y0), (b, y1), (a, y1)], closed=True, color=None, fill=tint(colour, k), layer=BACK)
    for y0, y1 in ((0.2, 1.05), (3.35, 4.1)):
        c.path([(a, y0), (b, y0), (b, y1), (a, y1)], closed=True, width=0.8)
    for q in (0.4, 1.15, 1.9):
        el.atom(c, (a + q, 0.62), "Zn", r=0.32)
    el.atom(c, (a + 0.75, 1.95), "Zn", r=0.36, charge=2)
    c.arrow((a + 0.75, 0.98), (a + 0.75, 1.52), color="muted", dash="dashed")
    for q in (1.6, 2.3):
        el.atom(c, (a + q, 2.1), "H", r=0.27, charge=1)
        c.arrow((a + q, 2.42), (a + q + (0.12 if q < 2 else -0.12), 2.75), color="muted", dash="dashed")
    el.atom(c, (a + 1.76, 3.05), "H", r=0.22)
    el.atom(c, (a + 2.14, 3.05), "H", r=0.22)
    c.text((a + 0.35, 3.72), "copper", pos="right", gap=0)
    c.text((a + 2.3, 0.62), "zinc", pos="right", gap=0)
    c.path([(b, 0.62), (b + 0.65, 0.62), (b + 0.65, 3.72), (b + 0.05, 3.72)], width=1.0, arrow="->")
    for y in (1.75, 2.5):
        electron(c, (b + 0.65, y), 0.16)
    # the symbols
    X = 9.75
    for y, words in ((4.2, "\\mathrm{Zn \\to Zn^{2+} + 2\\,e^-}"), (3.55, "\\mathrm{2\\,H^+ + 2\\,e^- \\to H_2}"),
                     (2.75, "\\mathrm{Zn + 2\\,H^+ \\to Zn^{2+} + H_2}"),
                     (1.6, "E = E^\\circ - \\frac{RT}{zF}\\,\\ln\\,Q_\\mathrm{r}"),
                     (0.6, "Q_\\mathrm{r} = K:\\quad E = 0")):
        c.label((X, y), words, pos="right", gap=0)
    c.segment((X, 3.15), (X + 4.1, 3.15), color="muted", width=0.6)
