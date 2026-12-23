"""A1, Chapter 4, fig:spc-shares-table. The four shares of citric acid at eight values of the pH, shaded by their size."""

from _a1_04 import ANALYTE, CIT, CITRIC, GREY, STRUT, page, shares, tint

from chb.figlib import FULL, figure

ROWS = [[100 * a for a in shares(CITRIC, p)] for p in range(1, 9)]
assert [round(v, 1) for v in ROWS[4]] == [0.5, 35.5, 61.6, 2.5]


def words(v):
    return "0" if v < 0.05 else f"{v:.1f}"


@figure("a1-04-shares-in-a-table", size=(FULL, 2.45), aspect="auto", kind="drawing",
        alt="A table of the shares in percent. " + " ".join(f"pH {p}: " + ", ".join(words(v) for v in r) + "." for p, r in enumerate(ROWS, 1))
            + " Large shares are dark, and the dark fields run from the upper left to the lower right.")
def table(c):
    page(c, FULL, 2.45)
    x0, w, h, top = 2.6, 2.4, 0.58, 5.35
    c.text((1.5, top + 0.35), STRUT + "pH", color="mutedtext")
    for k, name in enumerate(CIT):
        c.text((x0 + w * (k + 0.5), top + 0.35), STRUT + name)
    for i, row in enumerate(ROWS):
        y = top - h * (i + 1)
        c.text((1.5, y + h / 2), str(i + 1))
        for k, v in enumerate(row):
            x = x0 + w * k
            c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(ANALYTE, 1 - 0.85 * v / 100) if v >= 0.05 else "white", color="white", width=1.2)
            c.text((x + w / 2, y + h / 2), words(v), color="white" if v > 72 else GREY if v < 0.05 else "ink")
    y = top - h * 5
    c.path([(1.0, y + 0.02), (x0 + 4 * w, y + 0.02), (x0 + 4 * w, y + h - 0.02), (1.0, y + h - 0.02)], color="#B45309", width=1.5, closed=True)
