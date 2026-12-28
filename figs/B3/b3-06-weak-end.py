"""B3, Chapter 6, fig:trx-weak-end. The sixteen steps of a helix of RNA and DNA at 37 degrees and 0.1 mol/L of salt, from Banerjee and colleagues 2020, in kJ/mol."""

from _b3 import EDGE, WRONG, page, tint
from _b3_01 import plot, words
from _b3_06 import RNA, STEPS
from chb.figlib import FULL, figure


@figure("b3-06-weak-end", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Sixteen bars, sorted by height. The highest is GG with 9.6 kilojoule per mole, then GC with 8.4. AU and CU have 1.7. The last bar, UU, goes below the zero line, to minus 0.8.")
def weak_end(c):
    page(c, FULL, 2.6)
    order = sorted(STEPS, key=lambda s: (STEPS[s], s))
    if [round(-4.184 * STEPS[s], 1) for s in ("GG", "AU", "UU")] != [9.6, 1.7, -0.8]:
        raise ValueError("the text has other numbers")
    at = plot(c, 1.2, 1.1, 12.1, 4.7, (0, 16), (-2, 11), (), (-2, 0, 2, 4, 6, 8, 10), "", "what a step holds, in kJ/mol", ywords=["−2", "0", "2", "4", "6", "8", "10"])
    c.segment(at(0, 0), at(16, 0), color=EDGE, width=1.0)
    for k, s in enumerate(order):
        v = -4.184 * STEPS[s]
        ink = WRONG if v < 0 else RNA
        (x0, y0), (x1, y1) = at(k + 0.2, min(0, v)), at(k + 0.8, max(0, v))
        c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(ink, 0.45), color=ink, width=0.9)
        words(c, *at(k + 0.5, max(0, v)), f"{v:.1f}".replace("-", "−"), "above", size="scriptsize", gap=1)
        words(c, at(k + 0.5, 0)[0], 0.72, s, colour=ink)
