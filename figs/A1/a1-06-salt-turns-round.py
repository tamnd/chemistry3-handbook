"""A1, Chapter 6, fig:act-turns. The mean activity coefficient of table salt, with hydrochloric acid and potassium nitrate."""

from _a1_06 import GREY, ONE, STRUT, TWO, W, measured, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("a1-06-salt-turns-round", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The mean activity coefficient against the molality from 0 to 6.1 mol/kg. Thirty dots for table salt fall from 1 to 0.655 at 1.2 mol/kg and rise to 1.0. The thin line of hydrochloric "
            "acid turns earlier and leaves the picture, the thin line of potassium nitrate only falls.")
def turns(c):
    page(c, FULL, 2.9)
    f = ph.Frame(c, (0, 6.5), (0.2, 1.4), box=(1.4, 1.15, W - 0.5, 6.5))
    f.axes("", "", xticks=range(7), yticks=(0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4), yticklabels=("0.2", "0.4", "0.6", "0.8", "1.0", "1.2", "1.4"), grid=True)
    c.text((7.2, 0.3), STRUT + "mol of salt for each kg of water", color="mutedtext")
    c.text((1.4, 6.95), r"$\gamma_\pm$", pos="right", gap=0)
    c.path([f(0, 1), f(6.5, 1)], color=GREY, width=0.9, dash="dashed")
    for name, ink in (("hcl", GREY), ("kno3", GREY)):
        ms, gs = measured(name)
        way = [(0, 1)] + [(m, g) for m, g in zip(ms, gs, strict=True) if g <= 1.4 and m <= 6.5]
        c.path(f.pts(*zip(*way, strict=True)), color=ink, width=1.2)
    c.text(f(2.35, 1.13), STRUT + "hydrochloric acid", pos="left", color="mutedtext")
    c.text(f(3.5, 0.255), STRUT + "potassium nitrate", pos="right", color="mutedtext")
    ms, gs = measured("nacl")
    assert len(ms) == 30 and min(gs) == 0.655
    c.path(f.pts([0, *ms], [1, *gs]), color=ONE, width=1.0)
    for m, g in zip(ms, gs, strict=True):
        c.circle(f(m, g), 0.085, n=18, fill=ONE, color="white", width=0.5)
    c.text(f(4.2, 0.79), STRUT + "table salt", pos="below right", color=ONE)
    low = f(1.2, 0.655)
    c.arrow(low + (0.75, -0.95), low + (0.08, -0.14), color=TWO, width=1.0)
    c.text(low + (0.8, -1.05), STRUT + "lowest: 0.655 at 1.2", pos="right", color=TWO, gap=1)
    c.text(f(6.144, gs[-1]), "1.004", pos="above", color=ONE)
