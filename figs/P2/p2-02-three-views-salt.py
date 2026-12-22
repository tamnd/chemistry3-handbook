"""P2, Chapter 2, fig:sol-three-views-salt. Salt in water, before and after, in three views."""

from _p2_02 import CLEAR, SOLID, anion, cation, glass, places, tint, view_box, water

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

PAIRS = 6
DISSOLVES = ch.equation({"NaCl": 1}, {"Na+": 1, "Cl-": 1}, {"NaCl": "s", "Na+": "aq", "Cl-": "aq"})


@figure("p2-02-three-views-salt", size=(FULL, 3.5), kind="three-views",
        alt="Two rows of three pictures. Before: salt crystals lie on the floor of a glass of water; a block of six "
            "sodium ions and six chloride ions, alternating, beside water; the formula NaCl, s. After: the glass is "
            "clear; the same twelve ions are apart, with water between them; the ions of sodium and of chloride, aq.")
def three_views_salt(c):
    for x, words in ((2.9, "what you see"), (12.3, "what the particles do"), (22.4, "what the symbols say")):
        c.text((x, 16.4), words)
    for y, after in ((9.4, False), (1.2, True)):
        glass(c, 0.9, y, 4.0, 5.8, 0.78, fill=CLEAR)
        c.text((2.9, y - 0.75), "after stirring" if after else "before")
        view_box(c, 7.6, y - 0.3, 17.0, y + 5.9)
        if after:
            radii = [0.42] * PAIRS + [0.6] * PAIRS + [0.38] * 18
            spots = places(7.7, y - 0.2, 16.9, y + 5.8, radii, seed=8, gap=0.1)
            for k, p in enumerate(spots[2 * PAIRS:]):
                water(c, p, 0.24, 77 * k)
            for p in spots[:PAIRS]:
                cation(c, p, 0.42)
            for p in spots[PAIRS:2 * PAIRS]:
                anion(c, p, 0.6)
        else:
            for q in ((1.8, 0.16), (2.3, 0.16), (2.8, 0.16), (3.3, 0.16), (3.8, 0.16), (2.55, 0.47), (3.05, 0.47)):
                c.polygon([(q[0] - 0.2, y + q[1] - 0.14), (q[0] + 0.2, y + q[1] - 0.14), (q[0] + 0.2, y + q[1] + 0.16),
                           (q[0] - 0.2, y + q[1] + 0.16)], fill=tint(SOLID, 0.75), width=0.5)
            for i in range(4):
                for j in range(3):
                    p = (8.4 + 1.04 * i, y + 0.45 + 1.04 * j)
                    (cation(c, p, 0.42) if (i + j) % 2 else anion(c, p, 0.6))
            radii = [0.38] * 12
            for k, p in enumerate(places(12.5, y - 0.2, 16.9, y + 5.8, radii, seed=4, gap=0.1)
                                  + places(7.7, y + 3.2, 12.4, y + 5.8, [0.38] * 6, seed=2, gap=0.1)):
                water(c, p, 0.24, 77 * k)
    c.label((22.4, 12.2), ch.tex("NaCl", "s"))
    c.label((22.4, 4.9), DISSOLVES.split("\\longrightarrow")[1])
    c.arrow((22.4, 11.2), (22.4, 5.9), width=1.0)
    c.text((22.7, 8.6), "in water", pos="right")
    cation(c, (8.0, -0.6 - 0.6), 0.42)
    c.text((8.6, -1.2), "sodium ion", pos="right", gap=0)
    anion(c, (13.4, -1.2), 0.6)
    c.text((14.2, -1.2), "chloride ion", pos="right", gap=0)
    water(c, (19.3, -1.2), 0.24, 0)
    c.text((19.9, -1.2), "water", pos="right", gap=0)
    c.text((24.7, -1.2), "not to scale", color="muted")
