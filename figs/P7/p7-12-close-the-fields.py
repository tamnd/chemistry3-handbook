"""P7, Chapter 12, fig:pou-close-the-fields. The map of iron in four stages."""

from _p7 import page
from _p7_12 import IRON, STRUT, S, countries, draw, minus

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

STAGES = (("1. one level line", ("fe",)), ("2. an upright and a leaning line", ("fe", "up", "ion", "hem2")),
          ("3. magnetite cuts the corner", ("fe", "up", "ion", "hem2", "mag2", "magfe")), ("4. all seven", None))
NAMES = ((r"$\mathrm{Fe}$", (3, -0.8)), (r"$\mathrm{Fe^{2+}}$", (3.2, 0)), (r"$\mathrm{Fe^{3+}}$", (4.4, 1.12)), (r"$\mathrm{Fe_2O_3}$", (9, 0.6)), (r"$\mathrm{Fe_3O_4}$", (12.4, 0.02)))
CORNER = (IRON["hem2"] - IRON["fe"]) / 3 / S            # where the leaning line meets the level one without magnetite
assert round(CORNER, 2) == 9.01


@figure("p7-12-close-the-fields", size=(FULL, 3.6), kind="graph",
        alt="Four small maps. First one level line between iron and its ion. Then an upright line and a steep leaning line close the fields of the ions to the right. Then magnetite "
            "cuts off the corner with two lines. In the fourth map all seven borders stand, and the five fields have their names.")
def close(c):
    page(c, FULL, 3.6)
    for k, (title, names) in enumerate(STAGES):
        x, y = 1.2 + 6.55 * (k % 2), 5.2 - 4.45 * (k // 2)
        f = ph.Frame(c, (0, 14), (-1.0, 1.4), box=(x, y, x + 5.45, y + 3.0))
        ticks = (-1, 0, 1)
        f.axes("", "", "", "", xticks=(0, 7, 14), yticks=ticks, yticklabels=[minus(v, "g") for v in ticks], over=0.12, grid=False)
        if k == 3:
            countries(c, f)
        if k == 0:
            c.segment(f(0, IRON["fe"]), f(14, IRON["fe"]), width=1.4)
        elif k == 1:
            draw(c, f, names=("up", "ion"), width=1.4)
            c.path([f(0, IRON["fe"]), f(CORNER, IRON["fe"]), f(IRON["up"], IRON["ion"])], width=1.4)
        else:
            draw(c, f, names=names, width=1.4)
        c.text((x, y + 3.22), STRUT + title, pos="right", gap=4)
        for words, at in NAMES if k == 3 else NAMES[:2]:
            c.text(f(*at), words)
        if k > 0:
            c.segment(f(0.7, 1.12), f(3.2, 1.12), width=0.6, color="muted")
        if 0 < k < 3:
            c.text(f(*NAMES[3][1]), NAMES[3][0])
            c.text(f(*NAMES[2][1]), NAMES[2][0])
        if k > 1:
            c.segment(f(12.2, -0.15), f(11.6, -0.62), width=0.6, color="muted")
        if k == 2:
            c.text(f(*NAMES[4][1]), NAMES[4][0])
    c.text((7.0, 0.16), STRUT + "along the bottom: pH, up the side: potential against SHE, V", color="mutedtext")
