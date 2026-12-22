"""F4, Chapter 6, fig:dep-hidden. One wedge is enough: the hidden hydrogen goes the other way."""

from _f4_06 import hand, page

from chb.figlib import FULL, figure, molecules


@figure("f4-06-hidden-hydrogen-depth", size=(FULL, 1.85), aspect="auto", kind="structure",
        alt="L-Alanine three times. A skeleton with one full wedge to NH2. The same carbon with its groups in letters, where the "
            "hydrogen is still missing. The same with a broken wedge to the hydrogen, on the side away from you.")
def hidden_hydrogen_depth(c):
    page(c, FULL, 1.85)
    mol = molecules.structure("structures/alanine-l.yaml")
    d = molecules.skeletal(c, mol, at=(1.0, 2.95), bond=0.95)
    assert d.at[2][1] < d.at[1][1]
    hand(c, (6.3, 2.95), {"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (270, "w")}, want="L", size=1.0)
    hand(c, (10.9, 2.95), {"CH3": (150, "-"), "COOH": (30, "-"), "NH2": (242, "w"), "H": (298, "h")}, want="L", size=1.0, stress=("H",))
    for x, words in ((1.9, "what is printed"), (6.4, "with its groups"), (10.9, "with its hydrogen")):
        c.text((x, 0.75), words, color="mutedtext")
    for x in (4.0, 8.6):
        c.arrow((x - 0.35, 2.75), (x + 0.35, 2.75), color="muted")
