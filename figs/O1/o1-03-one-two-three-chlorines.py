"""O1, Chapter 3, fig:whe-one-two-three. Four acids with zero to three chlorine atoms: the value, and the factor to ethanoic acid."""

import math

from _o1_03 import POOR, bar, page, pka, words

from chb.figlib import FULL, figure

ROWS = [(r"$\mathrm{CH_3COOH}$", "ethanoic acid", "1"), (r"$\mathrm{CH_2ClCOOH}$", "chloroethanoic acid", "78"),
        (r"$\mathrm{CHCl_2COOH}$", "dichloroethanoic acid", "2600"), (r"$\mathrm{CCl_3COOH}$", "trichloroethanoic acid", "18\\,000")]
VALUE = [pka(name) for _, name, _ in ROWS]
FACTOR = [10 ** (round(VALUE[0], 2) - round(v, 2)) for v in VALUE]
assert all(abs(math.log10(f / float(t.replace("\\,", "")))) < 0.01 for f, (_, _, t) in zip(FACTOR, ROWS, strict=True)), FACTOR


@figure("o1-03-one-two-three-chlorines", size=(FULL, 2.15), kind="graph",
        alt="Four rows, each with a formula and two bars. The pKa is 4.76 for CH3COOH, 2.87 for CH2ClCOOH, 1.35 for CHCl2COOH and 0.51 for CCl3COOH. The "
            "factor of the strength is 1, 78, 2600 and 18000, on a scale where each step is a factor of ten.")
def chlorines(c):
    page(c, FULL, 2.15)
    x1, x2, one, ten = 3.1, 8.2, 0.72, 0.78
    words(c, x1, 5.05, r"$\mathrm{p}K_\mathrm{a}$", "mutedtext", "right")
    words(c, x2, 5.05, "times as strong as ethanoic acid", "mutedtext", "right")
    for k, ((formula, _, t), v, f) in enumerate(zip(ROWS, VALUE, FACTOR, strict=True)):
        y = 4.3 - 0.95 * k
        words(c, x1 - 0.25, y, formula, "ink", "left")
        bar(c, x1, x1 + one * v, y, 0.5, "#64748B")
        words(c, x1 + one * v + 0.15, y, f"{v:.2f}", "ink", "right")
        end = x2 + ten * math.log10(f)
        if f > 1:
            bar(c, x2, end, y, 0.5, POOR)
        words(c, end + 0.15, y, t, "ink", "right")
    for x in (x1, x2):
        c.segment((x, 1.0), (x, 4.7), color="ink", width=0.9)
    for k in range(6):
        c.segment((x2 + ten * k, 1.0), (x2 + ten * k, 0.9), color="ink", width=0.7)
        words(c, x2 + ten * k, 0.55, f"$10^{k}$" if k else "$1$", "mutedtext")
    c.segment((x2, 1.0), (x2 + 5 * ten, 1.0), color="ink", width=0.7)
