"""E2, Chapter 9: the molecules. The strong form of chlorine in water and its ion, and the way from a piece of brown matter to
trichloromethane."""

from _e2_09 import (
    BACK,
    COMPUTED,
    FINE,
    FULL,
    INK,
    LIFE,
    SOIL,
    STUFF,
    figure,
    formula,
    math,
    np,
    page,
    tint,
    words,
)
from chb.figlib import elements, models, molecules

COLOURS = "real"


@figure("e2-09-hocl-model", size=(FULL, 2.3), kind="molecule-3d",
        alt="Two ball and stick models. Left, HOCl: a green chlorine ball, a red oxygen ball and a small white hydrogen ball in a bent chain, with the words no charge. Right, the ion without the hydrogen ball, with a minus sign, and the words one negative charge.")
def acid(c):
    page(c, FULL, 2.3)
    c.fixed = 1.0
    s, y = 1.15, 3.4
    mol = molecules.structure("structures/hypochlorous-acid.yaml")
    turned = [(0.25 - p[1], p[0] - 0.04, p[2]) for p in mol.record["space"]["xyz"]]        # the bond O to Cl lies level
    models.molecule(c, mol, turn=0, tilt=0, scale=s, at=(3.3, y), xyz=turned)
    d = 1.697 * s                                                   # the length of the O to Cl bond, as in the acid
    x = 9.6
    c.segment((x, y), (x + d, y), color=INK, width=1.1)
    for symbol, u in (("O", x), ("Cl", x + d)):
        elements.atom(c, (u, y), symbol, s * models.radius(symbol), "symbol")
    words(c, x - 0.75, y + 0.65, "$-$", STUFF, size="large")
    c.arrow((5.7, y + 0.12), (8.0, y + 0.12), color=INK, width=1.3)
    c.arrow((8.0, y - 0.12), (5.7, y - 0.12), color=INK, width=1.3)
    words(c, 6.85, y + 0.55, r"gives $\mathrm{H^+}$ to water", size=FINE)
    words(c, 6.85, y - 0.55, "takes it back", size=FINE)
    for u, name, text, color in ((3.3, "hypochlorous acid, HOCl", "no charge: it gets into a germ", COMPUTED), (10.55, r"the ion, $\mathrm{OCl^-}$", "one negative charge: most stays outside", STUFF)):
        words(c, u, 1.35, name)
        words(c, u - (0.35 if u > 5 else 0), 0.75, text, color, size=FINE)


@figure("e2-09-humus-and-chlorine", size=(FULL, 2.5), kind="structure",
        alt="Left, a ring of six carbon atoms with an OH group and an acid group, inside a pale brown cloud, with dashed lines that lead on to more rings. An arrow with the words chlorine and many steps. Right, the formula of trichloromethane: one carbon atom with three chlorine atoms and a hydrogen atom.")
def humus(c):
    page(c, FULL, 2.5)
    a = np.linspace(0, 2 * math.pi, 90, endpoint=False)
    c.polygon([(3.1 + 2.75 * math.cos(t) * (1 + 0.05 * math.sin(5 * t)), 3.45 + 2.2 * math.sin(t) * (1 + 0.07 * math.cos(4 * t))) for t in a], color=None, fill=tint(SOIL, 0.85), layer=BACK)
    drawn = formula(c, "salicylic-acid", 3.1, 3.45, 0.8)
    for i, j in ((6, 4), (7, 9)):                                  # from two corners of the ring to the next pieces
        p, q = drawn.atom(i), drawn.atom(j)
        u = (p - q) / np.linalg.norm(p - q)
        c.segment(tuple(p), tuple(p + 1.0 * u), color=SOIL, width=1.3, dash="dashed")
    words(c, 3.1, 0.75, "a piece of brown matter")
    words(c, 3.1, 0.3, "the dashed lines lead on to more", SOIL, size=FINE)
    c.arrow((6.2, 3.45), (9.4, 3.45), color=INK, width=1.8)
    words(c, 7.8, 3.95, "chlorine", LIFE)
    words(c, 7.8, 2.95, "many steps")
    molecules.lewis(c, molecules.structure("structures/trichloromethane.yaml"), at=(11.1, 3.6), bond=0.95)
    words(c, 11.2, 0.75, r"trichloromethane, $\mathrm{CHCl_3}$")
    words(c, 11.2, 0.3, "one of many small ends", SOIL, size=FINE)
