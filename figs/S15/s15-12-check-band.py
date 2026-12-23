"""S15, Chapter 12, fig:sig-check-band. A prediction and the three results A, B and C."""

from _s15 import STRUT, page
from _s15_12 import SAID, SEEN, band

from chb.figlib import figure


@figure("s15-12-check-band", size=(5.0, 1.6), kind="graph",
        alt=("A band called prediction on top. Under it the band A, which lies partly under the prediction. The band B lies left of it and "
             "does not reach it. The band C is about eight times as wide as A and holds the whole prediction."))
def draw(c):
    page(c, 5.0, 1.6)
    p, q = 6.6, 7.8
    for v in (p, q):
        c.segment((v, 0.3), (v, 3.5), color=SAID, width=0.6, dash="dashed")
    for y, x0, x1, words, colour in ((3.5, p, q, "prediction", SAID), (2.5, 7.3, 8.5, "A", SEEN), (1.6, 4.3, 5.3, "B", SEEN), (0.7, 2.7, 12.1, "C", SEEN)):
        c.text((0.3, y), STRUT + words, pos="right")
        band(c, x0, x1, y, colour, 0.46, (x0 + x1) / 2)
