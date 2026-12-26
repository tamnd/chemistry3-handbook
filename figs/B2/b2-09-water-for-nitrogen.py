"""B2, Chapter 9: water for nitrogen."""

import math

from _b2_09 import GREY, INK, NITROGEN, OXYGEN, SECOND, page, tint, words
from chb.figlib import FULL, figure


@figure("b2-09-water-for-nitrogen", size=(FULL, 2.5), aspect="auto", kind="graph",
        alt="Bars on a scale from 10 to 1000 millilitres of water for one gram of nitrogen, in steps of ten. Ammonia needs about "
            "500 by a rule. Urea needs about 50 by a rule. The urine of cows has 46 to 147, computed from measurements. Uric acid "
            "has no bar, because it leaves as a solid.")
def water_for_nitrogen(c):
    page(c, FULL, 2.5)
    q = lambda v: 3.6 + 4.4 * (math.log10(v) - 1)
    for k, (t, a, b, ink, s) in enumerate((("ammonia", 10, 500, OXYGEN, "about 500, a rule"), ("urea", 10, 50, NITROGEN, "about 50, a rule"), ("urine of cows", 46.3, 147, SECOND, "46 to 147, from measurements"))):
        y = 4.9 - 0.95 * k
        c.polygon([(q(a), y), (q(b), y), (q(b), y + 0.6), (q(a), y + 0.6)], fill=tint(ink, 0.65), color=ink, width=1.0)
        words(c, 3.4, y + 0.3, t, pos="left")
        words(c, q(b) - 0.15 if k == 0 else q(b) + 0.15, y + 0.3, s, ink if k else "ink", "left" if k == 0 else "right")
    words(c, 3.4, 2.35, "uric acid", pos="left")
    words(c, 3.75, 2.35, "no bar: it leaves as a solid", GREY, "right")
    c.segment((q(10), 1.75), (q(1000), 1.75), color=INK, width=0.9)
    for d in (10, 100):
        for m in range(1, 10):
            c.segment((q(d * m), 1.75), (q(d * m), 1.65 if m == 1 else 1.69), color=INK, width=0.8)
    for v in (10, 100, 1000):
        c.segment((q(v), 1.75), (q(v), 1.6), color=INK, width=0.9)
        words(c, q(v), 1.3, f"{v:,}")
    words(c, q(100), 0.7, "millilitres of water for one gram of nitrogen")
