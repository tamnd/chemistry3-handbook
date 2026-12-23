"""A1, Chapter 5, fig:abt-two-accounts. The acid that two dyes count in the old bottle of sodium hydroxide."""

from _a1_05 import ANALYTE, GREY, INDICATOR, MATRIX, STRUT, TITRANT, graph, page, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

OH, CO3 = 1.50, 0.50
assert (OH + CO3) / 0.1 == 20.0 and abs((OH + 2 * CO3) / 0.1 - 25) < 1e-9
ROWS = (("up to phenolphthalein", 1.0, ((OH, "OH-", TITRANT), (CO3, "CO3^2-", ANALYTE))),
        ("up to methyl orange", 0.0, ((OH, "OH-", TITRANT), (CO3, "CO3^2-", ANALYTE), (CO3, "HCO3-", MATRIX))))


@figure("a1-05-two-dyes-two-answers", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Two bars over the volume of acid. The upper one ends at 20 mL: 15 mL for hydroxide and 5 mL for carbonate. The lower one ends at 25 mL: the same two parts and another 5 mL for hydrogencarbonate.")
def accounts(c):
    page(c, FULL, 2.2)
    f = graph(c, (0, 30), (0, 2), (4.0, 1.15, 13.0, 4.75), range(0, 31, 5), [], x="volume of acid in mL", y="")
    for name, y, parts in ROWS:
        v = 0.0
        for n, ion, colour in parts:
            w = n / 0.1
            c.polygon([f(v, y + 0.18), f(v + w, y + 0.18), f(v + w, y + 0.82), f(v, y + 0.82)], fill=tint(colour, 0.72), color=colour, width=1.0)
            c.label(f(v + w / 2, y + 0.5), ch.tex(ion), pos="center", gap=0, color=colour if colour != MATRIX else GREY)
            v += w
        c.text((3.75, f(0, y + 0.5)[1]), STRUT + name, pos="left", gap=0, color=INDICATOR)
        c.text(f(v + 0.4, y + 0.5), STRUT + f"{v:.2f} mL", pos="right", gap=0)
