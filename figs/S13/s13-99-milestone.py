"""S13, The milestone, fig:s13-milestone. Germanium under a coin, with the cards of its four neighbours around it."""

from _s13 import page, tile
from _s13_00 import coin
from _s13_08_table import CLASSES, METAL
from _s13_cards import card
from chb.figlib import FULL, figure

H = 3.55
SAY = {"Si": (("SiO_2", "SiCl_4"), "2, 8, 4"), "Ga": (("Ga_2O_3", "GaCl_3"), "2, 8, 18, 3"), "As": (("As_2O_5", "AsCl_3"), "2, 8, 18, 5"),
       "Sn": (("SnO_2", "SnCl_4"), "2, 8, 18, 18, 4")}
AT = {"Si": (5.1, 6.15), "Ga": (0.35, 3.15), "As": (9.85, 3.15), "Sn": (5.1, 0.15)}
for _s, (_, _shells) in SAY.items():
    assert sum(int(k) for k in _shells.split(",")) == card(_s).Z


@figure("s13-99-milestone", size=(FULL, H), aspect="auto", kind="map",
        alt="A coin with a question mark on the place 32, and four cards around it. Above: silicon, 14, mass 28.085, density 2.33, SiO2, SiCl4, shells 2, 8, 4. "
            "Left: gallium, 31, mass 69.723, density 5.907, Ga2O3, GaCl3, shells 2, 8, 18, 3. Right: arsenic, 33, mass 74.922, density 5.78, As2O5, AsCl3, "
            "shells 2, 8, 18, 5. Below: tin, 50, mass 118.71, density 7.287, SnO2, SnCl4, shells 2, 8, 18, 18, 4.")
def cross(c):
    page(c, FULL, H)
    for s, (x, y) in AT.items():
        g, ((oxide, chloride), rings) = card(s), SAY[s]
        tile(c, x, y, s, "metal" if CLASSES[s] == METAL else "between", top=str(g.Z), w=1.15, h=2.6)
        rows = [f"{g.mass:.3f}", f"{g.density:.3f}", rf"\mathrm{{{oxide}}},\ \mathrm{{{chloride}}}", rings]
        for k, words in enumerate(rows):
            c.label((x + 1.28, y + 2.25 - 0.68 * k), words, pos="right", size="small", gap=0)
    coin(c, 6.55, 4.45, 1.05)
    for k, words in enumerate(("1  mass of an atom, in u", "2  density, in g/cm³", "3  oxide, chloride", "4  shells")):
        c.text((0.35, 8.4 - 0.55 * k), words, pos="right", size="small", gap=0, color="muted")
