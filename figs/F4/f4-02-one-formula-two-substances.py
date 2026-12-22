"""F4, Chapter 2, fig:sym-two-substances. C2H6O twice: a liquid in a glass and a gas in a spray can."""

from _f4_signs import COUNT, STRUT, mass, page, tint
from _f4_skel import whole

from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch

COLOURS = "real"
ONE, TWO = molecules.structure("structures/ethanol.yaml"), molecules.structure("structures/dimethyl-ether.yaml")
assert ch.atoms_of(ONE.formula) == ch.atoms_of(TWO.formula) == {"C": 2, "H": 6, "O": 1}
assert f"{mass(ONE.formula):.2f}" == "46.07"


@figure("f4-02-one-formula-two-substances", size=(FULL, 2.6), aspect="auto", kind="structure",
        alt="Two panels with the same formula C2H6O and the same molar mass, 46.07 g/mol. Left: ethanol, a clear liquid in a glass "
            "beaker, boils at 78 degrees Celsius; oxygen at the end of the chain. Right: dimethyl ether, a gas in a spray can, boils "
            "at minus 25 degrees Celsius; oxygen between the two carbons.")
def one_formula_two_substances(c):
    page(c, FULL, 2.6)
    water = "#DCEBF5"
    for x0, mol, name, state, boils in ((0.1, ONE, "ethanol", "a liquid", r"78~{}^\circ\mathrm{C}"),
                                        (6.85, TWO, "dimethyl ether", "a gas", r"-25~{}^\circ\mathrm{C}")):
        c.rounded_rect(x0, 0.1, x0 + 6.5, 5.45, 0.15, color="light", width=1.0)
        whole(c, mol, (x0 + 4.35, 3.45), bond=0.82)
        c.text((x0 + 1.25, 4.75), STRUT + name)
        c.text((x0 + 1.25, 0.55), STRUT + state)
        c.text((x0 + 3.55, 1.3), STRUT + "boils at", color=COUNT)
        c.label((x0 + 5.0, 1.3), boils, pos="center", color=COUNT)
    x, y = 1.35, 1.25
    c.polygon([(x - 0.7, y), (x + 0.7, y), (x + 0.7, y + 1.3), (x - 0.7, y + 1.3)], fill=water, color=None)
    c.segment((x - 0.7, y + 1.3), (x + 0.7, y + 1.3), color="muted", width=0.9)
    c.path([(x - 0.82, y + 2.15), (x - 0.7, y + 2.05), (x - 0.7, y), (x + 0.7, y), (x + 0.7, y + 2.1)], width=1.6)
    for k in range(3):
        c.segment((x + 0.35, y + 0.35 + 0.35 * k), (x + 0.7, y + 0.35 + 0.35 * k), color="muted", width=0.9)
    x, y = 8.1, 1.05
    c.rounded_rect(x - 0.52, y, x + 0.52, y + 2.1, 0.12, fill=tint("muted", 0.72), width=1.4)
    c.polygon([(x - 0.46, y + 2.1), (x + 0.46, y + 2.1), (x + 0.22, y + 2.42), (x - 0.22, y + 2.42)], fill=tint("muted", 0.55), width=1.2)
    c.polygon([(x - 0.17, y + 2.42), (x + 0.17, y + 2.42), (x + 0.17, y + 2.75), (x - 0.17, y + 2.75)], fill="white", width=1.2)
    c.rounded_rect(x - 0.4, y + 0.55, x + 0.4, y + 1.5, 0.05, fill="white", width=0.8)
    c.text((x, y + 1.02), STRUT + "spray")
    c.label((5.1, 5.95), ch.tex("C2H6O"), pos="center")
    c.label((8.1, 5.95), r"46.07~\mathrm{g/mol}", pos="center")
