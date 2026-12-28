"""B3, Chapter 12, fig:pcr-problem-bands. Copies from three glasses, sorted by length. Invented for this page; the distance falls with the logarithm of the length."""

import math

from _b3 import EDGE, GREY, note
from _b3_01 import words
from _b3_12 import page
from chb.figlib import FULL, figure


def down(pairs):
    """The way of a copy from the start, in centimetres."""
    return 1.0 + 3.7 * math.log(2000 / pairs) / math.log(2000 / 150)


@figure("b3-12-problem-two-bands", size=(FULL, 2.6), aspect="auto", kind="drawing",
        alt="A dark field with a ladder of known lengths and three lanes. Lane 1 has one bright band low down at 237 pairs. Lane 2 has one high up at 1024 pairs. Lane 3 has both bands, equally bright. An arrow at the side shows that short copies run farther.")
def two_bands(c):
    page(c, FULL, 2.6)
    x0, x1, top, low = 3.0, 11.0, 5.75, 0.45
    c.polygon([(x0, low), (x1, low), (x1, top), (x0, top)], fill="#0F172A", color=EDGE, width=1.0)
    lanes = [(4.0, (1500, 1000, 700, 500, 300, 200)), (5.9, (237,)), (7.8, (1024,)), (9.7, (237, 1024))]
    for k, (x, have) in enumerate(lanes):
        c.polygon([(x - 0.5, top - 0.42), (x + 0.5, top - 0.42), (x + 0.5, top - 0.24), (x - 0.5, top - 0.24)], fill="#1E293B", color="#94A3B8", width=0.6)
        words(c, x, 6.15, f"glass {k}" if k else "known lengths")
        for p in have:
            y = top - down(p)
            c.rounded_rect(x - 0.48, y - 0.07, x + 0.48, y + 0.07, 0.05, fill="#86EFAC" if k else "#6B9E7C", color=None)
            if not k:
                words(c, x0 - 0.15, y, str(p), "left")
    c.arrow((11.5, 5.2), (11.5, 1.2), color=GREY, width=1.2)
    words(c, 11.65, 4.3, "short ones", "right")
    words(c, 11.65, 3.88, "run farther", "right")
    note(c, 13.5, 0.2)
