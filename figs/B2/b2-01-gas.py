"""B2, Chapter 1: the gases that go in and out, the ratio of the two, and three fuels as three lines."""

from _b2_01 import CO2, FAT, FULL, GREY, HEAT, INK, NARROW, O2, SUGAR, Plot, figure, near, page, rect, tint, words
from chb.figlib.particles import molecule

MIX = 16 / 23                             # the ratio of palmitic acid


@figure("b2-01-gas-in-gas-out", size=(FULL, 2.7), kind="particles",
        alt="Four rows of small molecules. Glucose: six of oxygen in, six of carbon dioxide out. Palmitic acid: 23 of oxygen in, 16 of carbon dioxide out, and then seven empty rings with the words: seven became water.")
def gases(c):
    page(c, FULL, 2.7)
    rows = (("glucose", SUGAR, 5.6), ("palmitic acid", FAT, 2.5))
    for (name, ink, y) in rows:
        key = "palmitic acid" if name != "glucose" else name
        a, b = O2[key], CO2[key]
        words(c, 0.2, y + 0.75, name + (": 6 in, 6 out" if a == 6 else ": 23 in, 16 out"), ink, pos="right")
        words(c, 1.0, y, r"$\mathrm{O_2}$ in", pos="center")
        words(c, 1.0, y - 0.95, r"$\mathrm{CO_2}$ out", pos="center")
        for k in range(a):
            molecule(c, (2.35 + 0.475 * k, y), "O2", 0.115, 90)
        for k in range(b):
            molecule(c, (2.35 + 0.475 * k, y - 0.95), "CO2", 0.115, 90)
        for k in range(b, a):
            c.circle((2.35 + 0.475 * k, y - 0.95), 0.15, color=GREY, width=0.9, dash="dashed")
    assert O2["palmitic acid"] - CO2["palmitic acid"] == 7
    words(c, 2.35 + 0.475 * 19, 0.75, "seven became water", GREY)


@figure("b2-01-ratio-line", size=(FULL, 2.7), kind="graph",
        alt="A graph. Across is the ratio of the gases from 0.70 to 1.00, up is the share of the oxygen that goes to sugar, from 0 to 1. A straight line goes from the corner below on the left, only fat, to the corner above on the right, only sugar. At the ratio 0.85 dashed lines lead to the share 0.5.")
def ratio(c):
    page(c, FULL, 2.7)
    p = Plot(c, (1.7, 1.3, 12.6, 6.0), (0.70, 1.00), (0, 1))
    p.axes([0.70, 0.75, 0.80, 0.85, 0.90, 0.95, 1.00], [0, 0.25, 0.5, 0.75, 1], "ratio of the gases, RQ", "share of the oxygen that goes to sugar", fx="{:.2f}", grid=True)
    p.points([0.70, 1.00], [0, 1], SUGAR, 2.0)
    near((0.85 - 0.70) / 0.30, 0.50, 2)
    p.upright(0.85, 0, 0.5)
    p.level(0.5, 0.70, 0.85)
    p.dots([0.85], [0.5], 2.4, SUGAR)
    p.text(0.858, 0.44, "half and half", pos="right")
    p.text(0.735, 0.06, "only fat", FAT, pos="right")
    p.text(0.965, 0.95, "only sugar", SUGAR, pos="left")


@figure("b2-01-check-ratio", size=(NARROW, 2.5), kind="graph",
        alt="Pairs of bars for three mixtures, in moles. Mixture 1: 20 of oxygen in, 15.2 of carbon dioxide out. Mixture 2: 20 in, 20 out. Mixture 3: 20 in, 18.2 out.")
def three(c):
    page(c, NARROW, 2.5)
    p = Plot(c, (1.3, 1.1, 11.8, 5.3), (0, 3), (0, 20))
    p.axes((), (0, 5, 10, 15, 20), "", "gas, mol", grid=True)
    for k, out in enumerate((15.2, 20.0, 18.2)):
        for at, v, ink, form in ((0.32, 20.0, HEAT, r"$\mathrm{O_2}$"), (0.68, out, INK, r"$\mathrm{CO_2}$")):
            u, w = p.u(k + at), 0.5
            rect(c, u - w, p.v(0), u + w, p.v(v), tint(ink, 0.6), ink, 0.8)
            words(c, u, p.v(0) + 0.4, form)
            words(c, u, p.v(v) - 0.3, f"{v:.1f}" if v != 20 else "20")
        words(c, p.u(k + 0.5), 0.6, f"mixture {k + 1}")


@figure("b2-01-problem-three-fuels", size=(FULL, 3.0), kind="graph",
        alt="A graph of the carbon dioxide that comes out against the oxygen that goes in, both from 0 to 25 moles. Three straight lines start at zero. One reaches 25, one 17.4 and one 16.7. An open ring stands at 20.0 in and 16.1 out, between the first line and the second.")
def fuels(c):
    page(c, FULL, 3.0)
    p = Plot(c, (1.4, 1.3, 12.2, 6.8), (0, 25), (0, 25))
    p.axes(range(0, 26, 5), range(0, 26, 5), "oxygen in, mol", "carbon dioxide out, mol", grid=True)
    near(25 * MIX, 17.4, 1)
    near(25 * 2 / 3, 16.7, 1)
    for name, k in (("glucose", 1), ("palmitic acid", MIX), ("ethanol", 2 / 3)):
        assert abs(CO2[name] / O2[name] - k) < 1e-9
        p.points([0, 25], [0, 25 * k], INK, 1.4)
    p.dots([20.0], [16.1], 2.6, HEAT, hollow=True)
    p.text(20.6, 17.6, "invented", GREY, pos="right")
