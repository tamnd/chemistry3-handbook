"""S13, Chapter 9, fig:mos-order-by-mass-or-charge. The first sixty places, filled in the order of the mass. The still picture of
interactive/order-by-mass-or-charge."""

from _s13_09 import MASS, RED, SYMBOL

from chb.figlib import BACK, FILL, FULL, figure, tint
from chb.figlib.ptable import cell

LIST = [SYMBOL[z] for z in range(1, 61)]
KNOWN = sorted((s for s in LIST if s in MASS), key=lambda s: MASS[s])
KNOWN.insert(42, "Tc")                # no mass in nature: it stays in its place
MOVED = {s for s, t in zip(KNOWN, LIST) if s != t}
assert MOVED == {"Ar", "K", "Co", "Ni", "Te", "I"}


@figure("s13-09-order-by-mass-or-charge", size=(FULL, 2.9), kind="periodic-table",
        alt="The periodic table up to place 60, filled in the order of the mass. Six cells are red: potassium stands in the column of the noble gases and argon under sodium, nickel before cobalt, iodine under selenium and tellurium under bromine. All the others stand where they stand today.")
def table(c):
    c.view(0.2, 18.8, -9.1, 0.0)
    for s, t in zip(KNOWN, LIST):
        x, y = cell(t)
        hot = s in MOVED
        c.path([(x - 0.5, y - 0.5), (x + 0.5, y - 0.5), (x + 0.5, y + 0.5), (x - 0.5, y + 0.5)], closed=True, color=RED if hot else "muted", width=1.5 if hot else 0.5,
               fill=tint(RED, 0.75) if hot else "white", layer=FILL if hot else BACK)
        c.label((x, y), rf"\smash{{\mathrm{{{s}}}}}\vphantom{{\mathrm{{H}}}}", pos="center", size="footnotesize", tick=True)
    c.text((7.5, -1.4), "order: the mass", pos="center", color=RED)
    c.text((7.5, -2.35), "six cells stand in a wrong place", pos="center")
