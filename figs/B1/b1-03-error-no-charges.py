"""B1, Chapter 3, fig:ami-error. The formula of the poster, and what a count of a million molecules of glycine finds at pH 7."""

from _b1 import GROUPS, STRUT, WRONG, cross, page, tint
from _b1_03 import CUT, _go, bar, bond, write
from _b1_numbers import FREE, with_proton

from chb.figlib import FULL, figure


@figure("b1-03-error-no-charges", size=(FULL, 2.1), kind="structure",
        alt="Left, the formula H2N-CH2-COOH with a red cross and the words at pH 7. Right, a table with a count of one million molecules of glycine at "
            "pH 7: 998,343 have NH3+ and 1657 have NH2, 999,978 have COO- and 22 have COOH. Only about 5 have both NH2 and COOH.")
def draw(c):
    page(c, FULL, 2.1)
    acid, base = FREE["Gly"]
    n, a = 1e6 * (1 - with_proton(7, base)), 1e6 * with_proton(7, acid)
    assert round(n) == 1657 and round(a) == 22
    x, y = 2.55, 3.1
    c.label((x, y), r"\mathrm{C}", pos="center")
    for angle, word in ((180, "NH2"), (0, "COOH"), (90, "H"), (270, "H")):
        q = _go((x, y), angle, 0.78)
        bond(c, (x, y), q, 1, (CUT, CUT), "ink", 1.1)
        write(c, q, word, angle == 180)
    cross(c, 4.6, 4.45, 0.3, WRONG, 2.4)
    c.text((x, 0.9), STRUT + "at pH 7", color="mutedtext")
    x = 6.2
    bar(c, x, 0.45, 7.0, 4.5, "muted", tint("muted", 0.95), 0.6)
    c.text((x + 3.5, 4.55), STRUT + "in a million molecules of glycine", color="mutedtext")
    rows = ((3.75, "NH_3^+", 1e6 - n, "NH_2", n, "plus"), (2.75, "COO^-", 1e6 - a, "COOH", a, "minus"))
    for y, big, many, small, few, kind in rows:
        c.label((x + 0.3, y), rf"\mathrm{{{big}}}", pos="right", color=GROUPS[kind], gap=0)
        c.text((x + 3.15, y), STRUT + f"{round(many):,}", pos="left", gap=0)
        c.label((x + 4.0, y), rf"\mathrm{{{small}}}", pos="right", gap=0)
        c.text((x + 6.65, y), STRUT + f"{round(few)}", pos="left", gap=0)
    c.segment((x + 0.3, 2.1), (x + 6.7, 2.1), color="muted", width=0.7)
    c.text((x + 0.3, 1.5), STRUT + "with no charge at all", pos="right", gap=0)
    c.text((x + 6.65, 1.5), STRUT + "about 5", pos="left", gap=0)
