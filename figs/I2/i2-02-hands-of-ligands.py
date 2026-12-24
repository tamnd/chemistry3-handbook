"""I2, Chapter 2, fig:lig-hands. Ligands with one, two, three, four and six hands."""

from _i2_02 import discs, molecule, number, page, panel, put

from chb.figlib import FULL, figure


@figure("i2-02-hands-of-ligands", size=(FULL, 3.2), aspect="auto", kind="structure",
        alt="Five ligands with their donor atoms on coloured discs. One hand: ammonia. Two: ethane-1,2-diamine, short en. Three: a chain with three "
            "nitrogen atoms, short dien. Four: cyclam, a closed ring with four nitrogen atoms. Six: the EDTA ion, short edta, with two nitrogen and "
            "four oxygen atoms.")
def hands_of_ligands(c):
    page(c, FULL, 3.2)
    for n, name, short, box, turn, b, atoms in (
            (1, "ammonia", "ammonia", (0.1, 4.75, 2.55, 8.0), 0, 0.7, (1,)),
            (2, "ethane-1-2-diamine", "en", (2.7, 4.75, 6.5, 8.0), 0, 0.72, (1, 4)),
            (3, "diethylenetriamine", "dien", (6.65, 4.75, 13.35, 8.0), 0, 0.72, (1, 4, 7)),
            (4, "cyclam", "cyclam", (0.1, 0.15, 5.0, 4.6), 0, 0.72, (3, 6, 10, 13)),
            (6, "edta-4", "edta", (5.15, 0.15, 13.35, 4.6), 0, 0.72, (1, 5, 8, 12, 16, 20))):
        x0, y0, x1, y1 = box
        panel(c, *box)
        number(c, (x0 + 0.35, y1 - 0.35), n, r=0.2)
        c.text((x0 + 0.65, y1 - 0.35), r"\strut hand" + ("" if n == 1 else "s"), pos="right", gap=0, color="mutedtext")
        d = put(c, molecule(name), ((x0 + x1) / 2, (y0 + y1) / 2 + (0.05 if n != 1 else 0)), bond=b, turn=turn)
        discs(c, d, atoms)
        c.text((x1 - 0.25, y0 + 0.35), r"\strut\textbf{" + short + "}" if n > 1 else r"\strut " + short, pos="left", gap=0)
