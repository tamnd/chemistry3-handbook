"""P2, Chapter 10, fig:sto-three-numbers. From the three numbers of a water analysis to the fullness and to the gas."""

from _p2_10 import CARBONATE, CLEAR, MARK, STONE, tint

from chb.figlib import FULL, figure


def plate(c, x, y, w, words, fill, second=None):
    h = 1.9 if second else 1.4
    c.path([(x, y - h / 2), (x + w, y - h / 2), (x + w, y + h / 2), (x, y + h / 2)], closed=True, color="ink", width=0.7, fill=fill)
    if second:
        c.text((x + w / 2, y + 0.42), words)
        c.text((x + w / 2, y - 0.45), second)
    else:
        c.text((x + w / 2, y), words)


@figure("p2-10-three-numbers", size=(FULL, 2.7), kind="drawing",
        alt="On the left the three numbers of the analysis: calcium, hydrogencarbonate and pH. Hydrogencarbonate and pH "
            "together lead to the carbonate. Calcium and carbonate lead to omega, how full the river is of stone. "
            "Hydrogencarbonate and pH also lead to the pressure of carbon dioxide.")
def three_numbers(c):
    c.text((3.2, 9.0), "from the analysis")
    c.text((13.4, 9.0), "you compute")
    c.text((23.0, 9.0), "what it says")
    a, b, d = 7.2, 4.4, 1.6
    plate(c, 0.2, a, 6.0, "calcium", CLEAR)
    plate(c, 0.2, b, 6.0, "hydrogencarbonate", CLEAR)
    plate(c, 0.2, d, 6.0, "pH", CLEAR)
    plate(c, 11.0, b, 4.8, "carbonate", tint(CARBONATE, 0.45), "the hidden ion")
    plate(c, 20.0, a, 6.4, "$\\Omega$", tint(STONE, 0.7), "is it full of stone?")
    plate(c, 20.0, d, 6.4, "$p$", "#E4E7EA", "is it full of gas?")
    c.arrow((6.2, a), (20.0, a), color="muted", width=1.2)
    c.arrow((6.2, b), (11.0, b), color="muted", width=1.2)
    c.path([(6.2, d + 0.3), (9.0, d + 0.3), (9.0, b)], color="muted", width=1.2)
    c.arrow((13.4, b + 0.95), (13.4, a), color="muted", width=1.2)
    c.arrow((6.2, d - 0.3), (20.0, d - 0.3), color="muted", width=1.2)
    c.path([(7.6, b), (7.6, d - 0.3)], color="muted", width=1.2)
    c.circle((13.4, a), 0.14, color=None, fill=MARK)
    c.circle((9.0, b), 0.14, color=None, fill=MARK)
    c.circle((7.6, d - 0.3), 0.14, color=None, fill=MARK)
    c.text((17.6, a + 0.6), "$K_\\mathrm{sp}$")
    c.text((10.0, b + 0.6), "$K_\\mathrm{a2}$")
    c.text((13.4, d + 0.4), "$K_\\mathrm{a1}$, $K_\\mathrm{H}$")
