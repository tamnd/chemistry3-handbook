"""O3, Chapter 3: butane shares."""

from _o3_03 import ROOM, two_forms
from _o3_03_draw import FULL, page, axes, EMPTY_INK, FULL_INK, GREY, np, words, figure


@figure("o3-03-butane-shares", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="The share of anti butane against the temperature from 100 to 1000 kelvin for two gaps. For 3.8 kilojoules per "
            "mole it falls from 0.98 to 0.44, with 0.70 at 298 kelvin, for 2.8 from 0.94 to 0.41, with 0.61 at 298 kelvin. A "
            "dashed line at one third is the limit.")
def butane_shares(c):
    page(c, FULL, 2.4)
    at = axes(c, (1.5, 12.9, 1.15, 5.45), (100, 1000), (0, 1), [100, 300, 500, 700, 900], [0, 0.2, 0.4, 0.6, 0.8, 1], "temperature, K", "share of anti", ywords=["0", "0.2", "0.4", "0.6", "0.8", "1.0"])
    c.segment(at(100, 1 / 3), at(1000, 1 / 3), color=GREY, width=0.8, dash="dashed")
    words(c, at(985, 0)[0], at(0, 0.26)[1], "one third: all valleys alike", "mutedtext", pos="left")
    t = np.linspace(100, 1000, 181)
    for gap, ink, dash, dy in ((3.8, FULL_INK, "solid", 0.33), (2.8, EMPTY_INK, "dashed", -0.33)):
        c.path([at(u, two_forms(gap, u)) for u in t], color=ink, width=1.6, dash=dash)
        p = at(ROOM, two_forms(gap))
        c.circle(p, 0.085, fill="white", color=ink, width=1.2)
        words(c, p[0] + (0.25 if dy > 0 else -0.2), p[1] + dy, f"{two_forms(gap):.2f} at 298 K", ink, pos="right" if dy > 0 else "left")
    words(c, at(640, 0)[0], at(0, 0.64)[1], "gap 3.8 kJ/mol", FULL_INK, pos="right")
    words(c, at(640, 0)[0], at(0, 0.41)[1], "gap 2.8 kJ/mol", EMPTY_INK, pos="left")
