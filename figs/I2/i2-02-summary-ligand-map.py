"""I2, Chapter 2, fig:lig-summary. The ligands of the chapter: the short sign, the donor atoms, the hands, the ring on one metal."""

from _i2_02 import STRUT, f, page

from chb.figlib import FULL, figure
from chb.figlib import table as tb

ROWS = ((f("NH3"), "ammonia", "N", "1", "none"), (f("H2O") + ", " + f("OH", "-"), "water, hydroxide", "O", "1", r"none, but can be $\mu$"),
        (f("Cl", "-"), "chloride", "Cl", "1", r"none, but can be $\mu$"), (f("CN", "-"), "cyanide", "C or N", "1", r"none, a stick as $\mu$"),
        ("pyrazine", "a ring by itself", "N, N", "1 on each metal", r"none, a stick as $\mu$"), ("carbonate", f("CO3", "2-"), "O, O", "1 or 2", "of four"),
        ("en", "ethane-1,2-diamine", "N, N", "2", "of five"), ("oxalate", f("C2O4", "2-"), "O, O", "2", "of five"),
        ("acac", "acetylacetonate", "O, O", "2", "of six"), ("dien", "a chain with three N", "3 N", "3", "two of five"),
        ("cyclam", "a closed ring", "4 N", "4", "five, six, five, six"), ("edta", "the ion with charge 4$-$", "2 N, 4 O", "6", "five of five"))


@figure("i2-02-summary-ligand-map", size=(FULL, 3.35), aspect="auto", kind="story",
        alt="A table of twelve lines with the ligands of the chapter, their donor atoms, their hands and the ring on one metal. Ammonia, water, hydroxide, chloride and "
            "cyanide have one hand and no ring. Pyrazine holds two metals. Carbonate makes a ring of four, en and oxalate a ring of five, acac a ring of six. Dien "
            "has three hands, cyclam four and edta six.")
def summary_ligand_map(c):
    page(c, FULL, 3.35)
    t = tb.Table(c, [[STRUT + x for x in row] for row in ROWS], head=["short", "in words", "donor atoms", "hands", "ring"], height=0.63,
                 widths=[1.9, 3.7, 2.0, 2.4, 3.2], at=(0.12, 8.35), align=["left", "left", "left", "left", "left"])
    for k, hue in ((0, "#64748B"), (1, "#64748B"), (2, "#64748B"), (3, "#64748B"), (4, "#64748B"), (9, "#2563EB"), (10, "#2563EB"), (11, "#2563EB")):
        t.tint(row=k, color=hue, k=0.92)
