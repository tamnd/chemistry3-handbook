"""F4, Chapter 7, fig:arr-proton-step. The hydroxide ion takes the proton of acetic acid, with two curved arrows."""

from _f4_arrows import arrow, outer, put
from _f4_tags import page

from chb.figlib import FULL, figure, molecules

H = 1.45


@figure("f4-07-proton-step", size=(FULL, H), aspect="auto", kind="mechanism",
        alt="On the left acetic acid and a hydroxide ion with two curved arrows: from a lone pair of the hydroxide ion to the "
            "hydrogen atom of the acid group, and from the bond of oxygen and hydrogen to the oxygen atom. On the right the acetate "
            "ion and a water molecule.")
def proton_step(c):
    page(c, FULL, H)
    step = molecules.mechanism("mechanisms/ethanoic-acid-hydroxide.yaml")
    assert [outer(s.mol) for s in step.states] == [32, 32] and [s.mol.charge for s in step.states] == [-1, -1]
    y = 1.95
    d, _ = put(c, step, 1, 0.2, y, bond=0.92, letters=(1,))
    x = d.box[2] + 0.25
    arrow(c, "one-way", (x, y), 0.75)
    put(c, step, 2, x + 1.05, y, bond=0.92, letters=(1,))
    c.text((d.box[0] + 1.3, 0.35), "24 + 8 electrons, charge $-1$", color="muted", pos="right", gap=0)
    c.text((x + 2.2, 0.35), "24 + 8 electrons, charge $-1$", color="muted", pos="right", gap=0)
