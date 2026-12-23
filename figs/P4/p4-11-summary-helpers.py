"""P4, Chapter 11, fig:hel-summary. Ways add, waits in a circle add, places fill."""

from _p4_11 import BACK, FORWARD, FULL, HIDDEN, NEW, OLD, UNDER, USED, frame, full, page, ring, tint, tray, way

from chb.figlib import figure


@figure("p4-11-summary-helpers", size=(FULL, 2.55), kind="drawing",
        alt="Three pictures. Left, a tank with a thin grey pipe and a wide green pipe: ways add their rates. Middle, a ring of a short arrow and a long "
            "arrow: waits add their times. Right, a row of places with guests and a curve that gets flat: places fill.")
def three(c):
    page(c, FULL, 2.55)
    for x in (4.45, 8.95):
        c.segment((x, 0.3), (x, 6.2), color="light", width=0.6)
    for x, words, rule in ((2.15, "ways add", "k_0 + k_\\mathrm{c}[\\mathrm{C}]"), (6.7, "waits add", "t_1 + t_2"),
                           (11.2, "places fill", "\\frac{s}{1+s}")):
        c.text((x, 6.0), words, pos="center")
        c.label((x, 0.55), rule, pos="center")
    # the tank
    c.path([(0.85, 3.3), (3.45, 3.3), (3.45, 4.9), (0.85, 4.9)], closed=True, color=None, fill=tint(USED, 0.72), layer=UNDER)
    for px, r, colour in ((1.45, 0.08, OLD), (2.65, 0.38, NEW)):
        c.polygon([(px - r, 2.1), (px + r, 2.1), (px + r, 3.3), (px - r, 3.3)], fill=tint(USED, 0.72), color=None, layer=UNDER)
        for s in (-1, 1):
            c.segment((px + s * r, 3.3), (px + s * r, 2.1), color=colour, width=1.5)
        way(c, (px, 2.0), (px, 1.4), color=colour, width=1.0 + 3 * r)
    for part in ([(0.85, 5.3), (0.85, 3.3), (1.37, 3.3)], [(1.53, 3.3), (2.27, 3.3)], [(3.03, 3.3), (3.45, 3.3), (3.45, 5.3)]):
        c.path(part, width=1.2)
    # the ring
    ring(c, (6.7, 3.35), 1.35, 80, 15, color=HIDDEN, width=2.4)
    ring(c, (6.7, 3.35), 1.35, 5, -270, color=BACK, width=2.4)
    c.label((7.95, 4.55), "t_1", pos="right", gap=0, color=HIDDEN)
    c.label((5.55, 2.2), "t_2", pos="left", gap=2, color=BACK)
    # the places and the curve
    tray(c, 9.55, 5.3, ["A.AAA.AA"], 0.42, letters=False)
    f = frame(c, (0, 5), (0, 1), (9.75, 1.6, 12.6, 4.0))
    f.axes("s", "r", "", "", xticks=(), yticks=(), over=0.25)
    f.curve(full, 0, 5, color=FORWARD)
