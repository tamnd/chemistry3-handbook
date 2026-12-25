"""P5, Chapter 1, fig:wlt-check-unit-slip. Four conversions, one of them wrong."""

from _p5_01 import FULL, GREY, box, figure, page, say, units

H = 1.6
CARDS = (("A", r"$5\ \text{µm} = 2000\ \text{cm}^{-1}$"), ("B", r"$1\ \text{eV} = 8066\ \text{cm}^{-1}$"),
         ("C", r"$2000\ \text{cm}^{-1} = 60\ \text{GHz}$"), ("D", r"$100\ \text{cm}^{-1} = 1.2\ \text{kJ/mol}$"))


@figure("p5-01-check-unit-slip", size=(FULL, H), kind="drawing",
        alt="Four cards. A: 5 micrometres are 2000 waves for each centimetre. B: 1 electronvolt is 8066 waves for each centimetre. C: 2000 waves for each centimetre are 60 gigahertz. D: 100 waves for each centimetre are 1.2 kilojoules for each mole.")
def draw(c):
    assert abs(units(2000)[0] - 5) < 1e-9 and abs(units(8066)[2] - 1) < 1e-3 and abs(units(2000)[1] - 60) < 0.1 and abs(units(100)[3] - 1.2) < 0.01
    page(c, FULL, H)
    for k, (name, words) in enumerate(CARDS):
        x, y = 3.5 + 6.7 * (k % 2), 3.05 - 2.0 * (k // 2)
        box(c, x, y, 6.2, 1.5, "", colour=GREY)
        say(c, x - 2.75, y, name, color="mutedtext", size="normalsize")
        say(c, x + 0.3, y, words, pos="center", size="normalsize")
