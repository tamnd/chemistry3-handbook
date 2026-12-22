"""F4, Chapter 9, fig:grp-amines. Ammonia and the amines with one, two and three methyl groups."""

from _f4_groups import COUNT, KINDS, dots, glow, page
from _f4_skel import whole

from chb.figlib import FULL, figure, molecules
from chb.figlib.tikz import text_size

ROW = ((molecules.structure("structures/ammonia.yaml"), 1.3, "ammonia", ""),
       (molecules.structure("structures/methylamine.yaml"), 4.1, "methylamine", "methanamine"),
       (molecules.structure("structures/dimethylamine.yaml"), 6.95, "dimethylamine", r"\textit{N}-methylmethanamine"),
       (molecules.structure("structures/trimethylamine.yaml"), 11.3, "trimethylamine", r"\textit{N},\textit{N}-dimethylmethanamine"))


@figure("f4-09-amine-row", size=(FULL, 2.15), aspect="auto", kind="structure",
        alt="Four molecules with all atoms as letters. Ammonia has three hydrogens at the nitrogen. In methylamine one of "
            "them is replaced by a carbon, in dimethylamine two, in trimethylamine three. The systematic names are "
            "methanamine, N-methylmethanamine and N,N-dimethylmethanamine.")
def amine_row(c):
    page(c, FULL, 2.15)
    for k, (mol, x, old, new) in enumerate(ROW):
        d = whole(c, mol, (x, 3.55), 0.78)
        n = next(i + 1 for i, a in enumerate(d.mol.atoms) if a.symbol == "N")
        assert sum(d.mol.atoms[m - 1].symbol == "C" for m in d.mol.neighbours(n)) == k
        glow(c, d, [n], KINDS["amine"].colour, 0.26)
        c.text((x, 1.65), rf"\strut {old}")
        c.text((x, 1.1), rf"\strut {new}", color="mutedtext", size="footnotesize", box=text_size(new.replace(r"\textit", ""), "footnotesize"))
        c.text((x, 0.5), rf"\strut {k} carbon{'s' * (k != 1)} at N", color=COUNT)
