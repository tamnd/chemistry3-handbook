"""A2, Chapter 4, fig:frg-strike-out. Four suspects with the formula C4H10O, and single peaks of one of them."""

from _a2_04 import FULL, GREY, SINGLE, figure, mass, page, put, words

FOUR = ("butan-1-ol", "butan-2-ol", "2-methylpropan-1-ol", "2-methylpropan-2-ol")


@figure("a2-04-problem-four-alcohols", size=(FULL, 3.2), aspect="auto", kind="spectrum",
        alt="Above, the formulas of four suspects: butan-1-ol, butan-2-ol, 2-methylpropan-1-ol and 2-methylpropan-2-ol. Below, the spectrum of one "
            "of them: 45 with 100, 31 with 22, 59 with 20, 29 with 18 and 43 with 13.")
def alcohols(c):
    page(c, FULL, 3.2)
    for k, name in enumerate(FOUR):
        x = 1.72 + 3.34 * k
        c.rounded_rect(x - 1.62, 5.2, x + 1.62, 8.05, 0.12, color=GREY, width=0.8, fill="white")
        put(c, name, x, 6.85, 0.62)
        words(c, x, 5.55, name)
    peaks = SINGLE["butan-2-ol"]
    s = mass(c, (0.3, 13.1, 1.25, 4.2), peaks, 24, 78, range(25, 76, 5), mark=False)
    for m, h in peaks:
        s.name(m, h / 100, f"{m} ({h})", dx={29: -0.35, 31: 0.3, 43: -0.45, 45: 0.1}.get(m, 0))
