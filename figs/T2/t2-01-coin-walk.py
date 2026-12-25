"""T2, Chapter 1, fig:stw-coin-walk. Ten walks of 20 steps side by side; time runs upwards. On screen the interactive stw-coin-walk."""

from _t2 import GREY, MOLECULES, SUGAR, says, tint, words
from _t2_01 import BACK, MARK, page, random, walk

from chb.figlib import FULL, figure

RNG = random.Random(480)
WALKS = [walk(RNG, 20) for _ in range(10)]


@figure("t2-01-coin-walk", size=(FULL, 3.2), kind="particles",
        alt="Ten crooked lines side by side, each with 20 steps to the left or to the right. Time runs upwards. At the top stands how "
            "far each walker is from the start. Some are on the left, some on the right.")
def views(c):
    page(c, FULL, 3.2)
    for i, w in enumerate(WALKS):
        x = 1.35 + 1.2 * i
        put = lambda n, p, x=x: (x + 0.075 * p, 1.35 + 0.245 * n)     # noqa: E731
        c.segment(put(0, 0), put(20, 0), color=tint(GREY, 0.5), width=0.6, dash="dashed", layer=BACK)
        c.path([put(n, p) for n, p in enumerate(w)], color=MOLECULES, width=1.3)
        c.circle(put(20, w[-1]), 0.08, fill=SUGAR, color=SUGAR, width=0.4, layer=MARK)
        c.circle(put(0, 0), 0.06, fill="ink", color="ink", width=0.4, layer=MARK)
        words(c, x, 6.85, f"{w[-1]:+d}".replace("-", "−") if w[-1] else "0", colour=SUGAR)
    c.arrow((0.45, 1.35), (0.45, 6.4), color=GREY, width=0.8)
    words(c, 0.3, 0.85, "start", pos="right")
    words(c, 0.3, 7.5, "steps from the start after 20 throws, + is to the right", pos="right", colour=SUGAR)
    says(c, 13.2, 0.3, "simulated with a fixed seed")
