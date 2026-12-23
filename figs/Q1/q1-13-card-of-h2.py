"""Q1, Chapter 13, fig:scf-card-of-h2. The seven numbers of H2 at 1.4 bohr."""
from _q1_13 import FULL, H2, ONE, SIX, TWO, card, frame, np, nucleus, num, page, phi, tint, R

from chb.figlib import figure


@figure("q1-13-card-of-h2", size=(FULL, 2.4), kind="drawing",
        alt="A card for H2 at a distance of 1.4 bohr. Left, two equal functions on two protons. Then the overlap S, 0.6593; H eleven minus 1.1204 and H twelve minus 0.9584; "
            "and four pushes: one one bar one one 0.7746, one one bar two two 0.5697, one two bar one two 0.2970, one one bar one two 0.4441.")
def h2(c):
    page(c, FULL, 2.4)
    card(c, 0.1, 0.1, 13.36, 6.0, color="ink", fill=tint("#0EA5E9", 0.94), r=0.2, width=1.0)
    c.label((0.45, 5.5), r"\mathrm{H}_2", pos="right", size="large", gap=0)
    c.label((13.0, 5.5), r"R = 1.4\ a_0", pos="left", gap=0)
    c.segment((0.4, 5.05), (13.05, 5.05), color="muted", width=0.6)
    f = frame(c, (-2, 3.4), (0, 0.8), (0.4, 1.6, 4.6, 4.1))
    x = np.linspace(-2, 3.4, 200)
    for shift, colour in ((0, ONE), (1.4, TWO)):
        c.path(f.pts(x, phi(2, x - shift + R)), color=colour, width=1.5)
    c.segment(f(-2, 0), f(3.4, 0), color="muted", width=0.7)
    for p in (0, 1.4):
        nucleus(c, f(p, 0), "H", r=0.17)
    c.label(f(-0.55, 0.55), r"\phi_1", pos="left", color=ONE)
    c.label(f(1.95, 0.55), r"\phi_2", pos="right", color=TWO)
    c.label((2.5, 0.85), r"\zeta_1 = \zeta_2 = 1.24", pos="center")
    for i, (name, key) in enumerate((("S", "S"), ("H_{11}", "H11"), ("H_{12}", "H12"))):
        y = 4.3 - 1.1 * i - (0.25 if i else 0)
        c.label((5.3, y), name, pos="right", gap=0)
        c.label((8.0, y), num(H2[key]), pos="left", gap=0)
    c.segment((5.2, 3.62), (8.1, 3.62), color="muted", width=0.5)
    c.segment((8.6, 0.6), (8.6, 4.7), color="muted", width=0.5)
    values = []
    for i, key in enumerate(("11|11", "11|22", "12|12", "11|12")):
        y = 4.3 - 0.95 * i
        c.polygon([(9.0, y - 0.17), (9.34, y - 0.17), (9.34, y + 0.17), (9.0, y + 0.17)], color=None, fill=tint(SIX[key], 0.45))
        c.label((9.65, y), f"({key})", pos="right", gap=0)
        c.label((12.95, y), num(H2[key]), pos="left", gap=0)
        values.append(round(H2[key], 4))
    assert values == [0.7746, 0.5697, 0.2970, 0.4441] and round(H2["S"], 4) == 0.6593 and abs(H2["22|22"] - H2["11|11"]) < 1e-9
