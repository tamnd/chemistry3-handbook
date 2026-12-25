"""F7, Chapter 14, fig:flx-million. The number of forms of some molecules on a ruler of powers of ten."""

import math

from _f7_14 import TURN, formula, page, words

from chb.figlib import FULL, figure

LIST = (("NH3", math.factorial(3) // 3, "ammonia", 1), ("PF5", math.factorial(5) // 6, "5 atoms", -1), ("SF6", math.factorial(6) // 24, "6 atoms", 1),
        ("IF7", math.factorial(7) // 10, "7 atoms", -1), ("C10H10", math.factorial(10) // 3, "bullvalene", 1))


@figure("f7-14-million-forms", size=(FULL, 2.7), kind="graph",
        alt="A ruler from 1 to 10 million in powers of ten. Marked are ammonia with 2 forms, phosphorus pentafluoride with 20, sulfur hexafluoride with six numbered atoms with 30, iodine heptafluoride with 504 and bullvalene with 1,209,600.")
def million(c):
    page(c, FULL, 2.7)
    x, y = lambda v: 0.6 + 1.72 * math.log10(v), 3.4
    assert [n for _, n, _, _ in LIST] == [2, 20, 30, 504, 1209600]
    c.arrow((0.4, y), (13.2, y), width=1.4)
    for k in range(8):
        c.segment((x(10 ** k), y - 0.13), (x(10 ** k), y + 0.13), width=1.0)
        if k not in (1,):
            c.label((x(10 ** k), y - 0.42), f"10^{{{k}}}" if k else "1", pos="center", size="small")
    c.label((x(10) - 0.12, y - 0.42), "10", pos="center", size="small")
    for name, n, word, s in LIST:
        c.segment((x(n), y), (x(n), y + 1.05 * s), color=TURN, width=1.5)
        c.circle((x(n), y), 0.14, fill=TURN, color=TURN)
        m = (max(x(n), 1.2), y + (1.95 if s > 0 else -1.95))
        words(c, (m[0], m[1] + 0.47), (f"{n:,}",), color=TURN)
        c.label(m, formula(name), pos="center")
        words(c, (m[0], m[1] - 0.47), (word,), color="mutedtext")
