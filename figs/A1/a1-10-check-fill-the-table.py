"""A1, Chapter 10, fig:bee-check-table. Five liquids with one gap in each row."""

from _a1_10 import ANALYTE, STRUT, TITRANT, W, page

from chb.figlib import FULL, figure

ROWS = ((None, "0.6"), ("10", None), (None, "1.3"), ("12.5", None), (None, "3"))
for (_, a), light in zip(ROWS, (25, 10, 5, 12.5, 0.1), strict=True):
    assert a is None or abs(100 * 10 ** -float(a) / light - 1) < 0.01
X = (1.6, 5.2, 9.9)


@figure("a1-10-check-fill-the-table", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="A table with five rows. A: absorbance 0.6. B: 10 percent of the light. C: absorbance 1.3. D: 12.5 percent of the light. E: absorbance 3. The other number "
            "of each row is a question mark.")
def table(c):
    page(c, FULL, 2.35)
    c.text((X[0], 5.4), STRUT + "liquid", color="mutedtext")
    c.text((X[1], 5.4), STRUT + "light that comes through", color="mutedtext")
    c.text((X[2], 5.4), STRUT + "absorbance", color="mutedtext")
    c.segment((0.6, 5.0), (W - 0.6, 5.0), color="ink", width=1.1)
    for k, (light, a) in enumerate(ROWS):
        y = 4.5 - 0.95 * k
        c.text((X[0], y), STRUT + "ABCDE"[k])
        for x, words, unit in ((X[1], light, r"\,\%"), (X[2], a, "")):
            if words is None:
                c.rounded_rect(x - 0.75, y - 0.32, x + 0.75, y + 0.32, 0.08, fill="#FDF1E3", color=TITRANT, width=1.0)
                c.text((x, y), STRUT + "?", color=TITRANT)
            else:
                c.text((x, y), STRUT + words + unit, color=ANALYTE if x == X[2] else "ink")
        if k < 4:
            c.segment((0.6, y - 0.475), (W - 0.6, y - 0.475), color="light", width=0.6)
