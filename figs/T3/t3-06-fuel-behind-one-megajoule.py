"""T3, Chapter 6, fig:nrj-fuel-behind-one-megajoule. The fuel for one megajoule by four ways."""

from _t3 import MARK, page, words
from _t3_06 import axis, bar
from chb.figlib import FULL, figure


@figure("t3-06-fuel-behind-one-megajoule", size=(FULL, 2.6), kind="drawing",
        alt="Four lying bars on an axis of megajoules of fuel. Steam from a boiler 1.18, a wire in the liquid 2.2, a microwave oven"
            " 4.4, a heat pump 0.74. A broken upright line stands at 1, the megajoule in the flask.")
def views(c):
    page(c, FULL, 2.6)
    per = 0.56
    WAYS = (("steam from a boiler", 1 / 0.85, "1.18"), ("wire in the liquid", 1 / 0.45, "2.2"), ("microwave oven", 1 / 0.225, "4.4"), ("heat pump", 1 / 1.35, "0.74"))
    for (name, v, t), y in zip(WAYS, (5.2, 4.25, 3.3, 2.35), strict=True):
        if abs(v - float(t)) > 0.05:
            raise ValueError(name)
        words(c, 4.0, y, name, pos="left")
        x = bar(c, 4.2, y, v, per, 0.55, "grey")
        words(c, max(x, 4.2 + 1 / per) + 0.1 if v < 1 else x + 0.1, y, t, pos="right")
    axis(c, 4.2, 12.9, 1.6, [(4.2 + k / per, str(k)) for k in range(5)])
    words(c, 8.5, 0.6, "MJ of fuel for 1 MJ in the flask")
    c.segment((4.2 + 1 / per, 1.6), (4.2 + 1 / per, 5.75), color="#D9480F", width=1.3, dash="dashed", layer=MARK)
    words(c, 4.2 + 1 / per, 6.1, "the megajoule itself", colour="#D9480F")
