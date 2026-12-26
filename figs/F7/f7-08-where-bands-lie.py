"""F7, Chapter 8, fig:wig-where. The measured places of water, ammonia and methane on one ruler, stretches dark and bends light."""

from _f7 import page, row
from _f7_08 import MEASURED, MODEL, STRETCH, band, counted, fall, formula, ruler, stay_on

from chb.figlib import FULL, figure

LINES = (("H2O", "water"), ("NH3", "ammonia"), ("CH4", "methane"))
MOVED = {("water", 3657): -0.42, ("water", 3756): 0.42, ("ammonia", 3337): -0.42, ("ammonia", 3444): 0.42, ("methane", 2917): -0.3, ("methane", 3019): 0.3}


@figure("f7-08-where-bands-lie", size=(FULL, 2.8), kind="graph",
        alt="Three lines over a ruler of wavenumbers from 500 to 4000. Water has a light mark at 1595, row A1, and dark marks at 3657, A1, and 3756, B2. Ammonia has light marks at 950, A1, and 1627, E, and dark marks at 3337, A1, and 3444, E. Methane has light marks at 1306, T2, and 1534, E, and dark marks at 2917, A1, and 3019, T2. Between 1700 and 2900 there is nothing.")
def where(c):
    page(c, FULL, 2.8)
    x = None
    for k, (f, name) in enumerate(LINES):
        y = 5.35 - 1.75 * k
        x = ruler(c, 500, 4000, 1.6, 12.9, y, 500) if k == 2 else x
        if k < 2:
            c.segment((1.6, y), (12.9, y), width=1.1)
        g, _, places, sticks, *_ = MODEL[name]
        stretches = fall(g, stay_on(g, places[1:]))
        assert sum(counted(g, places)["rows"][3].values()) == sum(len(b) for b in MEASURED[name].values())
        c.label((0.75, y + 0.25), formula(f), pos="center")
        for r, bands in MEASURED[name].items():
            for j, v in enumerate(bands):
                at = 1.6 + 11.3 * (v - 500) / 3500
                band(c, at, y, "stretch" if j < stretches.get(r, 0) else "bend", 0.6, 0.12)
                c.label((at + MOVED.get((name, v), 0), y + 0.92), row(r), pos="center", size="small")
    c.label((7.25, 0.55), r"\text{wavenumber}\ /\ \mathrm{cm^{-1}}", pos="center", size="small")
    for at, kind, words in ((5.4, "bend", "bend"), (7.3, "stretch", "stretch")):
        band(c, at, 6.55, kind, 0.4, 0.12)
        c.text((at + 0.25, 6.75), words, pos="right", gap=0, size="small", color=STRETCH if kind == "stretch" else "ink")
