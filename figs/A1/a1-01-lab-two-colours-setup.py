"""A1, Chapter 1, fig:qst-lab-setup. The bag, the spoon and the row of beans on paper; below, the tray on a book."""

from _a1 import ANALYTE, STRUT, page


from chb.figlib import FULL, figure

COLOURS = "real"
MUNG, SOY = ("#6B8E3A", "#38511B", 0.085), ("#EAD9A6", "#9A7B2E", 0.14)
ROW = "mmmmsmmsmmmmmmsmmmmm"                       # 20 beans, 3 of them soybeans, and one of these among the first five
assert len(ROW) == 20 and ROW[:5].count("s") == 1


def bean(c, x, y, kind):
    fill, edge, r = kind
    c.circle((x, y), r, n=20, fill=fill, color=edge, width=0.6)


@figure("a1-01-lab-two-colours-setup", size=(FULL, 2.7), aspect="auto", kind="apparatus",
        alt="Above: a paper bag, a spoon with small green and large pale beans, and a row of twenty beans on a sheet of paper; a brace marks the first five as the "
            "sample. Below: a tray with a rim that stands with one side on a thin book. The paper bag lies at the high edge, and beans lie at the low edge.")
def setup(c):
    page(c, FULL, 2.7)
    c.polygon([(0.5, 3.35), (2.1, 3.35), (2.2, 5.5), (2.0, 5.65), (1.8, 5.5), (1.6, 5.65), (1.4, 5.5), (1.2, 5.65), (1.0, 5.5), (0.8, 5.65), (0.6, 5.5), (0.4, 5.6)],
              fill="#D8B98A", color="#7A5B22", width=1.1)
    c.path([(0.75, 3.35), (0.7, 5.4)], color="#B8955F", width=0.8)
    c.path([(1.85, 3.35), (1.93, 5.4)], color="#B8955F", width=0.8)
    c.text((1.3, 2.95), STRUT + "100 beans", color="mutedtext")
    c.path([(3.55, 4.05), (3.2, 4.35), (2.95, 4.2), (2.9, 3.95), (3.1, 3.75), (3.4, 3.8), (3.55, 4.05)], color="#6B7280", width=1.4, fill="#E5E7EB", closed=True, smooth=True)
    c.segment((3.5, 4.05), (4.7, 4.85), color="#6B7280", width=3.0)
    for x, y, k in ((3.08, 4.05, MUNG), (3.27, 4.0, MUNG), (3.2, 4.2, SOY)):
        bean(c, x, y, k)
    c.polygon([(5.3, 3.45), (13.2, 3.45), (13.2, 5.35), (5.3, 5.35)], fill="#FFFFFF", color="muted", width=0.9)
    for i, k in enumerate(ROW):
        bean(c, 5.65 + 0.375 * i, 4.65, SOY if k == "s" else MUNG)
    c.brace((7.35, 4.35), (5.45, 4.35), color=ANALYTE)
    c.text((5.5, 3.78), STRUT + "the first 5 are the sample", pos="right", color=ANALYTE)
    c.text((9.25, 2.95), STRUT + "a row on paper, in the order in which they come", color="mutedtext")
    # the tray, from the side: high edge left
    c.segment((0.3, 0.55), (13.2, 0.55), color="ink", width=1.0)
    c.polygon([(2.2, 0.58), (4.4, 0.58), (4.4, 1.05), (2.2, 1.05)], fill="#8FA9EE", color="#1E3A8A", width=1.0)
    a, b = (2.0, 1.2), (11.2, 0.62)
    c.path([(a[0] - 0.03, a[1] + 0.4), a, b, (b[0] + 0.03, b[1] + 0.4)], color="#374151", width=2.0)

    def on(x, r):
        return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]) + r + 0.03

    c.polygon([(2.15, 1.27), (4.1, 1.17), (4.1, 1.75), (2.15, 1.95)], fill="#D8B98A", color="#7A5B22", width=1.0)
    for x, k in ((4.4, MUNG), (5.2, SOY), (6.0, MUNG), (6.35, MUNG), (7.3, MUNG), (8.1, SOY), (8.6, MUNG), (9.4, MUNG), (10.02, MUNG), (10.24, MUNG), (10.52, SOY),
                 (10.78, MUNG), (11.0, SOY)):
        bean(c, x, on(x, k[2]), k)
    c.arrow((5.6, 1.85), (7.6, 1.75), color="muted", width=1.2)
    c.text((3.3, 0.22), STRUT + "a thin book", color="mutedtext")
    c.text((10.7, 1.55), STRUT + "nearest to the low edge", color="mutedtext")
