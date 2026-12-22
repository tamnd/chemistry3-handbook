"""P1, Chapter 8, fig:pul-radii-that-add. Four crystals, one row of ions and one distance from each."""

from _p1_08 import EDGE, ION, LEFT, PULL, PUSH

from chb.figlib import FULL, figure, tint

DIST = {s: e / 2 for s, e in EDGE.items() if s != "MgO"}
SHOW = {"NaF": "231.7", "KF": "267.4", "NaCl": "282.0", "KCl": "314.7"}
assert all(abs(float(SHOW[s]) - DIST[s]) < 0.06 for s in DIST)
assert round(float(SHOW["KF"]) - float(SHOW["NaF"]), 1) == 35.7 and round(float(SHOW["KCl"]) - float(SHOW["NaCl"]), 1) == 32.7


@figure("p1-08-radii-that-add", size=(FULL, 3.4), kind="crystal",
        alt="Four pairs of touching ions in two columns, to one scale. Left the fluorides, right the chlorides. Above sodium "
            "fluoride, 231.7 picometres between the nuclei, and sodium chloride, 282.0. Below potassium fluoride, 267.4, and "
            "potassium chloride, 314.7. Arrows down say that the change from sodium to potassium adds 35.7 on the left and "
            "32.7 on the right.")
def add(c):
    k = 1 / 135
    for y, m in ((0, "Na"), (-4.4, "K")):
        for x, a in ((0.0, "F"), (7.0, "Cl")):
            d = k * DIST[m + a]
            rm, ra = k * ION[m], k * ION[a]
            left = x + 1.0
            c.circle((left, y), rm, fill=tint(PULL, 0.72), color="ink", width=0.7)
            c.circle((left + d, y), ra, fill=tint(PUSH, 0.72), color="ink", width=0.7)
            c.label((left, y + 0.3), rf"\mathrm{{{m}}}^{{+}}", pos="center")
            c.label((left + d, y + 0.3), rf"\mathrm{{{a}}}^{{-}}", pos="center")
            for px in (left, left + d):
                c.point((px, y), color="ink", r=1.5)
            low = y - max(rm, ra) - 0.22
            c.arrow((left + d / 2, low), (left, low), color="ink", width=0.8)
            c.arrow((left + d / 2, low), (left + d, low), color="ink", width=0.8)
            for px in (left, left + d):
                c.segment((px, y), (px, low - 0.12), color="muted", width=0.6, dash="dashed")
            c.text((left + d / 2, low), SHOW[m + a], pos="below", gap=3)
    for x, words in ((0.35, "+35.7"), (7.35, "+32.7")):
        c.arrow((x, -1.1), (x, -3.25), color=LEFT, width=1.6)
        c.text((x, -2.75), words, pos="right", color=LEFT, gap=5)
