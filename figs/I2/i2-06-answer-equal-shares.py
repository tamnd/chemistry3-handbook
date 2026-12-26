"""I2, Chapter 6, fig:spn-answer-shares. The share of high spin in two sister solids, computed from heat and entropy."""

from _i2_06 import HUE, frame, page, say, share
from chb.figlib import FULL, figure


@figure("i2-06-answer-equal-shares", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="Two curves of the share with high spin against temperature from 100 to 500 kelvin. The sulfur solid has half at 260 kelvin, the selenium solid at 326 kelvin and climbs less steeply.")
def answer_equal_shares(c):
    page(c, FULL, 2.2)
    g = frame(c, (100, 500), (0, 1.05), (1.4, 1.15, 9.6, 4.9))
    g.axes("", "", xticks=(100, 200, 300, 400, 500), yticks=(0, 0.5, 1), over=0.2, grid=False)
    ts = [100 + 4 * k for k in range(101)]
    c.segment(g(100, 0.5), g(500, 0.5), color="light", width=0.8)
    for heat, entropy, metal, y, words in ((22.2, 85.3, "Ni", 4.3, "with sulfur"), (20.1, 61.7, "Mn", 2.8, "with selenium")):
        g.curve((ts, [share(t, heat, entropy) for t in ts]), color=HUE[metal])
        half = 1000 * heat / entropy
        c.segment(g(half, 0), g(half, 0.5), color=HUE[metal], width=0.8, dash="dashed")
        c.circle(g(half, 0.5), 0.09, fill=HUE[metal])
        say(c, 9.9, y, words, pos="right", hue=HUE[metal])
        say(c, 9.9, y - 0.5, f"half at {half:.0f} K", pos="right", hue=HUE[metal], bold=True)
    say(c, 5.5, 0.3, "temperature in K", hue="muted")
    say(c, 0.4, 5.35, "share with high spin", pos="right", hue="muted")
