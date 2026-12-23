"""S15, Chapter 12, fig:sig-misconception-more-digits. A pencil between a right ruler and a ruler that was printed too short."""

from _s15 import MARK, STRUT, page
from _s15_12 import SAID

from chb.figlib import FULL, figure, tint

CM, SHORT = 0.86, 0.95                              # one centimetre of the right ruler on the page, and the fault of the other one
assert f"{12 / SHORT:.1f}" == "12.6"


@figure("s15-12-misconception-more-digits", size=(FULL, 1.75), kind="drawing",
        alt=("A pencil between two rulers. The upper ruler has a mark at each centimetre, and the pencil ends at 12. The lower ruler was "
             "printed too short and has ten small marks in each centimetre. On it the same pencil ends at 12.6."))
def draw(c):
    page(c, FULL, 1.75)
    left, end = 0.6, 0.6 + 12 * CM
    c.path([(left, 2.0), (end - 0.7, 2.0), (end, 2.25), (end - 0.7, 2.5), (left, 2.5)], closed=True, width=0.9, fill=tint(SAID, 0.6))
    c.path([(end - 0.2, 2.18), (end, 2.25), (end - 0.2, 2.32)], closed=True, width=0.6, fill="ink")
    c.segment((end, 1.2), (end, 3.3), color=MARK, width=0.8, dash="dashed")
    c.path([(left, 2.7), (left + 13.4 * CM, 2.7), (left + 13.4 * CM, 3.7), (left, 3.7)], closed=True, width=0.9)
    c.path([(left, 0.8), (left + 13.4 * CM, 0.8), (left + 13.4 * CM, 1.8), (left, 1.8)], closed=True, width=0.9)
    for k in range(1, 14):
        c.segment((left + k * CM, 2.7), (left + k * CM, 2.98), width=0.9)
        c.text((left + k * CM, 3.3), STRUT + str(k))
        c.text((left + k * CM * SHORT, 1.2), STRUT + str(k))
    for k in range(1, 140):
        x = left + k * CM * SHORT / 10
        c.segment((x, 1.8), (x, 1.8 - (0.28 if k % 10 == 0 else 0.13)), width=0.9 if k % 10 == 0 else 0.35)
    c.text((left, 4.1), STRUT + "right, with a mark at each centimetre: 12 cm", pos="right")
    c.text((left, 0.4), STRUT + "printed too short, with a mark at each millimetre: 12.6 cm", pos="right")
