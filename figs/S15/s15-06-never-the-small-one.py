"""S15, Chapter 6, fig:lou-never-the-small-one. Water and hydrogen peroxide: one ball more, and another substance."""

from _s15 import COUNTS, MARK, page
from _s15_06 import fm, mol, write

from chb.figlib import FULL, figure


@figure("s15-06-never-the-small-one", size=(FULL, 1.75), kind="particles",
        alt="Left a molecule of water, H2O, with the words: water, you drink it. An arrow with the words one more O. Right a molecule of hydrogen peroxide, H2O2, with the words: hydrogen peroxide, nobody drinks it.")
def f(c):
    page(c, FULL, 1.75)
    for x, s, name, use in ((2.7, "H2O", "water", "you drink it"), (10.8, "H2O2", "hydrogen peroxide", "nobody may drink it")):
        mol(c, x, 2.35, s, 0.62)
        write(c, x, 3.95, fm(s, small=True), "LARGE")
        c.text((x, 0.95), name)
        c.text((x, 0.45), use, color=COUNTS if s == "H2O2" else "mutedtext")
    c.arrow((5.0, 2.35), (8.2, 2.35), color=MARK, width=1.4)
    c.text((6.6, 2.7), "one more atom of O", color=MARK)
    c.text((6.6, 1.95), "another substance", color=COUNTS)
