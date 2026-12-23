"""P3, Chapter 9, fig:ice-two-planes. The potentials of ice and of water as two sheets over temperature and pressure."""

from _p3_09 import ICE, STRUT, WATER, tint

from chb.figlib import FULL, figure

# x is the temperature from -4 to 2 degrees, y the pressure from 0 to 400 bar, z the potential against water at 0 degrees and 1 bar
MORE = 10                                 # how many times too large the difference between ice and water is drawn


def spot(t, p, phase):
    base = -63.3 * t + 1.802 * p
    more = MORE * (22.0 * t + 0.163 * p) if phase == "ice" else 0.0
    return 0.95 * (t + 1), 4.6 * (p - 200) / 400, (base + more) / 430 + 1.6


def edge(p):
    """Where the two sheets cut each other."""
    return -0.163 * p / 22.0


def floor(t, p):
    x, y, _ = spot(t, p, "water")
    return x, y, -2.1


@figure("p3-09-two-planes-cross", size=(FULL, 3.5), aspect="equal", kind="graph", view=(-62.0, 20.0),
        alt="A floor with temperature to the right and pressure to the back. Over it hang two sheets, one for ice and one for water, that cut each other in a line. Ice is lower on the cold side and water on the warm side. The shadow of the line on the floor "
            "leans to the cold side as the pressure grows, and it divides the floor into a part for ice and a part for water.")
def planes(c):
    assert round(edge(400), 2) == -2.96
    c.path([floor(-4, 0), floor(edge(0), 0), floor(edge(400), 400), floor(-4, 400)], closed=True, fill=tint(ICE, 0.86), color=None)
    c.path([floor(edge(0), 0), floor(2, 0), floor(2, 400), floor(edge(400), 400)], closed=True, fill=tint(WATER, 0.86), color=None)
    c.path([floor(-4, 0), floor(2, 0), floor(2, 400), floor(-4, 400)], closed=True, color="muted", width=0.8)
    for p in (0, 400):
        c.path([spot(edge(p), p, "water"), floor(edge(p), p)], color="muted", width=0.7, dash="dashed")
    c.path([floor(edge(0), 0), floor(edge(400), 400)], color="ink", width=2.2)
    for phase, col in (("ice", ICE), ("water", WATER)):
        c.polygon3([spot(-4, 0, phase), spot(2, 0, phase), spot(2, 400, phase), spot(-4, 400, phase)], fill=col, k=0.62, opacity=0.8, edge=col, width=1.0)
    c.segment3(spot(edge(0), 0, "water"), spot(edge(400), 400, "water"), color="ink", width=2.2)
    c.text(floor(-3.2, 40), STRUT + "ice", color=ICE)
    c.text(floor(0.9, 200), STRUT + "water", color=WATER)
    c.text(spot(2, 330, "ice"), STRUT + "sheet of ice", color=ICE, pos="right", gap=4)
    c.text(spot(2, 60, "water"), STRUT + "sheet of water", color=WATER, pos="right", gap=4)
    c.text(floor(-1, 0), STRUT + "temperature", color="mutedtext", pos="below", gap=6)
    c.text(floor(2, 200), STRUT + "pressure", color="mutedtext", pos="right", gap=5)
    c.text(floor(edge(0), 0), STRUT + "0 °C", color="ink", pos="below right", gap=3)
