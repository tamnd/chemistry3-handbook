"""B3, Chapter 3, fig:pkg-cut-pass-close. An enzyme of type I seen along one strand: it cuts the other strand, holds the end, lets the first one pass and closes the cut."""

from _b3 import DNA, PHOSPHORUS, PROTEIN, page, tint
from _b3_01 import panel, words
from chb.figlib import FULL, figure

PLACE = (1.0, 0.95, 0.0, -0.95)


@figure("b3-03-cut-pass-close", size=(FULL, 2.0), aspect="auto", kind="story",
        alt="Four frames. A blue strand runs across an enzyme, and an orange strand, seen from its end, lies above it. The blue strand is cut and one end hangs on the enzyme. The orange strand goes down through the gap. The blue strand is whole again, and the orange one lies below it.")
def cut_pass_close(c):
    page(c, FULL, 2.0)
    for k, text in enumerate(("1. both whole", "2. one is cut", "3. the other passes", "4. closed again")):
        x, y = 1.78 + 3.34 * k, 2.95
        panel(c, x - 1.6, 0.95, x + 1.6, 4.85)
        c.rounded_rect(x - 1.2, y - 1.55, x - 0.42, y + 1.55, 0.3, fill=tint(PROTEIN, 0.75), color=PROTEIN, width=1.1)
        c.rounded_rect(x + 0.42, y - 1.55, x + 1.2, y + 1.55, 0.3, fill=tint(PROTEIN, 0.75), color=PROTEIN, width=1.1)
        if k in (0, 3):
            c.segment((x - 1.45, y), (x + 1.45, y), color=DNA, width=3.4)
        else:
            c.segment((x - 1.45, y), (x - 0.45, y), color=DNA, width=3.4)
            c.segment((x + 0.45, y), (x + 1.45, y), color=DNA, width=3.4)
            c.circle((x - 0.45, y), 0.15, fill="#FACC15", color=PROTEIN, width=1.0)
        if k == 2:
            c.arrow((x, y + 0.95), (x, y + 0.27), color=PHOSPHORUS, width=1.1)
            c.arrow((x, y - 0.27), (x, y - 0.95), color=PHOSPHORUS, width=1.1)
        c.circle((x, y + PLACE[k]), 0.2, fill=PHOSPHORUS, color="white", width=0.8)
        words(c, x, 0.5, text)
