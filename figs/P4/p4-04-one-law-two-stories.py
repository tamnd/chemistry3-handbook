"""P4, Chapter 4, fig:ste-two-stories. H2 and I2 in one step, or over two iodine atoms: the same rate law."""

from _p4_04 import BACK, FORWARD, FULL, HIDDEN, card, mol, page, pt, step, tint, to

from chb.figlib import figure


@figure("p4-04-one-law-two-stories", size=(FULL, 2.75), kind="particles",
        alt="Left, one step: a molecule of H2 and a molecule of I2 give two HI. Right, two steps: I2 opens into two atoms and closes again, and H2 meets two iodine atoms and gives two HI. Under both the same law: the rate is a constant "
            "times H2 times I2.")
def stories(c):
    page(c, FULL, 2.75)
    pt.conserved({"H2": 1, "I2": 1}, {"HI": 2})
    c.text((3.2, 6.65), "the molecules meet", pos="center")
    step(c, 0.1, 5.4, 6.2, 0.8, 1, "H2 + I2 -> 2HI")
    r = 0.26
    mol(c, 1.0, 3.7, "H2", r, 90)
    mol(c, 1.75, 3.7, "I2", r, 90)
    to(c, 2.5, 3.3, 3.7)
    mol(c, 4.3, 4.05, "HI", r)
    mol(c, 4.3, 3.3, "HI", r)
    c.segment((6.7, 0.9), (6.7, 6.8), color="muted", width=0.5, dash="dashed")
    c.text((10.2, 6.65), "the atoms do it", pos="center", color=HIDDEN)
    step(c, 7.1, 5.4, 6.2, 0.8, 1, "I2 <=> 2I", r"\text{fast}")
    step(c, 7.1, 3.0, 6.2, 0.8, 2, "H2 + 2I -> 2HI", r"\text{slow}")
    mol(c, 8.3, 4.6, "I2", r)
    c.arrow((9.0, 4.68), (9.7, 4.68), width=1.0, color=FORWARD)
    c.arrow((9.7, 4.5), (9.0, 4.5), width=1.0, color=BACK)
    mol(c, 10.3, 4.6, "I", r)
    mol(c, 11.1, 4.6, "I", r)
    mol(c, 7.75, 2.2, "I", r)
    mol(c, 8.35, 2.2, "H2", r, 90)
    mol(c, 8.95, 2.2, "I", r)
    to(c, 9.5, 10.2, 2.2)
    mol(c, 11.0, 2.2, "HI", r)
    mol(c, 12.2, 2.2, "HI", r, 180)
    card(c, 0.1, 0.25, 6.3, 1.2, FORWARD, tint(FORWARD, 0.94))
    c.label((3.2, 0.72), r"r = k_1\,[\mathrm{H_2}][\mathrm{I_2}]", pos="center")
    card(c, 7.1, 0.25, 13.3, 1.2, FORWARD, tint(FORWARD, 0.94))
    c.label((10.2, 0.72), r"r = k_3K_\mathrm{d}\,[\mathrm{H_2}][\mathrm{I_2}]", pos="center")
