"""I2, Chapter 9, fig:hsb-count. The guesses of the rule against what was found."""

from _i2_09 import CLASS_HUE, CLASS_OF, ORE, STEP, STRUT, ion, page, tint

from chb.figlib import FULL, figure

RIGHT = "#15803D"
HALVES = (("F or Cl?", ["Cr3+", "Mn2+", "Fe3+", "Co2+", "Ni2+", "Cu2+", "Zn2+", "Sn2+", "Pb2+", "Ag+", "Cd2+", "Hg2+"]),
          ("O or S?", ["Mg2+", "Ca2+", "Al3+", "Cr3+", "Mn2+", "Fe3+", "Co2+", "Ni2+", "Cu2+", "Zn2+", "Sn2+", "Pb2+", "Ag+", "Cd2+", "Hg2+"]))


@figure("i2-09-guess-against-measured", size=(FULL, 2.05), aspect="auto", kind="drawing",
        alt="Two rows of squares. First row, fluoride or chloride: chromium, manganese and iron(III) are hard and hold fluoride, a hook; silver, cadmium and mercury are soft and "
            "hold chloride, a hook; six ions of the middle have no hook. Second row, oxygen or sulfur in the ore: six hard metals with oxygen and three soft ones with sulfur have "
            "a hook, six of the middle have none.")
def count(c):
    page(c, FULL, 2.05)
    w = 0.86
    right = []
    for j, (title, ions) in enumerate(HALVES):
        y = 2.95 - 2.05 * j
        c.text((0.1, y + 0.75), STRUT + r"\textbf{" + title + "}", pos="right", gap=0)
        n = 0
        for m in ions:
            k = CLASS_OF[m]
            a = {"H": 0, "M": 1, "S": 2}[k]
            row = [i for i in ions if CLASS_OF[i] == k]
            start = {0: 0.1, 1: 5.4, 2: 10.7}[a]
            p = start + w * row.index(m)
            s = m.rstrip("+0123456789")
            found = ("F" if STEP[m] < 0 else "Cl") if j == 0 else ORE[s]
            hue = CLASS_HUE[k]
            low = y - 0.85
            c.polygon([(p, low), (p + w - 0.06, low), (p + w - 0.06, low + 1.2), (p, low + 1.2)], fill=tint(hue, 0.8), color=hue, width=0.8)
            c.label((p + w / 2 - 0.03, low + 0.88), ion(m), pos="center", gap=0, size="footnotesize", tick=True)
            c.text((p + w / 2 - 0.03, low + 0.32), STRUT + found, gap=0)
            if k != "M":
                want = {"H": "FO", "S": "ClS"}[k]
                assert found in want
                q = p + w / 2 - 0.03
                c.path([(q - 0.13, low - 0.16), (q - 0.03, low - 0.27), (q + 0.16, low - 0.05)], color=RIGHT, width=2.0)
                n += 1
        right.append(n)
    assert right == [6, 9]
    for x, words, k in ((0.1, "hard", "H"), (5.4, "middle: no guess", "M"), (10.7, "soft", "S")):
        c.text((x, 4.75), STRUT + words, pos="right", gap=0, color=CLASS_HUE[k])
