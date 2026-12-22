"""P2, Chapter 5, fig:far-far-against-fast. Ammonia at rest against the temperature, and where a catalyst was fast enough."""

import math

from _p2_05 import BACKWARD, part_ammonia, root_k

from chb.figlib import BACK, FULL, figure
from chb.figlib import physics as pl

assert f"{100 * part_ammonia(root_k(1000), 1):.4f}" == "0.0054"              # about 1/190 percent (haber1920: 1/200 to 1/80)


def percent(t, p):
    return math.log10(100 * part_ammonia(root_k(t), p))


@figure("p2-05-far-against-fast", size=(FULL, 3.0), aspect="auto", kind="graph",
        alt="Percent of ammonia on a log scale from 0.001 to 100 against the temperature from 200 to 1100 degrees Celsius. At 1 bar "
            "the curve falls from 16 percent to 0.004. At 200 bar it falls from 85 to about 0.7. A grey band at 500 to 600 degrees "
            "is named osmium and uranium, and one near 1000 degrees iron, 1904.")
def far_against_fast(c):
    pl.plot_frame(c, 200, 1100, -3, 2, x="", y="", xticks=(200, 300, 400, 500, 600, 700, 800, 900, 1000, 1100), yticks=())
    c.text((1140, -3), "°C", pos="below", gap=5)
    for e in range(-3, 3):
        c.tick((200, e), (1, 0), 4)
        c.text((200, e), f"{10.0 ** e:g}\\,\\%", pos="left", gap=5)
    for a, b, words, y in ((500, 600, ("osmium,", "uranium"), -2.35), (950, 1050, ("iron,", "first", "trials"), -0.75)):
        c.path([(a, -3), (b, -3), (b, 2), (a, 2)], closed=True, color=None, fill="#E3E7EC", layer=BACK)
        for i, w in enumerate(words):
            c.text(((a + b) / 2, y - 0.3 * i), w, pos="center", gap=0)
    ts = [200 + 5 * i for i in range(181)]
    for p, col, at, side in ((1, BACKWARD, 330, "below left"), (200, "accent", 700, "above right")):
        c.curve([(t, percent(t, p)) for t in ts], color=col)
        c.text((at, percent(at, p)), f"{p} bar", pos=side, gap=4, color=col)
