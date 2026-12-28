"""T3, Chapter 6, fig:nrj-how-deep-light-goes. Light in a thin tube and in a wide vessel."""

from _t3 import BACK, GREY, page, words
from _t3_06 import rect
from chb.figlib import FULL, figure


@figure("t3-06-how-deep-light-goes", size=(FULL, 2.9), kind="apparatus",
        alt="Arrows of light come from the left. A tube of 1 cm is yellow through its whole width, and a tenth of the light leaves "
            "behind it. In a vessel of 10 cm the first centimetre is yellow, the second one pale, and the other eight are grey.")
def views(c):
    page(c, FULL, 2.9)
    one = 0.78
    def deep(x, cm, n):
        for i in range(n):
            d = min(cm, 2) * i / n
            rect(c, x + one * d, 1.75, x + one * (d + min(cm, 2) / n) + 0.005, 5.5, None, "#F5B400", 0.95 - 0.8 * 10 ** (-d / 2), 0, layer=BACK)
        if cm > 2:
            rect(c, x + one * 2, 1.75, x + one * cm, 5.5, None, GREY, 0.55, 0, layer=BACK)
        c.path([(x, 6.0), (x, 1.75), (x + one * cm, 1.75), (x + one * cm, 6.0)], color="ink", width=1.5)

    deep(1.9, 1, 12)
    deep(5.0, 10, 24)
    for y in (2.2, 3.2, 4.2, 5.2):
        c.arrow((0.6, y), (1.8, y), color="#B45309", width=1.8)
        c.arrow((3.8, y), (4.9, y), color="#B45309", width=1.8)
    c.arrow((2.75, 3.7), (3.35, 3.7), color="#B45309", width=0.6)
    words(c, 2.3, 1.35, "1 cm")
    for k in (0, 1, 2, 10):
        c.segment((5.0 + one * k, 1.75), (5.0 + one * k, 1.6), color="ink", width=0.9)
        words(c, 5.0 + one * k, 1.3, str(k) if k < 10 else "10 cm")
    words(c, 9.7, 3.7, "dark")
    words(c, 6.73, 0.6, "left of the light: 10 percent after 1 cm, 1 percent after 2 cm")
    words(c, 5.0 + one * 5, 6.4, "wide vessel")
    words(c, 2.3, 6.4, "tube")
