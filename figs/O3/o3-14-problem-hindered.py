"""O3, Chapter 14: problem hindered."""

from _o3_14 import rates
from _o3_14_draw import FULL, page, A, math, words, figure


@figure("o3-14-problem-hindered", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Rates on a scale of powers of ten, in units of a hundred-millionth per second. Cyclopentyl tosylate stands at "
            "158, endo-norbornyl tosylate at 8.28, the ester U at 0.860 and the ester V at 0.447.")
def problem_hindered(c):
    page(c, FULL, 2.7)
    k = rates()
    at = lambda v: 4.7 + (math.log10(v) + 1) / 4 * 7.8
    for e in range(-1, 4):
        c.segment((at(10.0**e), 1.35), (at(10.0**e), 6.4), color="muted", width=0.5)
        words(c, at(10.0**e), 1.0, f"{10.0**e:g}" if e < 3 else "1,000", "mutedtext")
    c.segment((at(0.1), 1.35), (at(1000), 1.35), color="ink", width=0.8)
    words(c, at(10), 0.42, "rate constant in $10^{-8}$ per second")
    for i, (n, say, t) in enumerate((("cyclopentyl", "cyclopentyl", "158"), ("endo-2-norbornyl", "$\\mathit{endo}$-norbornyl", "8.28"), ("endo-5.6-trimethylene-endo-2-norbornyl", "U, second ring inside", "0.860"),
                                 ("6.6-dimethyl-endo-2-norbornyl", "V, two methyl groups on C6", "0.447"))):
        y = 5.8 - 1.15 * i
        words(c, 0.1, y, say, pos="right")
        c.segment((at(0.1), y), (at(k[n]), y), color=A, width=1.0)
        c.circle((at(k[n]), y), 0.13, fill=A, color=A, width=0.6, layer=6)
        words(c, at(k[n]) + (0.28 if k[n] > 0.5 else 0.85), y, t, pos="right")
