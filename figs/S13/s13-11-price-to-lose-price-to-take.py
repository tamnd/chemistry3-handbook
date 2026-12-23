"""S13, Chapter 11, fig:fam-price-to-lose-price-to-take. What the outer electron of sodium costs, and what chlorine gives back when it takes one."""

from _s13 import page
from _s13_11 import SALT, SOFT, TAKE, card

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

LOSE = {s: card(s).price for s in ("Na", "Cl")}
BACK = {s: TAKE[s] for s in ("Na", "Cl")}
assert round(LOSE["Na"] - BACK["Cl"], 2) == 1.53 and round(LOSE["Cl"] - BACK["Na"], 1) == 12.5


@figure("s13-11-price-to-lose-price-to-take", size=(FULL, 2.7), kind="graph",
        alt="Two bar charts in electronvolts for sodium and chlorine. On the left stands the price to lose one electron: sodium 5.14 and chlorine 13.01. On the right stands what comes back when the atom "
            "takes one electron: sodium 0.55 and chlorine 3.61.")
def prices(c):
    page(c, FULL, 2.7)
    for x0, title, values in ((1.4, "price to lose one", LOSE), (8.2, "comes back for taking one", BACK)):
        f = ph.Frame(c, (0.3, 2.7), (0, 14), box=(x0, 0.95, x0 + 4.9, 5.7))
        f.axes("", r"\text{energy}", "", r"\text{eV}", xticks=(1, 2), xticklabels=[r"\text{sodium}", r"\text{chlorine}"], yticks=(0, 5, 10), grid=True)
        for k, (s, colour) in enumerate((("Na", SOFT), ("Cl", SALT)), 1):
            v = values[s]
            c.path([f(k - 0.27, 0), f(k + 0.27, 0), f(k + 0.27, v), f(k - 0.27, v)], closed=True, color="ink", width=0.8, fill=tint(colour, 0.45))
            c.label(f(k, v), f"{v:.2f}", pos="above", size="footnotesize", gap=3, tick=True)
        c.text((x0 + 2.7, 6.45), title, pos="center")
