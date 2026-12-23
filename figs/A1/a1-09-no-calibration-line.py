"""A1, Chapter 9, fig:grv-no-line. Two chains to a concentration: known solutions and a line, or a balance and a formula."""

from _a1_09 import ANALYTE, PRODUCT, STRUT, TITRANT, W, balance, box, go, heap, lines, page, tint

from chb.figlib import FULL, figure

H = 3.05


@figure("a1-09-no-calibration-line", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two chains. Upper one: five known solutions, a line through five points, the signal of the sample, the concentration. Lower one: the solid on a balance, the formula of the solid, the mass of the ion. "
            "The lower chain has no known solutions.")
def chains(c):
    page(c, FULL, H)
    c.text((0.1, 7.35), STRUT + "\\textbf{light}", pos="right", color=ANALYTE)
    c.text((0.1, 3.25), STRUT + "\\textbf{mass}", pos="right", color=PRODUCT)
    c.segment((0.1, 3.65), (W - 0.1, 3.65), color="light", width=0.8)
    for k in range(5):
        x = 0.35 + 0.68 * k
        c.polygon([(x, 4.95), (x + 0.5, 4.95), (x + 0.5, 6.1), (x, 6.1)], fill=tint(ANALYTE, 0.95 - 0.16 * k), color="#4B5563", width=1.0)
    c.text((1.95, 4.35), STRUT + "five known solutions", color="mutedtext")
    x0, y0 = 5.0, 4.85
    c.segment((x0, y0), (x0 + 2.4, y0), color="muted", width=1.1)
    c.segment((x0, y0), (x0, y0 + 1.75), color="muted", width=1.1)
    c.segment((x0, y0 + 0.1), (x0 + 2.3, y0 + 1.6), color=ANALYTE, width=1.5)
    for k in range(5):
        c.circle((x0 + 0.23 + 0.46 * k, y0 + 0.1 + 1.5 * (0.23 + 0.46 * k) / 2.3 + (0.05, -0.06, 0.04, 0.05, -0.05)[k]), 0.08, n=18, fill=ANALYTE, color=None)
    c.text((x0 + 1.2, 4.35), STRUT + "a line", color="mutedtext")
    xs, ys = x0 + 1.5, y0 + 0.1 + 1.5 * 1.5 / 2.3
    c.path([(x0, ys), (xs, ys), (xs, y0)], color=TITRANT, width=1.2, dash="dashed")
    lines(c, 9.05, 5.55, ("the signal", "of the sample"), color=TITRANT)
    go(c, (4.0, 5.5), (4.75, 5.5))
    go(c, (7.55, 5.5), (8.0, 5.5))
    go(c, (10.2, 5.5), (10.75, 5.5))
    top = balance(c, 1.95, 1.05, "0.2487 g", 2.6)
    heap(c, 1.95, top, 1.2, 0.5)
    c.text((1.95, 0.5), STRUT + "a solid", color="mutedtext")
    box(c, 5.0, 1.3, 9.2, 2.45, fill=tint(PRODUCT, 0.9), color=PRODUCT, width=1.2)
    c.text((7.1, 1.87), "$F = \\dfrac{n\\,M(\\text{ion})}{M(\\text{solid})}$")
    c.text((7.1, 0.5), STRUT + "its formula", color="mutedtext")
    go(c, (3.6, 1.87), (4.8, 1.87))
    go(c, (9.4, 1.87), (10.75, 1.87))
    for y, colour in ((5.5, ANALYTE), (1.87, PRODUCT)):
        box(c, 10.95, y - 0.6, W - 0.1, y + 0.6, fill=tint(colour, 0.85), color=colour, width=1.4)
        lines(c, (10.95 + W - 0.1) / 2, y, ("how much", "analyte"))
