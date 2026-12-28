"""B3, Chapter 2, fig:dhm-summary. The data sheet of the material in four boxes."""

from _b3 import DNA, PHOSPHORUS, RIGHT, page
from _b3_01 import panel, words
from _b3_02 import WET, fitted, ion, minus_line, plates, seen, walk
from chb.figlib import FULL, figure


@figure("b3-02-summary-material", size=(FULL, 2.4), aspect="auto", kind="drawing",
        alt="Four boxes. Hold: three plates on each other. Choose: A and T with teeth that fit. Shield: two lines of minus signs with plus ions outside. Bend: a thread that is straight for 50 nanometres and curls beyond.")
def material(c):
    page(c, FULL, 2.4)
    boxes = ((DNA, "hold", "the faces of", "the plates"), (WET, "choose", "the edges", "in a plate"), (PHOSPHORUS, "shield", "the ions in", "the water"), (RIGHT, "bend", "a rod up to 50 nm,", "a curl beyond"))
    for k, (ink, title, *text) in enumerate(boxes):
        x = 0.1 + 3.34 * k
        panel(c, x, 0.15, x + 3.22, 5.95, ink, 0.97)
        words(c, x + 1.61, 5.5, rf"\textbf{{{title}}}", colour=ink)
        for j, t in enumerate(text):
            words(c, x + 1.61, 1.15 - 0.45 * j, t)
    plates(c, seen((1.71, 3.35), 0.2, 20, 14, 3.32), 3, chain=False)
    fitted(c, 5.05, 2.0, "A", "T", 2.0)
    for y in (2.95, 3.85):
        minus_line(c, 7.05, 9.75, y, 0.3)
    for x, y in ((7.3, 4.3), (7.95, 4.5), (8.55, 4.25), (9.3, 4.45), (7.5, 2.45), (8.2, 2.3), (8.9, 2.5), (9.5, 2.25)):
        ion(c, x, y, "+")
    way = walk(300, 50, 2, 21)
    a, b = way.min(axis=0), way.max(axis=0)
    s = min(2.6 / (b - a)[0], 2.9 / (b - a)[1])
    c.path([(11.73 + s * (p[0] - (a + b)[0] / 2), 3.4 + s * (p[1] - (a + b)[1] / 2)) for p in way], color=DNA, width=1.8)
