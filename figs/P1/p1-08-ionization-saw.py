"""P1, Chapter 8, fig:pul-ionization-saw. The first ionization energies of H to Ca, with the two dips of each row."""

from _p1_08 import FIRST, LEFT, PUSH, ROW

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

DIPS = (("Be", "B"), ("N", "O"), ("Mg", "Al"), ("P", "S"))
assert all(FIRST[a] > FIRST[b] for a, b in DIPS)


@figure("p1-08-ionization-saw", size=(FULL, 3.1), kind="graph",
        alt="The first ionization energy of the elements hydrogen to calcium in electronvolts. It climbs along each row, from "
            "5.4 at lithium to 21.6 at neon and from 5.1 at sodium to 15.8 at argon, and falls back at the start of the next "
            "row. In both rows it steps down from the second to the third element and from the fifth to the sixth.")
def saw(c):
    f = ph.Frame(c, (0, 20.6), (0, 26), box=(0, 0, 11.6, 5.2))
    f.axes("", r"E_\mathrm{i}", "", "eV", xticks=range(1, 21), yticks=range(0, 26, 5), grid=False,
           xticklabels=[rf"\smash[b]{{\mathrm{{{s}}}}}" for s in ROW])
    f.curve((list(range(1, 21)), [FIRST[s] for s in ROW]), color=LEFT, width=1.1)
    for a, b in DIPS:
        z = ROW.index(a) + 1
        f.curve(((z, z + 1), (FIRST[a], FIRST[b])), color=PUSH, width=2.2)
    for z, s in enumerate(ROW, 1):
        c.point(f(z, FIRST[s]), color=PUSH if any(s == b for _, b in DIPS) else LEFT, r=2.2)
    for s, pos in (("He", "above"), ("Ne", "above"), ("Ar", "above"), ("Li", "below"), ("Na", "below"), ("K", "below")):
        c.label(f(ROW.index(s) + 1, FIRST[s]), f"{FIRST[s]:.1f}", pos=pos, gap=4, size="footnotesize", tick=True)
    c.text(f(5.6, 17.6), "the steps down", pos="center", color=PUSH)
    c.arrow(f(5.3, 16.6), f(4.75, 9.9), color=PUSH, width=0.7)
    c.arrow(f(6.6, 16.6), f(7.35, 14.7), color=PUSH, width=0.7)
