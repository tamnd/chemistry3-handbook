"""P7, Chapter 8, fig:wal-products-are-equal. The curve of equal products and the lines of the neutral gel."""

from _p7 import CATION, GREY, STRUT, page
from _p7_08 import CL, K, donnan, names

from chb.figlib import FULL, MARK, figure
from chb.figlib import physics as ph

SALT, GELS = 0.1, (0.1, 0.2)
SEEN = [donnan(-g, SALT)[1:] for g in GELS]
assert [tuple(round(v, 3) for v in p) for p in SEEN] == [(0.162, 0.062), (0.241, 0.041)]


@figure("p7-08-products-are-equal", size=(FULL, 3.1), kind="graph",
        alt="Chloride in the gel against potassium in the gel, both from 0 to 0.3 moles per litre. A curve falls from the upper left to the lower right; on "
            "it the product is 0.01 everywhere. Three straight parallel lines cross it: for no fixed charge at 0.1 and 0.1, for 0.1 at 0.162 and "
            "0.062, and for 0.2 at 0.241 and 0.041.")
def products(c):
    page(c, FULL, 3.1)
    f = ph.Frame(c, (0, 0.3), (0, 0.2), box=(1.5, 1.3, 9.3, 6.5))
    f.axes("", "", "", "", xticks=(0, 0.1, 0.2, 0.3), yticks=(0, 0.1, 0.2), over=0.15)
    names(c, f, K + " in the gel, mol/L", CL + " in the gel, mol/L", down=0.9, up=0.22)
    xs = [0.05 + 0.25 * k / 200 for k in range(201)]
    f.curve((xs, [SALT**2 / x for x in xs]), color="accent", width=2.2)
    for g in (0, *GELS):
        c.segment(f(g, 0), f(min(0.3, g + 0.2), min(0.3, g + 0.2) - g), color=GREY, width=1.0, dash="dashed" if g else "solid")
    c.circle(f(SALT, SALT), 0.1, color="ink", width=1.0, fill="white", layer=MARK)
    for p in SEEN:
        c.circle(f(*p), 0.1, color=CATION, width=0.6, fill=CATION, layer=MARK)
    c.text(f(SALT, SALT), STRUT + "no fixed charge", pos="left", gap=8)
    c.text(f(0.160, 0.033), STRUT + "gel with 0.1", pos="right", gap=0)
    c.text(f(0.236, 0.015), STRUT + "gel with 0.2", pos="right", gap=0)
    c.text(f(0.062, 0.17), STRUT + "equal products", pos="right", gap=2, color="accent")
    for y, words in ((5.9, "thick curve:"), (5.4, r"$0.1 \times 0.1 = 0.01$"), (4.4, "straight lines:"), (3.9, "neutral with"), (3.4, "the fixed charge")):
        c.text((9.9, y), words if words[0] == "$" else STRUT + words, pos="right", gap=0, color="mutedtext")
