"""P1, Chapter 8, fig:pul-simulated-toothpicks. The finished relief from above, with simulated heights in mm."""

from _p1_08 import LEFT, PUSH
from _p1_08_relief import DIPS, GOT, NAMES, PLACE

from chb.figlib import FULL, figure, tint

DROP = [GOT[a] - GOT[b] for a, b in DIPS]
assert DROP == [2.0, 2.5, 3.5, 0.0] and GOT["He"] == max(GOT.values()) == 50.0 and GOT["Na"] == min(GOT.values()) == 10.0


@figure("p1-08-simulated-toothpicks", size=(FULL, 2.9), kind="map",
        alt="The slab of clay from above, with three rows of toothpicks in the places of the periodic table. Each disc carries a "
            "simulated height in millimetres, darker for higher. Helium has 50, hydrogen 27.5. The second row has 11, 19, 17, "
            "22.5, 29.5, 27, 34.5 and 43, the third 10, 15.5, 12, 17, 21, 21, 26 and 31.5. Arrows mark the steps from Be to B, "
            "N to O and Mg to Al, and a question mark stands between P and S.")
def plan(c):
    dx, dy = 1.42, 1.65
    c.rounded_rect(-0.85, -2 * dy - 0.85, 7 * dx + 0.85, 0.85, 0.25, fill=tint("#8C5A3C", 0.8), color="ink", width=0.8)
    at = {s: (PLACE[s][0] * dx, -PLACE[s][1] * dy) for s in NAMES}
    for s, (x, y) in at.items():
        k = 0.85 - 0.8 * (GOT[s] - 10) / 40
        c.circle((x, y + 0.1), 0.42, color=LEFT, fill=tint(LEFT, k), width=0.7)
        c.text((x, y + 0.1), f"{GOT[s]:g}", pos="center", gap=0, size="footnotesize", color="ink" if k > 0.35 else "white")
        c.text((x, y - 0.55), s, pos="center", gap=0, size="footnotesize")
    for (a, b), d in zip(DIPS, DROP, strict=True):
        x, y = (at[a][0] + at[b][0]) / 2, at[a][1] + 0.1
        if d:
            c.arrow((x - 0.24, y + 0.16), (x + 0.24, y - 0.16), color=PUSH, width=1.4)
        else:
            c.text((x, y), "?", pos="center", gap=0, color=PUSH)
    c.text((3.5 * dx, 0.1), "simulated heights in mm", pos="center")
