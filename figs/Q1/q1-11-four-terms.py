"""Q1, Chapter 11, fig:pic-four-terms. The product of two sums: two covalent and two ionic terms."""

from _q1_11 import FULL, GREY, SQUARE, figure, molecule, page, text

H = 3.0


@figure("q1-11-four-terms", size=(FULL, H), kind="drawing",
        alt="Four small pictures of two atoms A and B, each with the number 1 in front. Upper row, covalent: electron 1 at A and electron 2 at B, and the other way round. Lower row, ionic: both electrons at A, and both at B, with a minus sign at the atom that has both and a plus sign at the empty one.")
def terms(c):
    page(c, FULL, H)
    rows = ((5.35, "covalent", (((1,), (2,), r"$\mathrm{A}(1)\,\mathrm{B}(2)$"), ((2,), (1,), r"$\mathrm{B}(1)\,\mathrm{A}(2)$"))),
            (1.95, "ionic", (((1, 2), (), r"$\mathrm{A}(1)\,\mathrm{A}(2)$"), ((), (1, 2), r"$\mathrm{B}(1)\,\mathrm{B}(2)$"))))
    for y, name, both in rows:
        text(c, 0.15, y + 0.1, name, pos="right", size="small", gap=0)
        for x, (left, right, formula) in zip((5.0, 10.7), both, strict=True):
            text(c, x - 2.35, y, r"$1\;\times$", size="normalsize")
            molecule(c, x, y, 1.75, 0.8, left, right)
            text(c, x, y + 1.25, formula, size="small", gap=0)
            for t, who in ((-1, left), (1, right)):
                if len(who) != 1:
                    text(c, x + t * 1.62, y + 0.72, r"$-$" if who else r"$+$", SQUARE, size="normalsize", gap=0)
        text(c, 7.65, y, r"$+$", size="normalsize")
    c.segment((0.15, 3.72), (13.3, 3.72), color=GREY, width=0.5, dash="dashed")
