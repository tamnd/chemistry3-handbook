"""S13, Chapter 8, fig:men-try-it-on-selenium. Selenium covered, its four neighbours, their mean, and the card turned over."""

from _s13 import page
from _s13_08 import FAMILY, slip

from chb.figlib import FULL, figure

# The masses with which Mendeleev computed (mendeleev1897).
AROUND = (("S", 32, 0, 1), ("As", 75, -1, 0), ("Br", 80, 1, 0), ("Te", 125, 0, -1))
MEAN = sum(m for _, m, _, _ in AROUND) / 4
assert MEAN == 78


@figure("s13-08-try-it-on-selenium", size=(FULL, 2.3), kind="drawing",
        alt="Left, a covered card with a question mark between four cards: sulfur 32 above, tellurium 125 below, arsenic 75 on the left and bromine 80 "
            "on the right. Four arrows point to the covered card. In the middle, the mean of the four is 78. Right, the card is turned over: "
            "selenium, 79.")
def try_it(c):
    page(c, FULL, 2.3)
    w, h, x, y = 1.25, 1.35, 3.1, 2.9
    for s, m, i, j in AROUND:
        slip(c, x + 2.0 * i - w / 2, y + 1.95 * j - h / 2, s, top=str(m), w=w, h=h, family=FAMILY[s])
        c.arrow((x + i * (2.0 - w / 2 - 0.06), y + j * (1.95 - h / 2 - 0.06)), (x + i * (w / 2 + 0.06), y + j * (h / 2 + 0.06)), color="ink", width=1.1)
    slip(c, x - w / 2, y - h / 2, "?", w=w, h=h, dash="dashed")
    c.arrow((6.0, y), (7.0, y), color="ink", width=1.6)
    c.text((8.4, y + 0.55), "the mean of the four", size="footnotesize")
    c.label((8.4, y - 0.05), "78", pos="center", size="large")
    c.arrow((9.8, y), (10.8, y), color="ink", width=1.6)
    slip(c, 11.2, y - h / 2, "Se", top="79", w=w, h=h, family=FAMILY["Se"], width=1.6)
    c.text((11.2 + w / 2, y + 1.05), "turned over", size="footnotesize")
