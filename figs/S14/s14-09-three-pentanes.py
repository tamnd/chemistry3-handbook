"""S14, Chapter 9, fig:gec-three-pentanes. Three molecules C5H12, from long to round, with their boiling points."""

from _s14 import MARK, page
from _s14_09 import celsius, mol

from chb.figlib import FULL, figure, models

THREE = (("pentane", "pentane", 2.4, 0, 8), ("2-methylbutane", "2-methylbutane", 7.1, 20, 15), ("2,2-dimethylpropane", "2-2-dimethylpropane", 11.3, 25, 15))
assert [f"{celsius(n) + 1e-9:.0f}" for n, *_ in THREE] == ["36", "28", "10"]
for _, _file, *_ in THREE:
    assert mol(_file).formula == "C5H12"


@figure("s14-09-three-pentanes", size=(FULL, 2.0), kind="molecule-3d",
        alt="Three models of molecules with 5 carbon and 12 hydrogen atoms. Pentane is a long chain and boils at 36 °C. 2-Methylbutane has a branch and boils at 28 °C. "
            "2,2-Dimethylpropane has the shape of a cross and boils at 10 °C.")
def pentanes(c):
    page(c, FULL, 2.0)
    for name, file, x, turn, tilt in THREE:
        models.molecule(c, mol(file), turn=turn, tilt=tilt, scale=0.62, at=(x, 3.2))
        c.text((x, 1.0), name, size="small")
        c.text((x, 0.45), f"{celsius(name) + 1e-9:.0f} °C", color=MARK)
