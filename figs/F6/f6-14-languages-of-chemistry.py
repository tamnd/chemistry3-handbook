"""F6, Chapter 14, fig:wim-languages. The languages in which we read the sources of Chapters 1 to 13."""

from collections import Counter

from _f6_14 import FULL, INK, SOURCE, bar, figure, page, sources, tint


@figure("f6-14-languages-of-chemistry", size=(FULL, 1.45), aspect="auto", kind="graph",
        alt="Bars of languages. English 352, French 18, German 11, Chinese 5, Italian 3, and seven other languages with one source each.")
def languages(c):
    page(c, FULL, 1.45)
    n = Counter(r["language"] for r in sources())
    ones = [w for w, k in n.items() if k == 1]
    lines = [(w, k, "") for w, k in n.most_common() if k > 1] + [(f"{len(ones)} others", len(ones), "  (one source each)")]
    for k, (w, m, more) in enumerate(lines):
        bar(c, 2.0, 3.4 - 0.58 * k, 0.029 * m, 0.34, SOURCE if k == 0 else tint(INK, 0.45), w.capitalize() if k < 5 else w, str(m) + more)
