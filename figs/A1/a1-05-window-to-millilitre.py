"""A1, Chapter 5, fig:abt-window-ml. The windows of four dyes as widths in mL for ethanoic acid."""

from _a1_05 import FLASK, INDICATOR, STRUT, TITRANT, WINDOWS, graph, page, volume

from chb.figlib import FULL, figure

BARS = {k: (volume(a, FLASK), volume(b, FLASK)) for k, (a, b) in WINDOWS.items()}
assert {k: f"{a:.2f} {b:.2f}" for k, (a, b) in BARS.items()} == {"methyl orange": "0.95 7.62", "methyl red": "5.41 24.13",
                                                                "bromothymol blue": "23.65 24.96", "phenolphthalein": "24.99 25.03"}


@figure("a1-05-window-to-millilitre", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Four horizontal bars over the volume of base. Methyl orange from 0.95 to 7.62 mL, methyl red from 5.41 to 24.13 mL, bromothymol blue from 23.65 to 24.96 mL, and "
            "phenolphthalein as a thin line at 25 mL.")
def bars(c):
    page(c, FULL, 2.3)
    f = graph(c, (0, 30), (0, 4), (3.4, 1.15, 13.0, 5.2), range(0, 31, 5), [], y="")
    c.segment(f(25, 0), f(25, 4), color=TITRANT, width=1.0, dash="dashed")
    c.text(f(25, 4.25), STRUT + "equivalence point", color=TITRANT)
    for k, (name, (a, b)) in enumerate(BARS.items()):
        y = 3.5 - k
        c.polygon([f(a, y - 0.27), f(max(b, a + 0.13), y - 0.27), f(max(b, a + 0.13), y + 0.27), f(a, y + 0.27)], fill=INDICATOR, color=INDICATOR, width=0.4)
        c.text((3.2, f(0, y)[1]), STRUT + name, pos="left", color=INDICATOR, gap=0)
        c.text(f(a, y) if k else f(b, y), STRUT + (f"{b - a:.1f} mL" if b - a > 1 else f"{b - a:.2f} mL"), pos="left" if k else "right", gap=5)
