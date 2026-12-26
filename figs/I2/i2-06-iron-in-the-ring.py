"""I2, Chapter 6, fig:spn-ring. The iron of myoglobin seen from the side of its ring, with and without oxygen."""

from _i2_06 import HUE, METAL, WRONG, page, panel, say, tint
from chb.figlib import FULL, figure


@figure("i2-06-iron-in-the-ring", size=(FULL, 2.55), aspect="auto", kind="structure",
        alt="The ring of haem seen from its edge, twice. Left, without oxygen, high spin: the iron sits 36 picometres out of the plane of the ring, toward the histidine below. Right, with oxygen above, low spin: the iron sits 2 picometres from "
            "the plane.")
def iron_in_the_ring(c):
    page(c, FULL, 2.55)
    k = 0.0105
    for x0, words, more, out, his, oxygen in ((0.1, "no oxygen: high spin", "36 pm out of the plane", 36, 214, None), (6.8, "with oxygen: low spin", "2 pm out of the plane", 2, 206, 181)):
        panel(c, x0, 0.1, x0 + 6.55, 6.35)
        x, y = x0 + 2.3, 3.12
        c.segment((x - 2.0, y), (x + 2.0, y), color=METAL, width=4.0)
        fe = (x, y - k * out)
        low = (x, fe[1] - k * his)
        c.segment(fe, low, color=HUE["Co"], width=2.4)
        c.circle(low, 0.26, fill=tint(HUE["Co"], 0.55), color=HUE["Co"], width=1.1)
        say(c, *low, "N")
        if oxygen:
            o1 = (x, fe[1] + k * oxygen)
            o2 = (x + 0.62, o1[1] + 0.32)
            c.segment(fe, o1, color=WRONG, width=2.4)
            c.segment(o1, o2, color=WRONG, width=2.4)
            for p in (o1, o2):
                c.circle(p, 0.24, fill=tint(WRONG, 0.6), color=WRONG, width=1.1)
                say(c, *p, "O", small=True)
        c.circle(fe, 0.3, fill=tint(HUE["Fe"], 0.4), color=HUE["Fe"], width=1.3)
        say(c, *fe, "Fe", small=True)
        say(c, x0 + 0.3, 5.95, words, pos="right", bold=True)
        say(c, x + 0.5, low[1], "histidine", pos="right", hue=HUE["Co"], small=True)
        say(c, x0 + 6.3, y + 0.35, "ring", pos="left", hue="muted")
        say(c, x0 + 6.3, 1.9, more.split(" out")[0], pos="left", bold=True)
        say(c, x0 + 6.3, 1.45, "out of the plane", pos="left", small=True)
