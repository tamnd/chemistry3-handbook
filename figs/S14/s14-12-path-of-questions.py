"""S14, Chapter 12, fig:des-path-of-questions. One order of the four questions. Each fork takes something away."""

import itertools

from _s14_12 import COLOUR, badge, box, link, page

from chb.figlib import FULL, figure


@figure("s14-12-path-of-questions", size=(FULL, 2.75), kind="map",
        alt="A path with four forks. Does the dry solid conduct well? Yes: metal, and look out for graphite. No: has it melted or gone to gas below 300 degrees? Yes: small "
            "molecules. No: does it dissolve in water? Yes: ions. No: does the melt conduct? Yes: ions. No: giant covalent.")
def path(c):
    page(c, FULL, 2.75)
    ask = [box(c, 1.75, 6.3, 3.2, 1.1, ["1. Does the dry", "solid conduct well?"]), box(c, 5.05, 4.95, 3.2, 1.1, ["2. Melted or gone", "below 300 °C?"]),
           box(c, 8.35, 3.6, 3.2, 1.1, ["3. Does it dissolve", "in water?"]), box(c, 11.6, 2.25, 3.2, 1.1, ["4. Does the melt", "conduct?"])]
    for a, b in itertools.pairwise(ask):
        p, q = (a[0] + a[2] / 2, a[1]), (b[0], b[1] + b[3] / 2)
        c.path([p, (q[0], p[1]), (q[0], q[1] + 0.03)], color="ink", width=0.9, arrow="->")
        c.text(((p[0] + q[0]) / 2, p[1]), "no", pos="above", gap=3, color="mutedtext")

    def end(x, y, kind, word, w=2.55):
        b = box(c, x, y, w, 0.72, "", COLOUR[kind], strong=True)
        badge(c, x - w / 2 + 0.42, y, kind)
        c.text((x - w / 2 + 0.85, y), r"\strut " + word, pos="right", gap=1)
        return b

    for a, kind, word, y in ((ask[0], "metallic", "metal", 4.75), (ask[1], "molecular", "molecules", 3.4), (ask[2], "ionic", "ions", 2.05)):
        link(c, a, end(a[0], y, kind, word), "yes", side=-1)
    link(c, ask[3], end(11.95, 0.6, "giant", "giant", 2.1), "no", side=1)
    c.path([(10.45, 1.7), (10.45, 0.95), (8.35, 0.95), (8.35, 1.65)], color="ink", width=0.9, arrow="->")
    c.text((9.6, 0.95), "yes", pos="below", gap=3, color="mutedtext")
    c.text((1.75, 4.35), "or graphite", pos="below", gap=2, color="mutedtext", size="footnotesize")
