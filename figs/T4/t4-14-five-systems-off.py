"""T4, Chapter 14, fig:rtk-five-systems-off. Bhopal: five things that should have held, and what each of them did in that night, murthy2014 and wikipediabhopal2026."""

from _t4_14 import FULL, cross, figure, page, table

ROWS = (("What should have held", "What it is for", "In that night"), ("the gauges", "to see that something is wrong", "not reliable"), ("the cooling of the tank", "to win time", "switched off"),
        ("the washer for the gas", "to catch what escapes", "shut down for repair"), ("the flare", "to burn what escapes", "not in working order"), ("the siren of the town", "to tell the neighbours", "soon turned off"))


@figure("t4-14-five-systems-off", size=(FULL, 2.35), kind="drawing",
        alt="A table with five rows. The gauges were not reliable. The cooling of the tank was switched off. The washer for the gas was shut down for repair. The flare was not in working order. The siren of the town was turned off after a short time.")
def views(c):
    page(c, FULL, 2.35)
    table(c, 0.15, 5.75, (4.1, 4.75, 4.45), ROWS, h=0.85)
    for i in range(5):
        cross(c, 13.1, 4.9 - 0.425 - 0.85 * i + 0.0, 0.12)
