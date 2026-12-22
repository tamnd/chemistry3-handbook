"""F4, Chapter 8, fig:chn-hydrogen-count. From methane to 2-methylpropane, one carbon with two hydrogens at a time."""

from _f4_chain import COUNT, MARK, page
from _f4_skel import whole

from chb.figlib import FULL, figure, molecules

FOUR = tuple(molecules.structure(p) for p in ("structures/methane.yaml", "structures/ethane.yaml", "structures/propane.yaml",
                                              "structures/2-methylpropane.yaml"))
for n, mol in enumerate(FOUR, 1):
    assert (mol.counts["C"], mol.counts["H"]) == (n, 2 * n + 2)


@figure("f4-08-hydrogen-count", size=(FULL, 2.3), aspect="auto", kind="structure",
        alt="Methane, ethane, propane and 2-methylpropane with all their atoms. An arrow with plus CH2 leads from each to the next. The counts of "
            "hydrogen are 4, 6, 8 and 10.")
def hydrogen_count(c):
    page(c, FULL, 2.3)
    xs = (1.0, 4.2, 7.75, 11.6)
    for n, (mol, x) in enumerate(zip(FOUR, xs, strict=True), 1):
        whole(c, mol, (x, 3.7), bond=0.7)
        c.text((x, 0.95), rf"\strut {n} C, {mol.counts['H']} H", color=COUNT)
    for a, b in ((2.05, 2.7), (5.65, 6.2), (9.4, 9.95)):
        c.arrow((a, 3.7), (b, 3.7), color=MARK, width=1.0)
        c.text(((a + b) / 2, 1.95), r"\strut $+\mathrm{CH_2}$", color=MARK)
