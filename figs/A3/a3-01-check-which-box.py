"""A3, Chapter 1, fig:ins-check-boxes. Five complaints for the check question; the answer is not in the picture."""

from _a3 import DISTURB, STRUT, page, tint
from chb.figlib import FULL, figure

WORDS = (("A", ("The lamp is old", "and gets weaker", "each day.")), ("B", ("Somebody has", "left a finger", "mark on the cup.")),
         ("C", ("The wheel", "stands at the", "wrong colour.")), ("D", ("Light from the", "window falls on", "the diode.")),
         ("E", ("The program", "rounds to one", "decimal.")))


@figure("a3-01-check-which-box", size=(FULL, 1.3), kind="drawing",
        alt="Five cards with a letter. A: the lamp is old and gets weaker each day. B: somebody has left a finger mark on the cup. C: the wheel stands at the "
            "wrong colour. D: light from the window falls on the diode. E: the program rounds to one decimal.")
def complaints(c):
    page(c, FULL, 1.3)
    w, gap = 2.52, 0.165
    for k, (letter, lines) in enumerate(WORDS):
        a = 0.1 + k * (w + gap)
        c.rounded_rect(a, 0.15, a + w, 3.1, 0.12, color=DISTURB, width=0.9, fill=tint(DISTURB, 0.93))
        c.text((a + w / 2, 2.6), STRUT + letter, color=DISTURB)
        for j, t in enumerate(lines):
            c.text((a + w / 2, 1.85 - 0.5 * j), STRUT + t)
