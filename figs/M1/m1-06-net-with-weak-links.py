"""M1, Chapter 6, fig:gel-net-with-weak-links. Three sorts of knots."""

from _m1_06 import GREY, MARK, ONE, TWO, WRONG, page, panel, unit, wavy, words

from chb.figlib import FULL, figure


@figure("m1-06-net-with-weak-links", size=(FULL, 2.5), kind="particles",
        alt="Three panels. A cured glue: four chains meet at one dot, a bond. Gelatine: three chains lie side by side along a part of their length with dotted lines between them. Alginate: two chains with minus signs hold a row of calcium ions between them.")
def net_with_weak_links(c):
    page(c, FULL, 2.5)
    for k, (title, says) in enumerate([("cured glue", "a bond"), ("gelatine", "many hydrogen bonds"), ("alginate", "calcium ions")]):
        x = 0.15 + 4.45 * k
        panel(c, x, 1.25, x + 4.25, 5.75)
        words(c, x + 2.12, 0.8, title)
        words(c, x + 2.12, 0.35, says, colour="mutedtext")
    m = (2.27, 3.5)
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        c.path(wavy(m, (m[0] + 1.75 * sx, m[1] + 1.85 * sy), 0.13, 3), color=GREY, width=1.6)
    unit(c, m, 0.2)
    x = 4.6
    for j in range(3):
        y = 3.1 + 0.4 * j
        c.path([*wavy((x + 0.2, y + 1.5 * (j - 1)), (x + 1.1, y), 0.1, 1.5), *wavy((x + 3.1, y), (x + 4.05, y + 1.5 * (1 - j)), 0.1, 1.5)], color=GREY, width=1.6)
    for j in range(2):
        for q in range(7):
            c.segment((x + 1.3 + 0.27 * q, 3.16 + 0.4 * j), (x + 1.3 + 0.27 * q, 3.44 + 0.4 * j), color=ONE, width=1.3, dash="dotted")
    x = 9.05
    for s in (1, -1):
        y = 3.5 + 0.55 * s
        c.path([*wavy((x + 0.2, y + 1.3 * s), (x + 0.9, y), 0.1, 1.5), *wavy((x + 3.3, y), (x + 4.05, y + 1.3 * s), 0.1, 1.5)], color=GREY, width=1.6)
        for q in range(4):
            c.label((x + 1.2 + 0.62 * q, y - 0.19 * s), "-", pos="center", color=WRONG)
    for q in range(4):
        c.circle((x + 1.2 + 0.62 * q, 3.5), 0.2, fill=TWO, color=TWO, width=0.6, layer=MARK)
        c.label((x + 1.2 + 0.62 * q, 3.5), r"\scriptstyle 2+", pos="center", color="white")
