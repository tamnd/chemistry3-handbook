"""P3, Chapter 14, fig:cou-metals-in-history. The year of the oldest find against the temperature that the map asks for."""

from _p3_14 import COLOUR, FULL, coal, crossing, figure, gibbs, page, pl, words

H = 3.2
TIN = crossing(lambda t: gibbs("SnO2", t), coal, 700, 1000)
IRON = crossing(lambda t: gibbs("Fe0.947O", t), coal, 900, 1100)
FINDS = ((400, -5000, ["copper, Belovode,", "about 5000 BC"], "Cu2O"), (TIN, -4650, ["tin in bronze,", "about 4650 BC"], "SnO2"),
         (IRON, -2000, ["iron, Anatolia,", "after 2000 BC"], "Fe0.947O"), (2300, 1886, ["aluminium, 1886,", "with a current"], "Al2O3"))


@figure("p3-14-metals-in-history", size=(FULL, H), kind="graph",
        alt="A graph of the year against the lowest temperature at which carbon can take the oxygen. Copper stands at the left edge at 5000 BC, tin in bronze at 865 K and 4650 BC, iron at 994 K and 2000 BC, and aluminium far to the right near 2300 K "
            "and at 1886. The later a metal came, the higher the temperature.")
def history(c):
    page(c, FULL, H)
    f = pl.Frame(c, (400, 2600), (-6000, 2000), box=(1.9, 0.95, 12.4, 7.1))
    f.axes("T", r"\mathrm{year}", "K", "", xticks=range(400, 2601, 400), yticks=range(-6000, 2001, 2000),
           yticklabels=[r"6000\ \mathrm{BC}", r"4000\ \mathrm{BC}", r"2000\ \mathrm{BC}", "1", "2000"], over=0.25)
    for (t, year, text, oxide), (dx, dy) in zip(FINDS, ((60, 1500), (70, 0), (70, 0), (-70, 0)), strict=True):
        colour = COLOUR[oxide]
        c.points([f(t, year)], r=4, color=colour)
        words(c, f(t + dx, year + dy), text, pos="left" if dx < 0 else "right", colour=colour)
    words(c, f(1300, 300), ["no fire of carbon", "goes this far"], colour="mutedtext", size="footnotesize")
    c.arrow(f(1650, 300), f(1850, 300), color="muted", width=0.9)
