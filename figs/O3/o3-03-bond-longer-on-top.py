"""O3, Chapter 3: bond longer on top."""

from _o3_03 import table
from _o3_03_draw import FULL, page, axes, computed, EMPTY_INK, FULL_INK, words, figure


@figure("o3-03-bond-longer-on-top", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Two small graphs over the angle from 0 to 60 degrees, computed. The C-C bond falls from 153.9 picometres on top "
            "to 152.4 in the gap form. The C-H bonds rise from 108.36 on top to 108.48 in the gap form.")
def bond_longer_on_top(c):
    page(c, FULL, 2.55)
    rows = [r for r in table("turn") if r["method"] == "HF"]
    for x0, key, lim, ticks, name, ink, words_ in ((1.5, "cc_angstrom", (152.2, 154.0), [152.5, 153, 153.5, 154], "C$-$C bond, pm", EMPTY_INK, ["152.5", "153.0", "153.5", "154.0"]), (8.35, "ch_angstrom", (108.34, 108.50), [108.35, 108.4, 108.45, 108.5], "C$-$H bonds, pm", FULL_INK, ["108.35", "108.40", "108.45", "108.50"])):
        at = axes(c, (x0, x0 + 4.75, 1.15, 5.7), (0, 60), lim, [0, 20, 40, 60], ticks, "angle, degrees", name, ywords=words_)
        pts = sorted((float(r["turn_deg"]), 100 * float(r[key])) for r in rows)
        c.path([at(u, v) for u, v in pts], color=ink, width=1.1)
        for u, v in pts:
            computed(c, *at(u, v), colour=ink)
    words(c, 6.2, 5.1, "0: on top", "mutedtext", pos="left")
    words(c, 13.05, 1.75, "60: gap form", "mutedtext", pos="left")
