"""S13, Chapter 10, fig:tre-five-ions-ten-electrons. Five ions with ten electrons each: more plus, smaller. The last size is left to the reader."""

from _s13 import PROTON, page
from _s13_10 import ION, disc

from chb.figlib import FULL, figure

IONS = (("O", 8, "2-"), ("F", 9, "-"), ("Na", 11, "+"), ("Mg", 12, "2+"), ("Al", 13, "3+"))
assert [ION[s] for s, _, _ in IONS[:4]] == [140, 133, 99, 71]
assert [z - (int(q[0]) if len(q) > 1 else 1) * (1 if q[-1] == "+" else -1) for _, z, q in IONS] == [10] * 5


@figure("s13-10-five-ions-ten-electrons", size=(FULL, 1.75), kind="particles",
        alt="Five ions with ten electrons each, as discs to one scale. Oxide, 8 plus charges, 140 picometres. Fluoride, 9 plus, 133. Sodium, 11 plus, 99. Magnesium, 12 plus, 71. The ion of "
            "aluminium, 13 plus, has a question mark in a dashed ring and no size.")
def five(c):
    page(c, FULL, 1.75)
    for i, (s, z, q) in enumerate(IONS):
        x, y = 1.6 + 2.6 * i, 2.75
        if s in ION:
            disc(c, x, y, ION[s] * 0.0084, rf"\mathrm{{{s}}}^{{{q}}}", str(ION[s]))
        else:
            c.circle((x, y), 0.55, color="muted", width=0.9, dash="dashed")
            c.text((x, y), "?", size="large")
            c.label((x, y - 0.55), rf"\mathrm{{{s}}}^{{{q}}}", pos="below", gap=3)
        c.label((x, 1.0), rf"{z}+", pos="center", color=PROTON)
    c.text((6.75, 0.35), "Below each ion: the plus of its nucleus. Each ion has 10 electrons.", pos="center", size="footnotesize")
