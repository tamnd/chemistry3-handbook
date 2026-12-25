"""A3, Chapter 6, fig:flm-problem-roof. A curve of standards that turns flat."""

from _a3 import ANALYTE, model, page
from _a3_06 import words

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

H = 2.9
READ = {0: 3, 20: 183, 40: 291, 80: 414, 160: 527, 320: 609}


def curve(x):
    """The invented curve behind the readings of the chapter."""
    return 3 + 12 * x / (1 + x / 60)


assert all(abs(curve(x) - y) < 1.01 for x, y in READ.items()), [round(curve(x), 1) for x in READ]


@figure("a3-06-problem-roof-of-sodium", size=(WIDE, H), aspect="auto", kind="graph",
        alt="Reading against sodium in milligrams in a litre. The points are " + ", ".join(f"{y} at {x}" for x, y in READ.items()) + ". The curve through them rises fast at first and is nearly flat at the end.")
def roof(c):
    page(c, WIDE, H)
    f = ph.Frame(c, (0, 350), (0, 700), box=(1.5, 1.1, 10.2, 6.6))
    f.axes("", "", "", "", xticks=range(0, 351, 50), yticks=range(0, 701, 100), grid=True)
    f.curve(curve, 0, 345, color=ANALYTE, width=1.7)
    for x, y in READ.items():
        c.circle(f(x, y), 0.12, n=24, fill=ANALYTE, color="white", width=0.8)
    words(c, 5.85, 0.3, "sodium, mg/L", color="mutedtext")
    words(c, 0.2, 7.05, "reading", pos="right", color="mutedtext")
    model(c, 10.6, 7.05)
