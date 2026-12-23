"""S14, Chapter 12, fig:des-two-that-fit. One result, two structures that can stand behind it, and the question that decides."""

from _s14_12 import COLOUR, PAPER, badge, box, link, page

from chb.figlib import FULL, figure


@figure("s14-12-two-that-fit", size=(FULL, 1.75), kind="map",
        alt="On the left a card with three results: melts at 2054 degrees, dry solid no current, not in water. Two arrows lead to two structures, ions and giant covalent. Both lead to "
            "one more question: does the melt conduct? Yes keeps the ions, no keeps the giant.")
def two(c):
    page(c, FULL, 1.75)
    c.rounded_rect(0.1, 0.95, 3.7, 3.5, 0.12, color="ink", width=1.0, fill=PAPER)
    for k, t in enumerate(("melts at 2,054 °C", "dry: no current", "not in water")):
        c.text((1.9, 2.85 - 0.62 * k), r"\strut " + t, pos="center")
    card = (1.9, 2.225, 3.6, 2.55)
    ends = []
    for y, kind, word in ((3.45, "ionic", "ions"), (1.0, "giant", "giant covalent")):
        b = box(c, 6.75, y, 3.3, 0.85, "", COLOUR[kind], strong=True)
        badge(c, 5.55, y, kind)
        c.text((5.95, y), r"\strut " + word, pos="right", gap=1)
        link(c, card, b, "fits", side=1 if y > 2 else -1)
        ends.append(b)
    ask = box(c, 11.6, 2.225, 3.3, 1.15, ["Does the melt", "conduct?"])
    link(c, ask, ends[0], "yes", side=-1, dash="dashed")
    link(c, ask, ends[1], "no", side=1, dash="dashed")
