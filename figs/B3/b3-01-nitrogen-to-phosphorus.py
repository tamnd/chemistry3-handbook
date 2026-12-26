"""B3, Chapter 1, fig:tfp-ratio. Nitrogen to phosphorus in mixtures of DNA with 40 percent G and C and protein. Computed."""

from _b3 import DNA, page
from _b3_01 import words
from _b3_01_ratio import frame, ratio
from chb.figlib import FULL, figure


@figure("b3-01-nitrogen-to-phosphorus", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="A line that rises from 1.67 for pure DNA through 1.69 at one percent of protein, 1.76 at five percent and 1.85 at ten percent to 2.07 at twenty percent.")
def nitrogen_to_phosphorus(c):
    page(c, FULL, 2.55)
    at = frame(c, 4.55)
    for w, d in ((0, 0.42), (1, 0.62), (5, 0.5), (10, 0.5), (20, 0)):
        p = at(w, ratio(w / 100))
        c.circle(p, 0.1, fill=DNA, color="white", width=0.8)
        if w == 20:
            words(c, p[0] - 0.25, p[1], f"{ratio(0.2):.2f}", "left")
        else:
            words(c, p[0] + (0.12 if w else 0.1), p[1] - 0.24 if w else p[1] - 0.2, f"{ratio(w / 100):.2f}", "right")
