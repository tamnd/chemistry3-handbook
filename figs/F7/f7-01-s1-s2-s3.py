"""F7, Chapter 1, fig:kal-sn-table. The improper turns of the orders 1, 2, 3, 4 and 6: eyes from the top, what sits on the axis, a molecule."""

from _f7 import IMPROPER, INVERSION, MIRROR, TURN, mark, page
from _f7_01 import DARK, polar

from chb.figlib import FULL, figure

ROWS = ((1, r"\sigma", r"\sigma", r"\mathrm{H_2O}", MIRROR), (2, "i", "i", r"\mathrm{SF_6}", INVERSION), (3, "", r"C_3,\;\sigma", r"\mathrm{BF_3}", IMPROPER),
        (4, "", "C_2", r"\mathrm{CH_4}", IMPROPER), (6, "", r"C_3,\;i", r"\mathrm{C_2H_6}", IMPROPER))


def places(n):
    """The places that S_n makes from one point over the paper: pairs (number of steps of 360/n, +1 over or -1 under)."""
    out, k = set(), 0
    while (k % n, 1 if k % 2 == 0 else -1) not in out:
        out.add((k % n, 1 if k % 2 == 0 else -1))
        k += 1
    return out


@figure("f7-01-s1-s2-s3", size=(FULL, 2.7), kind="drawing",
        alt="Five rounds from the top, for the improper turns of order 1, 2, 3, 4 and 6. Filled points lie over the paper and open rings under it. Order 1: a point with its ring. Order 2: a point and a ring opposite. Order 3: three points, each with a ring. Order 4: two points and two rings in turn. Order 6: three points and three rings in turn. Under them stand what else is on the axis and one molecule.")
def orders(c):
    page(c, FULL, 2.7)
    for y, words in ((1.45, "on the axis"), (0.5, "for example")):
        c.text((0.15, y), words, pos="right", gap=0, size="footnotesize", tick=True)
    for k, (n, same, on, molecule, color) in enumerate(ROWS):
        at, r = (2.95 + 2.28 * k, 4.0), 0.85
        both = n % 2 == 1
        c.circle(at, r, color=MIRROR if both else "muted", width=1.5 if both else 0.7, dash="solid" if both else "dashed")
        got = places(n)
        assert len(got) == (2 * n if both else n)
        for step, up in got:
            p = polar(r, 90 + 360 * step / n, at)
            if up < 0:
                c.circle(p, 0.21, color=DARK, width=1.3, fill=None if both else "white")
        for step, up in got:
            if up > 0:
                c.circle(polar(r, 90 + 360 * step / n, at), 0.12, color=None, fill=DARK)
        if n > 2:
            mark(c, at, n, 0.22, improper=True)
        elif n == 2:
            mark(c, at, 1, 0.28)
        c.label((at[0], 6.0), f"S_{n}" + (f" = {same}" if same else ""), pos="center", color=color)
        c.label((at[0], 1.45), on, pos="center", color={1: MIRROR, 2: INVERSION}.get(n, TURN if n == 4 else "ink"))
        c.label((at[0], 0.5), molecule, pos="center")
    c.segment((0.15, 0.98), (13.3, 0.98), color="light", width=0.7)
    c.segment((0.15, 1.95), (13.3, 1.95), color="light", width=0.7)
