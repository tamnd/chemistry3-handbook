"""P8, Chapter 10, fig:stl-lab-expected. How deep the cup is clear, by the formula."""

from _p8_10 import BLUE, ORANGE, STRUT, TEAL, Paper, dot, fall, grain, page, says, way, words

from chb.figlib import figure

COLD, HEAVY = 1.0016e-3, 1500 - 998


@figure("p8-10-lab-expected", size=(5.3, 3.1), kind="graph", aspect="auto",
     alt="Three straight lines from the origin: the way of a grain of starch against the minutes, up to 6 cm. A grain of 24 µm has fallen 6 cm in 6 minutes, one of 15.5 µm in 15 minutes, and one of 9.8 µm in 38 minutes.")
def lab_expected(c):
    page(c, 5.3, 3.1)
    p = Paper(c, (1.8, 12.7), (1.5, 6.7), (0, 60), (0, 6.6))
    p.bottom([0, 10, 20, 30, 40, 50, 60], "time, minutes", grid=True)
    p.left([0, 1, 2, 3, 4, 5, 6], "way of a grain, cm", grid=True)
    for d, n, col, dash in ((24.25e-6, ["24 µm:", "6 min"], BLUE, "solid"), (15.5e-6, ["15.5 µm:", "15 min"], TEAL, "dashed"), (9.76e-6, ["9.8 µm:", "38 min"], ORANGE, "dash dot")):
        u = fall(d, HEAVY, COLD) * 6000
        end = 6 / u
        p.curve(lambda t, u=u: u * t, 0, end, color=col, width=2.0, dash=dash)
        q = p.at(end, 6)
        dot(c, q, "dot", col)
        words(c, q[0] + 0.2, q[1] - 0.45, n, pos="right", colour=col)
    assert [round(6 / (fall(d, HEAVY, COLD) * 6000)) for d in (24.25e-6, 15.5e-6, 9.76e-6)] == [6, 15, 38]
    c.segment(p.at(0, 6), p.at(60, 6), color="muted", width=1.0, dash="dashed")
    c.text((p.at(60, 6)[0], p.at(0, 6.32)[1]), STRUT + "the floor of the cup", pos="left", color="mutedtext", gap=0, size="small")
    says(c, 13.2, 7.35, "computed for single balls, not measured")
