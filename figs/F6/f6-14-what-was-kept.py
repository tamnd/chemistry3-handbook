"""F6, Chapter 14, fig:wim-kept. The sources of Chapters 1 to 13 by the year in which they came out."""

from _f6_14 import FULL, INK, SLIP, bar, figure, page, sources, tint

SPANS = (("before 1800", -9999, 1799), ("1800 to 1899", 1800, 1899), ("1900 to 1945", 1900, 1945), ("after 1945", 1946, 9999))


@figure("f6-14-what-was-kept", size=(FULL, 1.05), aspect="auto", kind="graph",
        alt="Four bars. Sources from before 1800: 21. From 1800 to 1899: 56. From 1900 to 1945: 62. After 1945: 257.")
def kept(c):
    page(c, FULL, 1.05)
    years = [9999 if r["year"] == "after 1945" else int(r["year"]) for r in sources()]
    for k, (words, a, b) in enumerate(SPANS):
        n = sum(a <= y <= b for y in years)
        bar(c, 2.6, 2.3 - 0.6 * k, 0.038 * n, 0.36, tint(SLIP, 0.3) if k == 3 else tint(INK, 0.6), words, str(n))
