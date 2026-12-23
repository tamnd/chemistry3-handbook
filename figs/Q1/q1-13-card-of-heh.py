"""Q1, Chapter 13, fig:scf-card-of-heh. The ten numbers of HeH+ and the two functions they come from."""
from _q1_13 import CARD, FULL, HEH, ONE, SIX, TWO, R, card, frame, np, nucleus, num, page, phi, tint

from chb.figlib import figure

PUSHES = ("11|11", "22|22", "11|22", "12|12", "11|12", "22|12")


@figure("q1-13-card-of-heh", size=(FULL, 2.9), kind="drawing",
        alt="A card for HeH plus. Left, the two functions along the axis: a high narrow one at He and a lower wide one at H, 1.4632 bohr away. Then the overlap S, 0.4508; "
            "the energies of one electron, H eleven minus 2.6527, H twelve minus 1.3472, H twenty-two minus 1.7318; and the six pushes 1.3072, 0.7746, 0.6057, 0.1773, 0.4373 and 0.3118.")
def heh(c):
    page(c, FULL, 2.9)
    card(c, 0.1, 0.1, 13.36, 7.25, color="ink", fill=tint("#D97706", 0.94), r=0.2, width=1.0)
    c.label((0.45, 6.75), r"\mathrm{HeH}^+", pos="right", size="large", gap=0)
    c.label((13.0, 6.75), rf"R = {R}\ a_0", pos="left", gap=0)
    c.segment((0.4, 6.3), (13.05, 6.3), color="muted", width=0.6)
    f = frame(c, (-1.5, 3.6), (0, 1.5), (0.4, 1.9, 4.6, 5.5))
    x = np.linspace(-1.5, 3.6, 200)
    for which, colour in ((1, ONE), (2, TWO)):
        c.path(f.pts(x, phi(which, x)), color=colour, width=1.5)
    assert phi(1, 0) < 1.5
    c.segment(f(-1.5, 0), f(3.6, 0), color="muted", width=0.7)
    nucleus(c, f(0, 0), "He", r=0.2)
    nucleus(c, f(R, 0), "H", r=0.17)
    c.label(f(0.33, 1.15), r"\phi_1", pos="right", color=ONE)
    c.label(f(R + 0.45, 0.55), r"\phi_2", pos="right", color=TWO)
    c.label((0.5, 1.05), r"\zeta_1 = 2.0925", pos="right", gap=0, color=ONE)
    c.label((2.8, 1.05), r"\zeta_2 = 1.24", pos="right", gap=0, color=TWO)
    for i, (name, key) in enumerate((("S", "S"), ("H_{11}", "H11"), ("H_{12}", "H12"), ("H_{22}", "H22"))):
        y = 5.4 - 1.1 * i - (0.25 if i else 0)
        c.label((5.3, y), name, pos="right", gap=0)
        c.label((8.0, y), num(HEH[key]), pos="left", gap=0)
    c.segment((5.2, 4.72), (8.1, 4.72), color="muted", width=0.5)
    c.segment((8.6, 1.0), (8.6, 5.9), color="muted", width=0.5)
    for i, key in enumerate(PUSHES):
        y = 5.4 - 0.83 * i
        c.polygon([(9.0, y - 0.17), (9.34, y - 0.17), (9.34, y + 0.17), (9.0, y + 0.17)], color=None, fill=tint(SIX[key], 0.45))
        c.label((9.65, y), f"({key})", pos="right", gap=0)
        c.label((12.95, y), num(HEH[key]), pos="left", gap=0)
    assert [CARD[k] for k in ("S", "H11", "H12", "H22", *PUSHES)] == [0.4508, -2.6527, -1.3472, -1.7318, 1.3072, 0.7746, 0.6057, 0.1773, 0.4373, 0.3118]
