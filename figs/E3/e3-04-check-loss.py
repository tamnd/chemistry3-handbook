"""E3, Chapter 4, fig:egg-check-loss. Beef fillet, day 1: mass lost and length lost at four temperatures. Data of vaskoska2020."""

from _e3_04 import FULL, MEASURED, WATER, Plot, figure, page, table

MASS, SHORT = [9.4, 16.8, 28.0, 32.0], [2.1, 6.9, 22.7, 31.4]


@figure("e3-04-check-loss", size=(FULL, 2.8), aspect="auto", kind="graph",
        alt="Percent lost against temperature for beef fillet at 50, 60, 70 and 80 degrees Celsius. Mass, filled dots: 9.4, 16.8, "
            "28.0 and 32.0 percent. Length, open rings: 2.1, 6.9, 22.7 and 31.4 percent.")
def loss(c):
    t = [50, 60, 70, 80]
    rows = [r for r in table("cooking-loss", "beef") if float(r["mass_lost_percent"]) in MASS and float(r["shorter_percent"]) in SHORT]
    assert [(float(r["temperature_c"]), float(r["mass_lost_percent"]), float(r["shorter_percent"])) for r in rows] == list(zip(t, MASS, SHORT, strict=True)), rows
    page(c, FULL, 2.8)
    p = Plot(c, (1.4, 1.15, 12.9, 6.1), (46, 86), (0, 38))
    p.axes(t, range(0, 31, 10), "temperature / °C", "lost / percent")
    for y in (10, 20, 30):
        p.level(y, width=0.4)
    p.points(t, MASS, MEASURED, 1.2)
    p.points(t, SHORT, WATER, 1.2, "dashed")
    p.dots(t, MASS, 3.4, MEASURED)
    p.dots(t, SHORT, 3.4, WATER, hollow=True)
    p.text(57.5, 21.0, "mass", pos="left")
    p.text(66.5, 11.0, "length", pos="right", color=WATER)
