"""F4, Chapter 7, fig:arr-ammonia-and-water. Another base and another acid, with the same two arrows."""

from _f4_arrows import arrow, outer, put
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

H = 1.35


@figure("f4-07-ammonia-and-water", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="Ammonia and water with two curved arrows: from the lone pair of nitrogen to a hydrogen atom of water, and from the bond "
            "of oxygen and hydrogen to the oxygen atom. The balance arrow. The ammonium ion and a hydroxide ion.")
def ammonia_and_water(c):
    page(c, FULL, H)
    m = molecules.mechanism("mechanisms/ammonia-and-water.yaml")
    assert [outer(s.mol) for s in m.states] == [16, 16] and [s.mol.charge for s in m.states] == [0, 0]
    y = 1.8
    d, _ = put(c, m, 1, 0.3, y, bond=1.1)
    arrow(c, "both-ways", (d.box[2] + 0.55, y), 1.0)
    put(c, m, 2, d.box[2] + 2.1, y, bond=1.1)
