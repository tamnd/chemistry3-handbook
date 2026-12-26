"""M1, Chapter 6, fig:gel-three-views-of-a-net. A net, seen, imagined and written."""

from _m1_06 import GREY, MARK, ONE, WATER, WRONG, lattice, net, page, panel, tint, wavy, words

from chb.figlib import FULL, figure


@figure("m1-06-three-views-of-a-net", size=(FULL, 2.6), kind="three-views",
        alt="Three panels. What you see: a clear block on a bench. What you imagine: wavy chains that meet at dots, with one marked way from the left wall to the right wall. What you write: a square with the letter R in the middle and four wavy chains that go out from it.")
def three_views_of_a_net(c):
    page(c, FULL, 2.6)
    for x0, title in ((0.15, "what you see"), (4.5, "what you imagine"), (8.85, "what you write")):
        panel(c, x0, 0.25, x0 + 4.15, 5.75)
        words(c, x0 + 2.07, 6.15, title)
    c.polygon([(0.4, 1.2), (4.05, 1.2), (4.05, 1.0), (0.4, 1.0)], fill="#D6B48A", color="ink", width=0.9)
    a, b, h, d = 1.1, 2.9, 2.0, 0.5
    c.polygon([(a, 1.2), (b, 1.2), (b, 1.2 + h), (a, 1.2 + h)], fill=tint(WATER, 0.86), color="ink", width=1.1)
    c.polygon([(a, 1.2 + h), (b, 1.2 + h), (b + d, 1.2 + h + d), (a + d, 1.2 + h + d)], fill=tint(WATER, 0.92), color="ink", width=1.1)
    c.polygon([(b, 1.2), (b + d, 1.2 + d), (b + d, 1.2 + h + d), (b, 1.2 + h)], fill=tint(WATER, 0.78), color="ink", width=1.1)
    at = lattice((4.62, 0.8, 8.53, 5.2), 5, 6, 0.17, 9)
    leave = {((1, 0), (2, 0)), ((2, 2), (2, 3)), ((3, 4), (4, 4)), ((0, 5), (1, 5)), ((1, 3), (1, 4)), ((3, 1), (3, 2))}
    net(c, at, leave=leave)
    way = [(0, 2), (1, 2), (1, 3), (2, 3), (3, 3), (3, 2), (4, 2)]
    for p, q in zip(way, way[1:]):
        p, q = min(p, q), max(p, q)
        assert (p, q) not in leave
        c.path(wavy(at[p], at[q], 0.09, 2.5), color=WRONG, width=2.2)
    for k in way:
        c.circle(at[k], 0.09, fill=WRONG, color=WRONG, width=0.5, layer=MARK)
    m = (10.92, 3.2)
    for sx, sy in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        c.path(wavy((m[0] + 0.36 * sx, m[1] + 0.36 * sy), (m[0] + 1.65 * sx, m[1] + 1.95 * sy), 0.12, 3), color=GREY, width=1.4)
    c.rounded_rect(m[0] - 0.42, m[1] - 0.42, m[0] + 0.42, m[1] + 0.42, 0.1, fill=tint(ONE, 0.8), color=ONE, width=1.4, layer=MARK)
    c.label(m, r"\mathrm{R}", pos="center", color=ONE)
    words(c, m[0], 0.62, "one knot, four arms used")
