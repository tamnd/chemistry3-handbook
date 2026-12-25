"""A3, Chapter 9, fig:clm-real. An open record, whole and enlarged."""

from _a3_09 import DISTURB, FIRST, TRACE, np, page, plot, record, spot, words
from chb.figlib import FULL, figure

H = 3.6


@figure("a3-09-real-chromatogram", size=(FULL, H), kind="graph",
        alt="Above: the whole record from 0 to 15 minutes, with a giant that rises at about 2.3 minutes and has a flat roof up to 2.9 minutes, at "
            "3.8 million units. Nothing else is seen at this scale but small hills at its foot. Below: the part around 4.93 minutes, enlarged about "
            "thirty times, with one peak that stands 117 thousand units over its base line.")
def draw(c):
    page(c, FULL, H)
    t, v = record("0.10")
    f = plot(c, (1.5, 5.15, 12.9, 8.3), (0, 15), (0, 4.3), range(0, 16), (0, 1, 2, 3, 4), y="signal in millions")
    c.path([spot(f, a, b) for a, b in zip(t, np.maximum(v, 0) / 1e6, strict=True)], color=TRACE, width=1.2)
    words(c, *spot(f, 3.3, 3.82), "a flat roof: the detector is full", DISTURB, "right")
    m = (t >= 4.4) & (t <= 5.6)
    g = plot(c, (1.5, 1.35, 12.9, 3.7), (4.4, 5.6), (0, 150), (4.4, 4.6, 4.8, 5.0, 5.2, 5.4, 5.6), (0, 50, 100), x="minutes")
    words(c, 12.8, 3.35, "signal in thousands", pos="left")
    c.path([spot(g, a, b) for a, b in zip(t[m], v[m] / 1e3, strict=True)], color=FIRST, width=1.6)
    words(c, *spot(g, 5.02, 105), "the furan, at 4.93 minutes", FIRST, "right")
    a, b = spot(f, 4.4, 0)[0], spot(f, 5.6, 0)[0]
    c.polygon([(a, 5.07), (b, 5.07), (b, 5.45), (a, 5.45)], color=FIRST, width=1.0)
    c.segment((a, 5.07), (1.5, 3.75), color=FIRST, width=0.6, dash="dotted")
    c.segment((b, 5.07), (12.9, 3.75), color=FIRST, width=0.6, dash="dotted")
