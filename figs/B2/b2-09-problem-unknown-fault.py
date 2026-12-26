"""B2, Chapter 9: problem unknown fault."""

from _b2_09 import METAL, NITROGEN, WRONG, level, page
from chb.figlib import FULL, figure


@figure("b2-09-problem-unknown-fault", size=(FULL, 2.0), aspect="auto", kind="graph",
        alt="Four vessels with levels and a dashed line for the healthy level. Ornithine is a little below its line, citrulline is "
            "a little above, argininosuccinate is many times above, and arginine is far below.")
def problem_unknown_fault(c):
    page(c, FULL, 2.0)
    for k, (t, s) in enumerate((("ornithine", 0.17), ("citrulline", 0.34), ("argininosuccinate", 0.93), ("arginine", 0.05))):
        level(c, 1.0 + 3.1 * k, 1.0, 1.4, 3.6, s, WRONG if s > 0.5 else NITROGEN, t, 0.2)
        if k < 3:
            c.arrow((2.65 + 3.1 * k, 2.8), (3.85 + 3.1 * k, 2.8), color=METAL, width=1.2)
