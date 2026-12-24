"""I2, Chapter 2, fig:lig-check-count. Five formulas, and a card with the donor atoms for each ligand."""

from _i2_02 import discs, f, molecule, page, panel, put

from chb.figlib import FULL, figure

ROWS = (("A", "[Ni(en)2(H2O)2]", "2+", (("ethane-1-2-diamine", (1, 4)), ("water", (1,)))),
        ("B", "[PtCl4]", "2-", (("chloride", (1,)),)),
        ("C", "K3[Fe(C2O4)3].3H2O", "", (("oxalate", (1, 6)),)),
        ("E", "[CoCl(NH3)5]", "2+", (("chloride", (1,)), ("ammonia", (1,)))))


@figure("i2-02-check-count-neighbours", size=(FULL, 3.2), aspect="auto", kind="structure",
        alt="Five formulas with a card for each ligand; the donor atoms stand on discs. A: nickel with two en and two water, 2 plus. B: platinum with "
            "four chloride, 2 minus. C: three potassium, iron with three oxalate, and three water behind a dot. D: cobalt with one edta, 1 minus; the "
            "card shows six discs. E: cobalt with one chloride and five ammonia, 2 plus.")
def check_count_neighbours(c):
    page(c, FULL, 3.2)
    boxes = {"A": (0.1, 5.45, 6.75, 8.0), "B": (0.1, 3.05, 6.75, 5.3), "C": (6.9, 5.1, 13.35, 8.0), "E": (0.1, 0.15, 6.75, 2.9), "D": (6.9, 0.15, 13.35, 4.95)}
    for name, formula, charge, cards in ROWS:
        x0, y0, x1, y1 = boxes[name]
        panel(c, x0, y0, x1, y1)
        c.text((x0 + 0.25, y1 - 0.4), rf"\strut\textbf{{{name}}}\quad " + f(formula, charge), pos="right", gap=0)
        n = len(cards)
        for k, (ligand, atoms) in enumerate(cards):
            at = (x0 + (x1 - x0) * ((0.38, 0.82)[k] if n == 2 else 0.5), y0 + (0.95 if name != "C" else 1.12))
            discs(c, put(c, molecule(ligand), at, bond=0.62), atoms)
    x0, y0, x1, y1 = boxes["D"]
    panel(c, *boxes["D"])
    c.text((x0 + 0.25, y1 - 0.4), r"\strut\textbf{D}\quad " + f("[Co(edta)]", "-"), pos="right", gap=0)
    discs(c, put(c, molecule("edta-4"), (10.2, 2.2), bond=0.58), (1, 5, 8, 12, 16, 20))
