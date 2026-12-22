"""P1, Chapter 14, fig:sti-three-pentanes. Three molecules of the formula C5H12, from long to round."""

from _p1_14 import celsius

from chb.figlib import FULL, figure, models, molecules

THREE = (("pentane", "pentane", 2.3, 0, 8), ("2-methylbutane", "2-methylbutane", 7.0, 20, 15),
         ("2,2-dimethylpropane", "2-2-dimethylpropane", 11.1, 25, 15))
assert [round(celsius(n), 1) for n, *_ in THREE] == [36.1, 27.9, 9.5]
for _, _file, *_ in THREE:
    assert molecules.structure(f"structures/{_file}.yaml").formula == "C5H12"


@figure("p1-14-three-pentanes", size=(FULL, 1.9), kind="molecule-3d",
        alt="Three models of molecules with five carbon and twelve hydrogen atoms. Pentane is a long chain and boils at "
            "36.1 degrees Celsius, 2-methylbutane has one branch and boils at 27.9, and 2,2-dimethylpropane is round like "
            "a ball and boils at 9.5.")
def three_pentanes(c):                                  # one unit is 1 cm
    for name, file, x, turn, tilt in THREE:
        models.molecule(c, molecules.structure(f"structures/{file}.yaml"), turn=turn, tilt=tilt, scale=0.62, at=(x, 2.5))
        c.text((x, 0.75), name)
        c.text((x, 0.2), f"{celsius(name):.1f} °C")
    c.view(0, 13.0, -0.1, 4.4)
