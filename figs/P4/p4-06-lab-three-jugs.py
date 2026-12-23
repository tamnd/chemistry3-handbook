"""P4, Chapter 6, fig:nev-lab-three-jugs. Two jugs with marks and a bowl on a towel."""

from _p4_06 import BACK, FORWARD, FULL, UNDER, WATER, page, tint

from chb.figlib import figure


def jug(c, x, y, ml, w=2.1, h=3.1):
    """A measuring jug of one litre with marks at each 100 mL."""
    lv = h * ml / 1000
    c.path([(x, y), (x + w, y), (x + w, y + lv), (x, y + lv)], closed=True, color=None, fill=tint(WATER, 0.7), layer=UNDER)
    c.segment((x, y + lv), (x + w, y + lv), color=WATER, width=0.9)
    c.path([(x - 0.18, y + h + 0.45), (x, y + h + 0.2), (x, y), (x + w, y), (x + w, y + h + 0.45)], width=1.2)
    c.path([(x + w, y + 0.75 * h + 0.3), (x + w + 0.6, y + 0.72 * h + 0.3), (x + w + 0.6, y + 0.3 * h), (x + w, y + 0.27 * h)], width=2.2)
    for k in range(1, 11):
        long = k % 5 == 0 or k == 2
        c.segment((x + w, y + h * k / 10), (x + w - (0.5 if long else 0.28), y + h * k / 10), width=0.8)
        if long and 100 * k != ml:
            c.text((x + w - 0.52, y + h * k / 10), str(100 * k), pos="left", gap=1, tick=True)
        elif long:
            c.text((x - 0.05, y + lv), str(ml), pos="left", gap=2, tick=True, color=WATER)


@figure("p4-06-lab-three-jugs", size=(FULL, 2.4), kind="apparatus",
        alt="On a towel stand a measuring jug A with about 700 millilitres of water, a measuring jug B with 200 millilitres and a bowl C with some water. An arrow leads from "
            "A to B: 100 mL in each turn. A second arrow leads from B to C: a share of what is there.")
def jugs(c):
    page(c, FULL, 2.4)
    c.path([(0.2, 0.35), (13.2, 0.35), (13.2, 0.62), (0.2, 0.62)], closed=True, color="muted", width=0.8, fill=tint(BACK, 0.85))
    for k in range(26):
        c.segment((0.4 + 0.5 * k, 0.35), (0.4 + 0.5 * k, 0.15), color="muted", width=0.6)
    jug(c, 0.7, 0.64, 700)
    jug(c, 5.3, 0.64, 200)
    c.path([(9.95, 1.35), (12.55, 1.35), (12.0, 0.72), (10.5, 0.72)], closed=True, color=None, fill=tint(WATER, 0.7), layer=UNDER)
    c.segment((9.95, 1.35), (12.55, 1.35), color=WATER, width=0.9)
    c.path([(9.4, 2.0), (10.45, 0.66), (12.05, 0.66), (13.1, 2.0)], width=1.3)
    for x, k in ((1.75, "A"), (6.35, "B"), (11.25, "C")):
        c.label((x, 5.75 if k != "C" else 3.0), "\\mathrm{" + k + "}", pos="center")
    c.path([(2.3, 4.6), (3.9, 5.35), (5.6, 4.55)], color=FORWARD, width=1.4, arrow="->", smooth=True)
    c.text((4.0, 5.55), "100 mL", pos="center", color=FORWARD)
    c.path([(7.0, 4.6), (9.0, 4.9), (10.6, 3.0)], color=FORWARD, width=1.4, arrow="->", smooth=True)
    c.text((9.4, 4.85), "a share of what is in B", pos="right", gap=0, color=FORWARD)
