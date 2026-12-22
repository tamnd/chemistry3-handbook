"""F1, Chapter 3, fig:bal-titration-choice. The volume of permanganate that each of the four equations asks for."""

from _f1_03 import FAMILY, PURPLE, RED

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as pl

COLOURS = "real"   # dark mode of the site keeps them
MMOL = 10.0 * 0.100
VOLUMES = [MMOL * -nu[0] / -nu[1] / 0.0200 for nu in FAMILY.values()]
assert [f"{v:.1f}" for v in VOLUMES] == ["100.0", "33.3", "20.0", "14.3"]


@figure("f1-03-titration-choice", size=(FULL, 2.2), kind="graph",
        alt="Four horizontal bars for the volume of permanganate. The first equation asks for 100 mL, the second for 33.3, the third for 20.0 and the "
            "fourth for 14.3 mL. The third is marked.")
def titration_choice(c):
    f = pl.Frame(c, (0, 110), (0, 4), box=(0, 0, 15, 5.4))
    for x in (0, 20, 40, 60, 80, 100):
        c.segment(f(x, 0), f(x, 4), color="light", width=0.7)
        c.label(f(x, 0), str(x), pos="below", gap=4)
    for i, (v, name) in enumerate(zip(VOLUMES, ("first: 1 to 2", "second: 3 to 2", "third: 5 to 2", "fourth: 7 to 2"), strict=True)):
        lo, hi = f(0, 3.75 - i), f(v, 3.25 - i)
        c.polygon([lo, (hi[0], lo[1]), hi, (lo[0], hi[1])], fill=tint(PURPLE, 0.1 if i == 2 else 0.6), color=PURPLE, width=1.0)
        y = f(0, 3.5 - i)[1]
        c.text((-0.3, y), name, pos="left", gap=0, color=RED if i == 2 else "ink")
        c.label((hi[0] + 0.25, y), rf"{v:.1f}\text{{ mL}}" if i else r"100\text{ mL}", pos="right", gap=0)
    c.text(f(55, 0), "permanganate from the burette, mL", pos="below", gap=20)
    c.view(-3.9, 16.4, -1.4, 5.6)
