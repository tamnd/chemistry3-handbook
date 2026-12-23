"""O1, Chapter 12, fig:rad-share-from-hydrogens. A share as an area: the number of hydrogens times the rate for each."""

from _o1_12 import KIND, RATE, page, shares, tint, words

from chb.figlib import FULL, figure

H = 2.9
SETS = [("propane", (("primary", 6), ("secondary", 2))), ("butane", (("primary", 6), ("secondary", 4))), ("2-methylpropane", (("primary", 9), ("tertiary", 1)))]


@figure("o1-12-share-from-hydrogens", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three alkanes with chlorine, each as two rectangles side by side. The width is the number of hydrogens and the height is the rate for "
            "each of them. Propane: 6 by 1 and 2 by 3.8, areas 44 and 56 percent. Butane: 6 by 1 and 4 by 3.8, 28 and 72 percent. "
            "2-Methylpropane: 9 by 1 and 1 by 5, 64 and 36 percent.")
def share_from_hydrogens(c):
    page(c, FULL, H)
    x, u, v, y0 = 1.35, 0.34, 0.93, 1.35
    c.path([(0.95, y0), (0.95, y0 + 5.6 * v)], color="ink", width=0.8, arrow="->")
    for n in range(0, 6):
        c.segment((0.95, y0 + n * v), (0.85, y0 + n * v), color="ink", width=0.8)
        words(c, 0.72, y0 + n * v, str(n), pos="left")
    words(c, 1.1, y0 + 5.55 * v, "rate for each hydrogen", pos="right")
    for name, parts in SETS:
        rates = [RATE["chlorine"][k] for k, _ in parts]
        out = shares([n for _, n in parts], rates)
        left = x
        for (kind, n), s, pc in zip(parts, rates, out):
            c.polygon([(x, y0), (x + n * u, y0), (x + n * u, y0 + s * v), (x, y0 + s * v)], fill=tint(KIND[kind], 0.6), color="ink", width=0.8)
            for k in range(1, n):
                c.segment((x + k * u, y0), (x + k * u, y0 + s * v), color="white", width=0.6)
            words(c, x + n * u / 2, y0 + s * v + 0.28, "%.0f" % pc, KIND[kind])
            words(c, x + n * u / 2, y0 - 0.28, str(n))
            x += n * u
        words(c, (left + x) / 2, 0.4, name)
        x += 0.95
