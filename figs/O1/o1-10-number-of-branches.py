"""O1, Chapter 10, fig:alk-number-of-branches. Ten heats of hydrogenation against the number of alkyl groups on the double bond."""

from _o1_10 import ALKENES, GREY, HEAT, HIGH, LOW, bones, page, words

from chb.figlib import FULL, figure

H, X0, Y0, STEP, UNIT = 3.0, 1.5, 1.95, 2.35, 0.125
MEAN = [sum(-HEAT[k] for k in ALKENES if ALKENES[k][2] == n) / sum(ALKENES[k][2] == n for k in ALKENES) for n in range(5)]
assert [round(m, 1) for m in MEAN] == [136.4, 126.1, 116.9, 112.2, 107.5]
FREE = [(-0.5, 0.866), (1.5, -0.866), (-0.5, -0.866), (1.5, 0.866)]


@figure("o1-10-number-of-branches", size=(FULL, H), kind="graph",
        alt="Heat of hydrogenation, from 100 to 140 kilojoules per mole, against the number of alkyl groups on the double bond, from 0 to 4. "
            "Ten dots go down from left to right. Short bars show the means: 136.4, 126.1, 116.9, 112.2 and 107.5.")
def branches(c):
    page(c, FULL, H)

    def y(e):
        return Y0 + UNIT * (e - 100)
    c.path([(X0, Y0), (X0, y(140) + 0.4)], width=0.5, arrow="->")
    c.segment((X0, Y0), (13.2, Y0), width=0.5)
    for e in (100, 110, 120, 130, 140):
        c.tick((X0, y(e)), direction=(1, 0))
        c.text((X0, y(e)), str(e), pos="left", gap=4)
    c.text((X0 + 0.2, y(140) + 0.3), "heat of hydrogenation, kJ/mol", pos="right")
    for n in range(5):
        x = X0 + 1.2 + STEP * n
        hot = sorted(-HEAT[k] for k in ALKENES if ALKENES[k][2] == n)
        c.segment((x - 0.75, y(MEAN[n])), (x + 0.75, y(MEAN[n])), color=HIGH, width=2.2)
        words(c, x + 0.85, y(MEAN[n]), f"{MEAN[n]:.1f}", HIGH, "right")
        for e in hot:
            near = [k for k in hot if abs(k - e) < 1.2]
            c.circle((x + 0.28 * (near.index(e) - (len(near) - 1) / 2), y(e)), 0.09, fill=LOW, color=LOW, width=0.4)
        c.text((x, Y0), str(n), pos="below", gap=4)
        bones(c, x - 0.23, 0.95, [(0, 0), (1, 0), *FREE[:n]], [(0, 1, 2), *[((0, 1, 0, 1)[j], 2 + j) for j in range(n)]], unit=0.46)
    words(c, 7.3, 0.2, "alkyl groups on the double bond", GREY)
