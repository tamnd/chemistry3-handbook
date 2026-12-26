"""B1, Chapter 7, fig:enz-problem-profile. The way without the enzyme, with three empty places to fill in."""

from _b1 import STRUT, page
from _b1_07 import GREY, graph, way
from chb.figlib import FULL, figure

START, TOP, END = 0, 95, -12                               # kJ/mol
PLACES = {3.0: r"\mathrm{ES}", 5.0: r"\mathrm{top}", 7.0: r"\mathrm{EP}"}


@figure("b1-07-problem-profile", size=(0.95 * FULL, 2.9), kind="graph",
        alt="Free energy in kilojoules per mole, from minus 40 to 100, against the way of the reaction. A grey curve goes from S at 0 over a top at 95 to "
            "P at minus 12. Three dotted columns with the names ES, top and EP wait for the values of the table.")
def draw(c):
    page(c, 0.95 * FULL, 2.9)
    at = graph(c, 1.5, 1.0, 10.7, 5.6, (0, 10), (-40, 100), (), range(-40, 101, 20), "way of the reaction", "free energy in kJ/mol",
               fy=lambda e: f"${e}$")
    for x, name in PLACES.items():
        c.segment(at(x, -40), at(x, 100), color="muted", width=0.9, dash="dotted")
        c.label((at(x, 0)[0], 1.0), name, pos="below", color="ink", gap=5)
    c.path(way([(1.4, START), (5.0, TOP), (8.6, END)], at), color=GREY, width=2.0)
    for x, e, name in ((1.0, START, "S"), (9.0, END, "P")):
        c.segment(at(x - 0.4, e), at(x + 0.4, e), color="ink", width=2.2)
        c.label(at(x, e), rf"\mathrm{{{name}}}", pos="below", gap=5)
    c.text(at(7.1, 80), STRUT + "without the enzyme", pos="right", color=GREY, gap=2)
