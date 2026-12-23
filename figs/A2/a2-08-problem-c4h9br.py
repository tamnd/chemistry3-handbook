"""A2, Chapter 8, fig:cpl-bromides. Four molecules C4H9Br, and the signals of one of them."""

from _a2_08 import FULL, GREY, STRUT, bars, draw, figure, molecules, page, row

FOUR = (("structures/1-bromobutane.yaml", "1-bromobutane", 1.9), ("structures/2-bromobutane.yaml", "2-bromobutane", 5.3), ("structures/1-bromo-2-methylpropane.yaml", "1-bromo-2-methyl-", 8.6),
        ("structures/2-bromo-2-methylpropane.yaml", "2-bromo-2-methyl-", 11.8))
HZ = 0.075


@figure("a2-08-problem-c4h9br", size=(FULL, 3.0), aspect="auto", kind="spectrum",
        alt="Above, the formulas of 1-bromobutane, 2-bromobutane, 1-bromo-2-methylpropane and 2-bromo-2-methylpropane. Below, three signals, each at its own height: a doublet for two hydrogens, "
            "a comb of nine lines for one hydrogen, and a doublet for six hydrogens.")
def bromides(c):
    page(c, FULL, 3.0)
    for path, name, x in FOUR:
        draw(c, molecules.structure(path), x, 6.3, 0.72)
        for k, w in enumerate((name, "propane") if name.endswith("-") else (name,)):
            c.text((x, 4.85 - 0.4 * k), STRUT + w, size="small")
    c.segment((0.3, 1.15), (13.1, 1.15), color="ink", width=0.7)
    for x, n, area in ((2.2, 1, "2H"), (6.9, 8, "1H"), (11.6, 1, "6H")):
        bars(c, x - n * 6.7 * HZ / 2, 6.7 * HZ, 1.15, row(n), 2.2, width=2.4)
        c.text((x, 0.65), STRUT + area)
    c.text((13.1, 0.25), STRUT + "steps of 6.7 Hz", color=GREY, pos="left", gap=0, size="small")
