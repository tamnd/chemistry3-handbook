"""P2, Chapter 2, fig:sol-grams-to-charge. The ions of 1 kg of sea water by their mass and by their charge."""

from _p2_02 import tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch
from chb.figlib import elements as el
from chb.figlib import physics as pl

# mass in 1 kg of sea water in g, molar mass, charge: the table of lab:sol-charge-balance (ioc2010, Table D.3)
IONS = (("Cl-", 19.353, 35.45, 1), ("Na+", 10.781, 22.990, 1), ("SO4^2-", 2.712, 96.06, 2), ("Mg^2+", 1.284, 24.305, 2),
        ("Ca^2+", 0.412, 40.078, 2), ("K+", 0.399, 39.098, 1))
CHARGE = [1000 * m / big * z for _, m, big, z in IONS]
assert [round(q) for q in CHARGE] == [546, 469, 56, 106, 21, 10]
COLOUR = {"Cl-": "Cl", "Na+": "Na", "SO4^2-": "S", "Mg^2+": "Mg", "Ca^2+": "Ca", "K+": "K"}


@figure("p2-02-grams-to-charge", size=(FULL, 2.3), panels=2, kind="graph",
        alt="Two bar charts of the same six ions in a kilogram of sea water. By mass sulfate, 2.7 grams, is twice as large as "
            "magnesium, 1.3 grams. By charge magnesium, 106 millimoles, is almost twice as large as sulfate, 56.")
def grams_to_charge(a, b):
    for c, values, top, title, form in ((a, [m for _, m, *_ in IONS], 22, "mass in g", "{:.1f}"), (b, CHARGE, 620, "charge in mmol", "{:.0f}")):
        f = pl.Frame(c, (0, 6), (0, top), box=(0, 0, 10.2, 4.3))
        f.axes("", "", xticks=[], yticks=[])
        for k, ((name, *_), v) in enumerate(zip(IONS, values, strict=True)):
            p, q = f(k + 0.18, 0), f(k + 0.82, v)
            c.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, width=0.5, fill=tint(el.colour(COLOUR[name]), 0.35))
            c.text(((p[0] + q[0]) / 2, q[1] + 0.35), form.format(v))
            c.label(((p[0] + q[0]) / 2, -0.55), ch.tex(name), pos="center")
        c.text((5.6, 4.7), title)
