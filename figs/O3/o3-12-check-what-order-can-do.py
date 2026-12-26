"""O3, Chapter 12: check what order can do."""

from _o3_12_draw import FULL, page, CENTRE, math, model, POINT, tint, words, figure


@figure("o3-12-check-what-order-can-do", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A line of effective molarities from 1 to ten to the twelfth moles per litre, with powers of ten. A stands near "
            "40, B near 3 times ten to the fourth, C near ten to the seventh and D near 5 times ten to the tenth. A band "
            "covers all values up to ten to the eighth.")
def check_what_order_can_do(c):
    page(c, FULL, 2.2)
    at = lambda e: 1.0 + 11.6 * e / 12
    c.polygon([(at(0), 1.6), (at(8), 1.6), (at(8), 4.2), (at(0), 4.2)], fill=tint(CENTRE, 0.8), color=None, layer=0)
    c.segment((at(0), 1.6), (at(12), 1.6), color="ink", width=0.9)
    for e in range(0, 13, 2):
        c.segment((at(e), 1.6), (at(e), 1.75), color="ink", width=0.8)
        words(c, at(e), 1.25, "1" if e == 0 else "$10^{" + str(e) + "}$", "mutedtext")
    for name, v in (("A", 40), ("B", 3e4), ("C", 1e7), ("D", 5e10)):
        x = at(math.log10(v))
        c.segment((x, 1.6), (x, 2.65), color=POINT, width=1.4, layer=3)
        c.circle((x, 2.95), 0.3, fill="white", color=POINT, width=1.2, layer=3)
        words(c, x, 2.95, name)
    c.segment((at(8), 1.6), (at(8), 4.2), color=CENTRE, width=1.2, dash="dashed")
    words(c, at(4), 4.6, "order can do this at best", CENTRE)
    words(c, at(6), 0.55, "effective molarity in mol/L")
    model(c, 13.4, 5.2)
