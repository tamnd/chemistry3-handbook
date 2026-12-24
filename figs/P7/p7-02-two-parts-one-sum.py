"""P7, Chapter 2, fig:sit-two-parts-one-sum. The chemical part and the charge part of a mole of zinc ions."""

from _p7 import STRUT, page, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

GAP = 40.0                                         # kJ/mol, invented
LOW = 25.0                                         # the height of the water, where the scale begins is free
CHEM, CHARGE = "#57606B", "#B45309"


@figure("p7-02-two-parts-one-sum", size=(FULL, 2.6), kind="graph",
        alt="Two pairs of bars. Before: the bar in the metal is higher than the bar in the water by 40 kilojoules for one mole, and "
            "both bars have a chemical part only. After: the bar in the water has a charge part of 40 on top of its chemical part, "
            "and both bars are level.")
def parts(c):
    page(c, FULL, 2.6)
    y0, k, w = 1.35, 0.056, 1.45

    def bar(x, height, base=0.0, colour=CHEM, light=0.7):
        c.path([(x, y0 + k * base), (x + w, y0 + k * base), (x + w, y0 + k * (base + height)), (x, y0 + k * (base + height))],
               closed=True, width=0.7, fill=tint(colour, light))

    for x0, words, more in ((0.9, "before", 0.0), (7.2, "after", GAP)):
        c.segment((x0 - 0.4, y0), (x0 + 4.4, y0), width=0.8)
        bar(x0, LOW + GAP)
        bar(x0 + 2.3, LOW)
        if more:
            bar(x0 + 2.3, more, LOW, CHARGE, 0.55)
            c.text((x0 + 2.3 + w / 2, y0 + k * (LOW + GAP / 2)), STRUT + "charge")
            c.helper((x0 + w, y0 + k * (LOW + GAP)), (x0 + 2.3, y0 + k * (LOW + GAP)))
            c.text((x0 + w + 0.42, y0 + k * (LOW + GAP) + 0.05), STRUT + "level", pos="above", gap=1)
        else:
            c.helper((x0 + w, y0 + k * (LOW + GAP)), (x0 + 3.3, y0 + k * (LOW + GAP)))
            ph.dimension(c, (x0 + 2.9, y0 + k * LOW), (x0 + 2.9, y0 + k * (LOW + GAP)), None, offset=0.0, ext=False)
            c.text((x0 + 3.0, y0 + k * (LOW + GAP / 2)), STRUT + "40 kJ/mol", pos="right", gap=1)
        c.text((x0 + w / 2, y0 + k * 12), STRUT + "chemical", size="footnotesize")
        c.text((x0 + 2.3 + w / 2, y0 + k * 12), STRUT + "chemical", size="footnotesize")
        c.text((x0 + w / 2, y0 - 0.08), STRUT + "in the metal", pos="below", gap=1)
        c.text((x0 + 2.3 + w / 2, y0 - 0.08), STRUT + "in the water", pos="below", gap=1)
        c.text((x0 + 1.75, 0.4), STRUT + words)
    c.label((0.45, 5.75), r"\tilde\mu(\mathrm{Zn^{2+}})", pos="right", gap=0)
    c.arrow((5.1, 2.3), (6.6, 2.3), width=1.0)
    c.text((5.85, 2.4), STRUT + "ions leave", pos="above", gap=1)
