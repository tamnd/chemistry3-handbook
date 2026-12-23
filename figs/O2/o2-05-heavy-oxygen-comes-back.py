"""O2, Chapter 5, fig:acy-heavy-oxygen. Eight marked esters meet water. Some go forward, some turn back, and a half of these lost the mark."""

from _o2_05 import CROSS, HEAVY, IN, OUT, bent, general, heavy, page, panel, way, words

from chb.figlib import FULL, MARK, figure

H = 2.9


def crowd(c, x, y, marked, plain=0, step=0.42, cols=4):
    """Esters as small rounds: with a filled dot when they have the mark."""
    for k in range(marked + plain):
        p = (x + step * (k % cols), y - step * (k // cols))
        c.circle(p, 0.17, n=36, color="ink", width=0.8, fill="white")
        if k < marked:
            c.circle(p, 0.08, n=24, color=None, fill=HEAVY, layer=MARK)


@figure("o2-05-heavy-oxygen-comes-back", size=(FULL, H), aspect="auto", kind="particles",
        alt="Left: eight esters, each with a filled dot for heavy oxygen. They go to a middle, drawn with four single bonds and with two OH groups, one with the dot and one "
            "without. From the middle an arrow leads right to four molecules of acid, all with the dot. Another arrow leads back to four esters: two of them have the dot, and "
            "two have lost it.")
def back(c):
    page(c, FULL, H)
    panel(c, 0.1, 3.9, 3.0, 7.0)
    words(c, 1.55, 6.6, "8 esters, all marked")
    crowd(c, 0.92, 5.75, 8)
    way(c, 3.25, 5.45, 1.5, IN, "water in")
    panel(c, 5.0, 3.35, 8.5, 7.0, "accent", 0.95)
    words(c, 6.75, 6.6, "the middle", "accent")
    d, at = general(c, "[CH3:1][C:2]([OH:3])([OH:6])[O:4][CH3:5]", CROSS, 5.7, 5.0, {1: "R", 5: "R"}, {4: OUT, 6: IN}, h={3: "right", 6: "right"}, bond=0.78)
    heavy(c, at(3), (-0.28, 0.06))
    way(c, 8.7, 5.45, 1.5, OUT, "OR out")
    panel(c, 10.4, 3.9, 13.35, 7.0)
    words(c, 11.87, 6.6, "4 go forward: acid")
    for k in range(4):
        x, y = 11.24 + 0.42 * k, 5.45
        c.rounded_rect(x - 0.16, y - 0.16, x + 0.16, y + 0.16, 0.04, color="ink", width=0.8, fill="white")
        c.circle((x, y), 0.08, n=24, color=None, fill=HEAVY, layer=MARK)          # an acid keeps both oxygen atoms of the middle
    bent(c, (5.9, 3.2), (4.35, 1.6), rise=-0.35, colour="ink")
    words(c, 6.0, 2.4, "one of the two OH goes out again", pos="right")
    panel(c, 0.1, 0.35, 4.2, 2.9)
    words(c, 2.15, 2.5, "4 turn back to ester")
    crowd(c, 1.52, 1.75, 2, 2)
    words(c, 2.15, 1.0, "2 with the mark, 2 without it")
    heavy(c, (6.1, 0.75), (0, 0))
    words(c, 6.35, 0.75, "the mark: one atom of heavy oxygen", pos="right")
