"""A1, Chapter 10, fig:bee-summary. From two lights to a concentration, with four gates and a question at each."""

from _a1_10 import ANALYTE, PRODUCT, STRUT, W, page, tint

from chb.figlib import FULL, figure

STOPS = ("two lights", r"$T = \dfrac{P}{P_0}$", r"$A = -\log_{10} T$", r"$c = \dfrac{A}{\varepsilon\, l}$", "a result")
GATES = (("Is the light right?", "top, narrow slit"), ("Is the blank right?", "all but the dye"), ("Is it dark enough,", "and not too dark?"), ("Is the line straight?", "stray light, forms"))


@figure("a1-10-summary-light-to-number", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="A way in five steps: two lights, T as their quotient, A as minus the logarithm of T, c as A over epsilon times l, a result. Between the steps stand four gates with the "
            "questions: is the light right, is the blank right, is it neither too clear nor too dark, is the line straight.")
def summary(c):
    page(c, FULL, 2.7)
    xs = [1.15 + 2.79 * k for k in range(5)]
    y = 5.35
    for x, words in zip(xs, STOPS, strict=True):
        c.rounded_rect(x - 1.07, y - 0.72, x + 1.07, y + 0.72, 0.12, color=ANALYTE, width=1.0, fill=tint(ANALYTE, 0.9))
        c.text((x, y), STRUT + words)
    for k, (one, two) in enumerate(GATES):
        x = (xs[k] + xs[k + 1]) / 2
        c.arrow((x - 0.31, y), (x + 0.31, y), color="muted", width=1.2)
        for s in (-1, 1):
            c.segment((x + 0.0, y + s * 0.28), (x + 0.0, y + s * 0.9), color=PRODUCT, width=2.6)
        low = 3.3 if k % 2 == 0 else 1.55
        c.segment((x, y - 0.95), (x, low + 0.35), color=PRODUCT, width=0.9)
        c.text((x, low), STRUT + one, color="#0F766E")
        c.text((x, low - 0.45), STRUT + two, color="mutedtext")
