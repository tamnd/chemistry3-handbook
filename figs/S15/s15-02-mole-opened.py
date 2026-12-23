"""S15, Chapter 2, fig:doz-mole-opened. One molecule, a dozen and a mole of oxygen, and the atoms in them."""

from _s15 import MARK, page, table
from _s15_02 import N_A, sci

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

assert 2 * 12 == 24 and sci(2 * N_A) == r"1.20 \times 10^{24}"


def pair(c, x, y):
    ch.molecule(c, (x - 1.05, y), "O2", r=0.27)
    c.label((x + 0.35, y), r"1\ \mathrm{O_2}", pos="center")


def single(c, x, y):
    for d in (-1.35, -0.7):
        ch.molecule(c, (x + d, y), "O", r=0.27)
    c.label((x + 0.5, y), r"2\ \mathrm{O}", pos="center")


@figure("s15-02-mole-opened", size=(FULL, 2.2), kind="particles",
        alt="A table with molecules of oxygen on the left and atoms of oxygen on the right. One molecule has 2 atoms. A dozen, 12 molecules, have 24 atoms. "
            "6.02 times ten to the 23 molecules have 1.20 times ten to the 24 atoms. So 1 mol of O2 has 2 mol of O.")
def three(c):
    page(c, FULL, 2.2)
    x = r"$\times\ 2$"
    table(c, 0.05, 5.5, (3.0, 4.2, 1.6, 4.5),
          [("one", pair, x, single), ("a dozen", r"$12\ \mathrm{O_2}$", x, r"$24\ \mathrm{O}$"),
           ("the number", rf"${sci(N_A)}\ \mathrm{{O_2}}$", x, rf"${sci(2 * N_A)}\ \mathrm{{O}}$"),
           ("in moles", r"$1\ \mathrm{mol}\ \mathrm{O_2}$", x, r"$2\ \mathrm{mol}\ \mathrm{O}$")],
          heads=("how many", "molecules", "", "atoms"), high=(1.35, 0.95, 0.95, 1.15), head=0.65, colours=(None, None, None, MARK))
