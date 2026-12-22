"""F2, Chapter 7, fig:cry-lab-five. Four solids, each as a share of its solubility at 80 degrees, from Seidell 1919."""

from _f2_07_curves import BENZOIC, BENZOIC_COLOUR, SALICYLIC, SALICYLIC_COLOUR, SALT, SALT_COLOUR, SUGAR, SUGAR_COLOUR, at

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SOLIDS = {"sugar": (SUGAR, SUGAR_COLOUR), "table salt": (SALT, SALT_COLOUR), "benzoic acid": (BENZOIC, BENZOIC_COLOUR), "salicylic acid": (SALICYLIC, SALICYLIC_COLOUR)}
SHARES = {name: 100 * at(rows, 20) / at(rows, 80) for name, (rows, _) in SOLIDS.items()}
assert {k: round(100 - v) for k, v in SHARES.items()} == {"sugar": 44, "table salt": 6, "benzoic acid": 89, "salicylic acid": 91}


@figure("f2-07-lab-five-shapes", size=(WIDE, 2.4), kind="graph",
        alt="Share of the solubility at 80 degrees, in percent, against temperature from 0 to 80 degrees. All four lines end at 100 percent. Table salt starts at 94 and sugar at 49. "
            "Benzoic and salicylic acid start near 6 and stay close together, below 30 percent until 50 degrees.")
def shapes(c):
    c.view(-1.6, 14.9, -1.5, 8.7)
    f = ph.Frame(c, (0, 80), (0, 110), box=(0, 0, 10.8, 7.4))
    f.axes("", "", xticks=range(0, 81, 20), yticks=range(0, 101, 20), grid=True, over=(0.3, 0.3))
    for rows, colour in SOLIDS.values():
        pts = [(t, 100 * g / at(rows, 80)) for t, g in rows if t <= 80]
        assert pts[-1][0] == 80
        f.curve(([t for t, _ in pts], [g for _, g in pts]), color=colour)
        for t, g in pts:
            c.circle(f(t, g), 0.09, fill=colour, color=None)
    for name, p in (("table salt", (30, 101)), ("sugar", (30, 67)), ("benzoic acid", (32, 28)), ("salicylic acid", (60, 14))):
        c.text(f(*p), name, gap=0, color=SOLIDS[name][1])
    c.text((0.15, 8.15), "percent of the value at 80 °C", pos="right", gap=0, size="small")
    c.text((10.8, -1.15), "temperature in °C", pos="left", gap=0, size="small")
