"""A3, Chapter 6, fig:flm-flicker. The reading of the detector while the lamp goes on and off."""

from _a3 import model, page, tint
from _a3_06 import GLOW, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.5
OFF, ON, BLANK_ON = 12, 62, 112          # the invented readings of ex:flm-flicker


@figure("a3-06-flicker-the-lamp", size=(FULL, H), aspect="auto", kind="graph",
        alt="The reading of the detector against the time, in steps. With the blank in the flame it jumps between 12 and 112, and with the sample between 12 and 62. "
            "The part from 0 to 12 is the glow of the flame and is there the whole time.")
def flicker(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 12), (0, 120), box=(1.4, 1.1, 11.0, 5.5))
    f.axes("", "", "", "", xticks=(), yticks=(0, 20, 40, 60, 80, 100, 120), grid=True, over=(0.2, 0.2))
    a, b = f(0, 0), f(12, OFF)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint(GLOW, 0.65), color=None)
    for start, top, ink in ((0, BLANK_ON, "#6B7280"), (6, ON, "#1D4ED8")):
        pts = []
        for k in range(6):
            y = top if k % 2 == 0 else OFF
            pts += [f(start + k, y), f(start + k + 1, y)]
            if k < 4:
                words(c, f(start + k + 0.5, 0)[0], f(0, y)[1] + 0.27, "on" if k % 2 == 0 else "off", color=ink)
        c.path(pts, color=ink, width=1.8)
        words(c, f(start + 3, 0)[0], 0.7, "blank in the flame" if top == BLANK_ON else "sample in the flame", color=ink)
    words(c, 11.25, f(0, OFF)[1] - 0.05, "glow of", "the flame", pos="right", color=GLOW)
    x = f(12, 0)[0] + 0.15
    c.arrow((x, f(0, OFF)[1] + 0.1), (x, f(0, ON)[1]), color="#1D4ED8", width=1.1, both=True)
    words(c, 11.3, f(0, 45)[1], "light of", "the lamp", pos="right", color="#1D4ED8")
    words(c, 0.2, 6.05, "reading of the detector", pos="right", color="mutedtext")
    words(c, 11.3, 0.4, "time", pos="right", color="mutedtext")
    model(c, 13.3, 6.05)
