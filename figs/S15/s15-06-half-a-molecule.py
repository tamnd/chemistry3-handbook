"""S15, Chapter 6, fig:lou-half-a-molecule. Octane with twelve and a half molecules of oxygen, and the same line times two."""

from _s15 import MARK, page
from _s15_06 import atoms, eq, mol, parse, write

from chb.figlib import FULL, figure

ONE, TWO = "C8H18 + 12.5 O2 -> 8 CO2 + 9 H2O", "2 C8H18 + 25 O2 -> 16 CO2 + 18 H2O"
assert [atoms(parse(t)[1])["O"] for t in (ONE, TWO)] == [25, 50]


@figure("s15-06-half-a-molecule", size=(FULL, 2.0), kind="drawing",
        alt="The line C8H18 plus 12.5 O2 to 8 CO2 plus 9 H2O, with twelve pairs of balls and one single ball of oxygen. An arrow, times two. Then the line 2 C8H18 plus 25 O2 to 16 CO2 plus 18 H2O, with twenty-five pairs.")
def f(c):
    page(c, FULL, 2.0)
    write(c, 6.0, 4.6, eq(ONE), "Large")
    write(c, 6.0, 1.45, eq(TWO), "Large")
    for k in range(12):
        mol(c, 0.8 + 0.62 * k, 3.75, "O2", 0.15)
    mol(c, 0.65 + 0.62 * 12, 3.75, "O", 0.15)
    c.text((10.9, 3.75), "twelve and a half", color="mutedtext")
    for k in range(25):
        mol(c, 0.5 + 0.41 * k, 0.6, "O2", 0.1)
    c.text((12.0, 0.6), "twenty-five", color="mutedtext")
    c.arrow((6.0, 3.25), (6.0, 2.1), color=MARK, width=1.6)
    c.text((6.3, 2.7), "all times two", pos="right", color=MARK)
