"""I2, Chapter 7, fig:hmp-fluorides. The six distances in seven fluorides."""

from _i2_07 import HUE, WRONG, d, frame, page, rutile, say
from chb.figlib import FULL, figure


@figure("i2-07-fluorides-from-cr-to-zn", size=(FULL, 2.95), aspect="auto", kind="graph",
        alt="Distances from metal to fluoride in seven solids. Chromium two at 197.8, two at 201.2, two at 242.7. Manganese 210.4 and 213.1. Iron 199.8 and 211.8. Cobalt 201.5 and 205.7. Nickel 198.1 and 202.1. Copper two at 190.7, two at 193.0, "
            "two at 230.5. Zinc 201.9 and 204.0 pm. Two of the six stand far away only for chromium and copper.")
def fluorides(c):
    page(c, FULL, 2.95)
    g = frame(c, (3.5, 10.5), (185, 248), (1.5, 1.25, 13.2, 6.8))
    for y in (190, 200, 210, 220, 230, 240):
        c.segment(g(3.5, y), g(10.5, y), color="light", width=0.6)
    g.axes("", "", xticks=(), yticks=(190, 200, 210, 220, 230, 240), over=0.0, grid=False)
    for metal in ("Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn"):
        n, far = d(metal), rutile(metal)
        x = g(n, 200)[0]
        last = None
        for j, v in enumerate(far):
            y = g(n, v)[1]
            many = 2 if len(far) == 3 or j == 0 else 4
            for i in range(many):
                c.circle((x - 0.62 + 0.17 * (i % 2), y + (0.0 if many == 2 else 0.09 - 0.18 * (i // 2))), 0.075, fill=HUE[metal], color=HUE[metal], width=0.8)
            at = y if last is None or y - last > 0.4 else last + 0.4
            say(c, x - 0.25, at, f"{v:.1f}", pos="right", small=True, bold=v > 225, hue=WRONG if v > 225 else "ink")
            last = at
        say(c, x, 0.85, metal, hue=HUE[metal], bold=metal in ("Cr", "Cu"))
        say(c, x, 0.35, str(n), small=True, hue="muted")
    say(c, 0.1, 7.15, "from metal to fluoride, in pm; one dot for each of the six", pos="right", hue="muted")
    say(c, 0.1, 0.35, "d electrons", pos="right", hue="muted", small=True)
