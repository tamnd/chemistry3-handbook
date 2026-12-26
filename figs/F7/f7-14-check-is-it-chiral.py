"""F7, Chapter 14, fig:flx-check-hand. A central atom with three different groups and a lone pair, before and after the way through the plane."""

from _f7_14 import BLUE, GREEN, NH, ORANGE, TURN, model, page, polar, ring, spot3, tint

from chb.figlib import FULL, figure


@figure("f7-14-check-is-it-chiral", size=(FULL, 2.6), kind="molecule-3d",
        alt="Two pyramids with a double arrow between them. In each a dark central atom holds three different groups, a small one, a middle one and a large one, marked a, b and c. In the first pyramid the central atom is above the plane of the groups and has its lone pair on top. In the second one it is below, with the lone pair below. The two are mirror images. For nitrogen the hill between them is 24 kilojoules per mole high, and for phosphorus 132.")
def hands(c):
    page(c, FULL, 2.6)
    for x, h in ((2.9, 0.5), (10.55, -0.5)):
        v = (26, 16, 1.45, (x, 4.1))
        s = 1 if h > 0 else -1
        places = [(0, 0, h), *ring(1.2, 0)]
        p, z = spot3((0, 0, h + 0.55 * s), v)
        lobe = [(p[0] + 0.24 * a, p[1] + 0.5 * b) for a, b in (polar(1, 10 * k) for k in range(36))]
        model(c, v, places, NH, ("", "a", "b", "c"), ("#475569", "white", BLUE, ORANGE), 0.3, more=[(z - 0.3, lambda lobe=lobe: c.path(lobe, closed=True, color="muted", fill=tint(GREEN, 0.3), width=0.9))])
        c.text((x, 1.72), "N or P above" if h > 0 else "N or P below", size="small")
    c.path([(5.9, 4.1), (7.55, 4.1)], arrow="<->", color=TURN, width=2.0)
    c.text((6.73, 4.65), "a hill", size="small", color=TURN)
    c.text((6.73, 0.95), "centre nitrogen: the hill is 24 kJ/mol high", size="small")
    c.text((6.73, 0.42), "centre phosphorus: the hill is 132 kJ/mol high", size="small")
