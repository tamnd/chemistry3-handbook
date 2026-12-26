"""P7, Chapter 6, fig:ent-slope-of-g. Two sides of a reaction lose Gibbs energy at two rates."""

from _p7 import page
from _p7_06 import CELLS, F, ROOM, graph, say, table

from chb.figlib import FULL, figure

LEFT = table("H2(g)", "S") / 2 + table("AgCl(cr)", "S")
RIGHT = sum(table(k, "S") for k in ("Ag(cr)", "H+(aq)", "Cl-(aq)"))
assert (round(LEFT, 1), round(RIGHT, 1)) == (161.5, 99.0)


def upper(t):
    return -LEFT * (t - ROOM) / 1000


def lower(t):
    return CELLS["silver"].g - RIGHT * (t - ROOM) / 1000


@figure("p7-06-slope-of-g", size=(FULL, 2.8), kind="graph",
        alt="Two falling lines of the Gibbs energy against the temperature from 0 to 60 degrees Celsius. The upper line, hydrogen and silver chloride, falls faster than the lower one, "
            "silver and the two ions. The gap is 23.0 kilojoules for each mole at 0 degrees Celsius and 19.3 at 60.")
def slopes(c):
    page(c, FULL, 2.8)
    f = graph(c, (0, 60), (-28, 8), (1.7, 1.25, 12.6, 6.2), (0, 10, 20, 30, 40, 50, 60), (-20, -10, 0), "temperature, °C", "Gibbs energy, kJ/mol", yl=["−20", "−10", "0"])
    f.curve(upper, 0, 60, width=1.8, color="ink")
    f.curve(lower, 0, 60, width=1.8, color="accent")
    say(c, f(27, 1.8), "hydrogen and silver chloride: 161.5 J/(K mol)", pos="right", gap=0)
    say(c, f(25, -25.6), "silver and the two ions: 99.0 J/(K mol)", pos="center", gap=0, color="accent")
    for t in (5, 55):
        a, b = upper(t), lower(t)
        c.arrow(f(t, a - 0.4), f(t, b + 0.4), width=0.9, both=True)
        say(c, f(t, (a + b) / 2), f"{(a - b) * 1e6 / F:.0f} mV", pos="right" if t < 30 else "left", gap=4)
