"""B2, Chapter 12: empty axes with the two best cases."""

from _b2_12 import GREY, graph, page, words

from chb.figlib import FULL, figure

H = 3.1


@figure("b2-12-data-photons-and-carbon", size=(FULL, H), aspect="auto", kind="graph",
        alt="Axes with the photons that were taken up, 0 to 16 mol, and the CO2 that was caught, 0 to 2 mol. Two grey lines go from the origin: one CO2 for 8 photons, which "
            "reaches 2 at 16, and one CO2 for 9 photons a little below it. There is room for the points of the reader.")
def axes(c):
    page(c, FULL, H)
    f = graph(c, (0, 16), (0, 2.0), (1.3, 1.2, 11.2, 7.0), tuple(range(0, 17, 2)), (0, 0.5, 1.0, 1.5, 2.0), "photons that the plants took up, mol", "CO₂ that they caught, mol",
              yl=("0", "0.5", "1.0", "1.5", "2.0"))
    for n, dash in ((8, "solid"), (9, "dashed")):
        c.segment(f(0, 0), f(16, 16 / n), color=GREY, width=1.6, dash=dash)
        x, y = f(16, 16 / n)
        words(c, x + 0.15, y, f"{n} photons", GREY, "right")
