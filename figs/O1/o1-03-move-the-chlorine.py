"""O1, Chapter 3, fig:whe-move. The same end CH3CHCl at three distances from the acid group, against the acids without chlorine."""

from _o1_03 import POOR, bar, molecules, page, pka, put, words

from chb.figlib import FULL, figure

ROWS = [(molecules.structure("structures/2-chloropropanoic-acid.yaml"), "2-chloropropanoic acid", "propanoic acid", 0.0),
        (molecules.structure("structures/3-chlorobutanoic-acid.yaml"), "3-chlorobutanoic acid", "butanoic acid", 0.1),
        (molecules.structure("structures/4-chloropentanoic-acid.yaml"), "4-chloropentanoic acid", "pentanoic acid", 0.1)]
DROP = [pka(b) - pka(a) for _, a, b, _ in ROWS]
assert [round(d, 2) for d in DROP] == [1.99, 0.62, 0.40]


@figure("o1-03-move-the-chlorine", size=(FULL, 3.0), kind="graph",
        alt="Three skeletal formulas with one chlorine atom each and three bars. In 2-chloropropanoic acid the chlorine is on the carbon beside the acid "
            "group and lowers the pKa by 1.99. In 3-chlorobutanoic acid it is one carbon farther and lowers it by 0.6. In 4-chloropentanoic acid it is two "
            "carbons farther and lowers it by 0.4.")
def move(c):
    page(c, FULL, 3.0)
    x0, one = 7.6, 2.05
    words(c, x0, 7.2, r"how far $\mathrm{p}K_\mathrm{a}$ goes down", "mutedtext", "right")
    for k, ((mol, with_cl, without, miss), d) in enumerate(zip(ROWS, DROP, strict=True)):
        y = 6.1 - 2.05 * k
        put(c, lambda cc, q: molecules.skeletal(cc, mol, q, bond=0.72, highlight=[3]), 0, y)
        assert mol.atoms[2].symbol == "Cl"
        words(c, 4.0, y + 0.22, with_cl, "ink", "right")
        words(c, 4.0, y - 0.25, f"{pka(with_cl):.2f} and not {pka(without):.2f}" if not miss else f"{pka(with_cl):.1f} and not {pka(without):.1f}", "mutedtext", "right")
        bar(c, x0, x0 + one * d, y, 0.55, POOR)
        if miss:
            a, b = x0 + one * (d - miss), x0 + one * (d + miss)
            c.segment((a, y), (b, y), color="ink", width=0.9)
            for x in (a, b):
                c.segment((x, y - 0.1), (x, y + 0.1), color="ink", width=0.9)
        words(c, x0 + one * (d + miss) + 0.15, y, f"{d:.2f}" if not miss else f"{d:.1f}", "ink", "right")
    c.segment((x0, 0.9), (x0, 6.7), color="ink", width=0.9)
    c.segment((x0, 0.9), (x0 + 2.2 * one, 0.9), color="ink", width=0.7)
    for k in range(3):
        c.segment((x0 + one * k, 0.9), (x0 + one * k, 0.8), color="ink", width=0.7)
        words(c, x0 + one * k, 0.45, str(k), "mutedtext")
